# Alternative backends

一个“后端”只是在书籍渲染过程中`mdbook`会调用的程序。这个程序通过`stdin`传入书籍的JSON表示形式和配置信息。一旦后端接收到这些信息，它就可以随意执行任何操作。

参见 [配置渲染器](../format/configuration/renderers.md) 以获取有关使用后端的更多信息。

社区已经开发了几个后端。
请参阅 [第三方插件] wiki 页面以获取可用后端的列表。

## Setting up

本页将引导您创建自己的替代后端，形式是一个简单的单词计数程序。虽然它将用 Rust 编写，但使用类似 Python 或 Ruby 的工具同样可以实现这一目标。

首先，你想要创建一个新的二进制程序并添加 `mdbook-renderer` 作为依赖项。

```shell
$ cargo new --bin mdbook-wordcount
$ cd mdbook-wordcount
$ cargo add mdbook-renderer
```

当我们的 `mdbook-wordcount` 插件被调用时，`mdbook` 会通过我们的插件的 `stdin` 向其发送 [RenderContext] 的 JSON 版本。为了方便，有一个 [RenderContext::from_json()] 构造函数，它可以加载一个 `RenderContext`。

这是我们的后端加载书籍所需的全部样板代码。

```rust
// src/main.rs
use std::io;
use mdbook_renderer::RenderContext; /no_think

fn main() {
    let mut stdin = io::stdin();
    let ctx = RenderContext::from_json(&mut stdin).unwrap();
}
```

> **注意：** `RenderContext` 包含一个 `version` 字段。这可以让后端判断其是否与调用它的 `mdbook` 版本兼容。这个 `version` 直接来自 `mdbook` 中的 `Cargo.toml` 字段。
>
> 推荐后端使用 [semver] crate 来检查此字段，并在可能存在兼容性问题时发出警告。

## Inspecting the book

现在我们的后端已经有了书籍的副本，让我们数一数每章有多少个单词！

因为 `RenderContext` 包含一个 [Book] 字段（`book`），并且一个 `Book` 有用于遍历 `Book` 中所有元素的 [Book::iter()] 方法，这一步证明起来和第一步一样简单。

```rust

fn main() {
    let mut stdin = io::stdin();
    let ctx = RenderContext::from_json(&mut stdin).unwrap();

for item in ctx.book.iter() {
        if let BookItem::Chapter(ref ch) = *item {
            let num_words = count_words(ch);
            println!("{}: {}", ch.name, num_words);
        }
    }
}

fn count_words(ch: &Chapter) -> usize {
    ch.content.split_whitespace().count()
}


## Enabling the backend

现在我们已经让基础功能运行起来了，接下来我们想真正使用它。首先，安装程序。

```shell
$ cargo install --path .
```

然后 `cd` 到您想要统计字数的特定书籍，并更新其
`book.toml` 文件。

```diff
  [book]
  title = "mdBook 文档"
  description = "从 markdown 文件创建书籍。类似 Gitbook，但用 Rust 实现"
  authors = ["Mathieu David", "Michael-F-Bryan"]

+ [output.html]

+ [output.wordcount]
```

当它将一本书加载到内存时，`mdbook` 会检查您的 `book.toml` 文件，通过查找所有 `output.*` 表来尝试确定使用哪些后端。如果没有提供，它将回退到使用默认的 HTML 渲染器。

值得注意的是，这意味着如果你想添加自己的自定义后端，你也需要确保同时添加HTML后端，即使它的表格保持为空。

现在你只需像平常一样构建你的书，一切应该*Just Work*。

```shell
$ mdbook build
...
2018-01-16 07:31:15 [INFO] (mdbook::renderer): Invoking the "mdbook-wordcount" renderer
mdBook: 126
Command Line Tool: 224
init: 283
build: 145
watch: 146
serve: 292
test: 139
Format: 30
SUMMARY.md: 259
Configuration: 784
Theme: 304
index.hbs: 447
Syntax highlighting: 314
MathJax Support: 153
Rust code specific features: 148
For Developers: 788
Alternative Backends: 710
Contributors: 85
```

我们不需要指定 `wordcount` 后端的完整名称/路径，是因为 `mdbook` 会通过约定来*推断*程序的名称。`foo` 后端的可执行文件通常被称为 `mdbook-foo`，并在 `book.toml` 中有一个对应的 `[output.foo]` 条目。要明确告诉 `mdbook` 应该调用什么命令（它可能需要命令行参数或是一个解释型脚本），你可以使用 `command` 字段。

```diff
  [book]
  title = "mdBook 文档"
  description = "从 markdown 文件创建书籍。类似 Gitbook，但用 Rust 实现"
  authors = ["Mathieu David", "Michael-F-Bryan"]

  [output.html]

[输出字数统计]
+ command = "python /path/to/wordcount.py"


## Configuration

现在想象一下，你不希望统计某一章的字数（可能是生成的文本/代码等）。通常的做法是通过常规的 `book.toml` 配置文件，在你的 `[output.foo]` 表中添加条目。

`Config` 可以大致视为一个嵌套的 hashmap，它允许你调用像 `get()` 这样的方法来访问配置的内容，并通过 `get_deserialized()` 的便捷方法来检索值并自动反序列化为某种任意类型 `T`。

为了实现这一点，我们将创建自己的可序列化 `WordcountConfig` 结构体
它将封装此后端的所有配置。

First add `serde` and `serde_derive` to your `Cargo.toml`,

```
$ cargo add serde serde_derive
```

然后你可以创建配置结构体，

use serde_derive::{Serialize, Deserialize};

...

#[derive(Debug, Default, Serialize, Deserialize)]
#[serde(default, rename_all = "kebab-case")]
pub struct WordcountConfig {
  pub ignores: Vec<String>,
}

现在我们只需要从我们的 `WordcountConfig` 中反序列化，并添加一个检查以确保我们跳过被忽略的章节。

```diff
  fn main() {
      let mut stdin = io::stdin();
      let ctx = RenderContext::from_json(&mut stdin).unwrap();
+     let cfg: WordcountConfig = ctx.config
+         .get_deserialized("output.wordcount")
+         .unwrap_or_default();

for item in ctx.book.iter() {
          if let BookItem::Chapter(ref ch) = *item {
+             if cfg.ignores.contains(&ch.name) {
+                 continue;
+             }
+
              let num_words = count_words(ch);
              println!("{}: {}", ch.name, num_words);
          }
      }
  }

## 输出和表示失败

虽然在构建书籍时将单词计数打印到终端很方便，但也将它们输出到某个文件中可能是个好主意。`mdbook` 告诉后端应该通过 `destination` 字段在 [RenderContext] 中放置任何生成的输出。

```diff
+ use std::fs::{self, File};
+ use std::io::{self, Write};
- use std::io;
  use mdbook::renderer::RenderContext;
  use mdbook::book::{BookItem, Chapter}; /no_think

  fn main() {
    ...

+     let _ = fs::create_dir_all(&ctx.destination);
+     let mut f = File::create(ctx.destination.join("wordcounts.txt")).unwrap();
+
      for item in ctx.book.iter() {
          if let BookItem::Chapter(ref ch) = *item {
              ...

let num_words = count_words(ch);
              println!("{}: {}", ch.name, num_words);
+             writeln!(f, "{}: {}", ch.name, num_words).unwrap();
          }
      }
  }
```

> **注意：** 无法保证目标目录存在或为空（`mdbook` 可能保留之前的文件以便后端进行缓存），因此始终建议使用 `fs::create_dir_all()` 创建该目录。
>
> 如果目标目录已经存在，不要假设它会是空的。为了允许后端缓存之前运行的结果，`mdbook` 可能会在目录中保留旧内容。

总是存在在处理书籍过程中发生错误的可能性（只需看看我们已经写的全部`unwrap()`），因此`mdbook`会将非零退出代码解释为渲染失败。

例如，如果我们想要确保所有章节都有*偶数*个单词，遇到奇数个单词时则报错，那么你可以这样做：

```diff
+ use std::process;
  ... /no_think

  fn main() {
      ...

for item in ctx.book.iter() {
          if let BookItem::Chapter(ref ch) = *item {
              ...

let num_words = count_words(ch);
              println!("{}: {}", ch.name, num_words);
              writeln!(f, "{}: {}", ch.name, num_words).unwrap();

+             if cfg.deny_odds && num_words % 2 == 1 {
+               eprintln!("{} 有奇数个单词！", ch.name);
+               process::exit(1);
+             }
          }
      }
  }

#[derive(Debug, Default, Serialize, Deserialize)]
  #[serde(default, rename_all = "kebab-case")]
  pub struct WordcountConfig {
      pub ignores: Vec<String>,
+     pub deny_odds: bool,
  }

现在，如果我们重新安装后端并构建一本书，

```shell
$ cargo install --path . --force
$ mdbook build /path/to/book
...
2018-01-16 21:21:39 [INFO] (mdbook::renderer): Invoking the "wordcount" renderer
mdBook: 126
Command Line Tool: 224
init: 283
init has an odd number of words!
2018-01-16 21:21:39 [ERROR] (mdbook::renderer): Renderer exited with non-zero return code.
2018-01-16 21:21:39 [ERROR] (mdbook::utils): Error: Rendering failed
2018-01-16 21:21:39 [ERROR] (mdbook::utils):    Caused By: The "mdbook-wordcount" renderer failed
```

正如你可能已经注意到的，插件子进程的输出会立即传递给用户。建议插件遵循“静默规则”，只有在必要时（例如生成错误或警告）才生成输出。

所有环境变量都会传递到后端，允许你使用通常的 `MDBOOK_LOG` 来控制日志的详细程度。

## Wrapping up

虽然这个例子有些人为构造，但希望它足以说明如何为 `mdbook` 创建一个替代后端。如果您觉得它缺少了什么，请不要犹豫，在 [问题跟踪器] 中创建一个 issue，这样我们可以改进用户指南。

本章开头提到的现有后端应该是一个很好的现实示例，所以可以随意浏览源代码或提出问题。


[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[RenderContext]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html
[RenderContext::from_json()]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html#method.from_json
[semver]: https://crates.io/crates/semver
[Book]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html
[Book::iter()]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html#method.iter
[Config]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/config/struct.Config.html
[问题跟踪器]: https://github.com/rust-lang/mdBook/issues
