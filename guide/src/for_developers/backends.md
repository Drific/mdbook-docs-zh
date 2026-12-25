# 替代后端

一个“后端”只是`mdbook`在渲染书籍过程中会调用的一个程序。该程序通过`stdin`接收书籍的JSON表示和配置信息。一旦后端接收到这些信息，它可以自由地做任何它想做的事情。

参见[配置渲染器](../format/configuration/renderers.md)以获取有关使用后端的更多信息。

社区开发了几个后端。
参见[第三方插件]wiki页面以获取可用后端的列表。

## 设置环境

本页将引导您创建自己的替代后端，形式为一个简单的单词计数程序。虽然它将用Rust编写，但使用Python或Ruby等语言来完成也是完全可以的。

首先，您需要创建一个新的二进制程序并将 `mdbook-renderer` 作为依赖项添加。

```shell
$ cargo new --bin mdbook-wordcount
$ cd mdbook-wordcount
$ cargo add mdbook-renderer
```

当我们的 `mdbook-wordcount` 插件被调用时，`mdbook` 会通过插件的 `stdin` 发送一个 [`RenderContext`] 的 JSON 版本。为了方便，有一个 [`RenderContext::from_json()`] 构造函数，可以用来加载 `RenderContext`。

这是我们的后端加载书籍所需的所有样板代码。

```rust
// src/main.rs
use std::io;
use mdbook_renderer::RenderContext;
```

fn main() {
    let mut stdin = io::stdin();
    let ctx = RenderContext::from_json(&mut stdin).unwrap();
}

> **注意:** `RenderContext` 包含一个 `version` 字段。这可以让后端判断它们是否与调用它的 `mdbook` 版本兼容。这个 `version` 直接来自 `mdbook` 的 `Cargo.toml` 文件中的相应字段。
>
> 建议后端使用 [`semver`] crate 检查这个字段，并在可能存在兼容性问题时发出警告。

## 查看书籍

现在我们的后端有一份书的副本，让我们来统计每个章节有多少单词！

因为 `RenderContext` 包含一个 [`Book`] 字段 (`book`)，而 `Book` 有一个 [`Book::iter()`] 方法用于遍历 `Book` 中的所有项，所以这一步和第一步一样简单。

```rust

fn main() {
    let mut stdin = io::stdin();
    let ctx = RenderContext::from_json(&mut stdin).unwrap();
}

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
```

## 启用后端

现在我们已经掌握了基础知识，接下来我们要实际使用它。首先，安装程序。

```shell
$ cargo install --path .
```

然后 `cd` 到你想要统计单词数量的书籍目录，并更新其 `book.toml` 文件。

```diff
  [书籍]
  title = "mdBook 文档"
  description = "从 Markdown 文件创建书籍。类似于 Gitbook，但用 Rust 实现"
  authors = ["Mathieu David", "Michael-F-Bryan"]
```

+ [output.html]

+ [输出.单词数]
```

当 `mdbook` 加载一本书到内存时，它会检查你的 `book.toml` 文件，通过查找所有 `output.*` 表来尝试确定要使用哪些后端。如果没有提供任何后端配置，它将回退到使用默认的 HTML 渲染器。

值得注意的是，如果你想要添加自己的自定义后端，你也需要确保添加HTML后端，即使其表格保持为空。

现在你只需要像平常一样构建你的书，一切应该*正常运行*。

```shell
$ mdbook build
...
2018-01-16 07:31:15 [INFO] (mdbook::renderer): 调用 "mdbook-wordcount" 渲染器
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
Rust 代码特定功能: 148
For Developers: 788
Alternative Backends: 710
Contributors: 85
```

我们不需要指定 `wordcount` 后端的全名/路径，是因为 `mdbook` 会通过约定来 *推断* 程序的名称。`foo` 后端的可执行文件通常被称为 `mdbook-foo`，并且在 `book.toml` 中有一个关联的 `[output.foo]` 进行配置。要明确告诉 `mdbook` 要调用的命令（该命令可能需要命令行参数或是一个解释脚本），你可以使用 `command` 字段。

```diff
  [书]
  title = "mdBook 文档"
  description = "从 Markdown 文件创建书籍。类似于 Gitbook，但用 Rust 实现"
  authors = ["Mathieu David", "Michael-F-Bryan"]
```

[输出.html]

[output.wordcount]
+ command = "python /path/to/wordcount.py"

## 配置

现在假设你不想计算某个章节的单词数量
（它可能是生成的文本/代码等）。标准的做法是通过
通常的 `book.toml` 配置文件，向你的 `[output.foo]`
表中添加项。

`Config` 可以大致看作是一个嵌套的哈希表，允许你调用如 `get()` 这样的方法来访问配置内容，并且提供了一个 `get_deserialized()` 方便方法来获取值并自动反序列化为任意类型 `T`。

为了实现这一点，我们将创建自己的可序列化的 `WordcountConfig` 结构体，该结构体将封装此后端的所有配置。

首先在你的 `Cargo.toml` 中添加 `serde` 和 `serde_derive`，

```
$ cargo add serde serde_derive
```

然后你可以创建配置结构体，

```rust
use serde_derive::{Serialize, Deserialize};
```

...

#[derive(Debug, Default, Serialize, Deserialize)]
#[serde(default, rename_all = "kebab-case")]
pub struct WordcountConfig {
  pub 忽略: Vec<String>,
}

现在我们只需要从 `RenderContext` 中反序列化 `WordcountConfig`，然后添加一个检查以确保跳过忽略的章节。

```diff
  fn main() {
      let mut stdin = io::stdin();
      let ctx = RenderContext::from_json(&mut stdin).unwrap();
+     let cfg: WordcountConfig = ctx.config
+         .get_deserialized("output.wordcount")
+         .unwrap_or_default();
```

```rust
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
```

## 输出和信号失败

虽然在构建书籍时将单词计数打印到终端是不错的，但也将它们输出到某个文件中可能也是一个好主意。`mdbook` 通过 [`RenderContext`] 中的 `destination` 字段告诉后端应该将任何生成的输出放置在哪里。

```diff
+ 使用 std::fs::{self, File};
+ 使用 std::io::{self, Write};
- 使用 std::io;
  使用 mdbook::renderer::RenderContext;
  使用 mdbook::book::{BookItem, Chapter};
```

fn main() {
    ...

+     let _ = fs::create_dir_all(&ctx.destination);
+     let mut f = File::create(ctx.destination.join("单词计数.txt")).unwrap();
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

> **注意:** 目标目录可能存在或非空（`mdbook` 可能会保留之前的文件以便后端缓存），因此最好使用 `fs::create_dir_all()` 来创建它。
>
> 如果目标目录已经存在，不要假设它是空的。为了允许后端缓存之前运行的结果，`mdbook` 可能会保留旧的内容在目录中。

在处理一本书时总是有可能会发生错误（只需看看我们已经写的所有`unwrap()`），因此`mdbook`会将非零退出代码解释为渲染失败。

例如，如果我们想确保所有章节的单词数量为*偶数*，在遇到奇数时发出错误，则可以这样做：

```diff
+ 使用 std::process;
  ...

fn main() {
      ...

for item in ctx.book.iter() {
          if let BookItem::Chapter(ref ch) = *item {
              ...

let num_words = count_words(ch);
              println!("{}: {}", ch.name, num_words);
              writeln!(f, "{}: {}", ch.name, num_words).unwrap();

+             if cfg.deny_odds && num_words % 2 == 1 {
+               eprintln!("{} 的单词数量是奇数！", ch.name);
+               process::exit(1);
+             }
          }
      }
  }

#[derive(Debug, Default, Serialize, Deserialize)]
  #[serde(default, rename_all = "kebab-case")]
  pub struct WordcountConfig {
      pub 忽略: Vec<String>,
+     pub 禁止奇数: bool,
  }
```

现在，如果我们重新安装后端并构建一本书，

```shell
$ cargo install --path . --force
$ mdbook build /path/to/book
...
2018-01-16 21:21:39 [INFO] (mdbook::renderer): 调用 "wordcount" 渲染器
mdBook: 126
Command Line Tool: 224
init: 283
init 的单词数量为奇数！
2018-01-16 21:21:39 [ERROR] (mdbook::renderer): 渲染器退出，返回码非零。
2018-01-16 21:21:39 [ERROR] (mdbook::utils): 错误：渲染失败
2018-01-16 21:21:39 [ERROR] (mdbook::utils):    由原因： "mdbook-wordcount" 渲染器失败
```

您可能已经注意到，插件的子进程输出会被立即传递给用户。鼓励插件遵循“沉默原则”，即仅在必要时生成输出（例如，在生成过程中出现错误或警告时）。

所有环境变量都会传递到后端，允许你使用常规的 `MDBOOK_LOG` 来控制日志的详细程度。

## 结束语

虽然有些人为化，但希望这个例子足以展示如何为 `mdbook` 创建一个替代后端。如果你觉得还缺少什么，不要犹豫，在 [issue tracker] 中创建一个 issue，这样我们就可以改进用户指南。

本章开头提到的现有后端可以作为一个很好的示例，展示在实际中是如何实现的，因此您可以随意浏览源代码或提出问题。

[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[`RenderContext`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html
[`RenderContext::from_json()`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html#method.from_json
[`semver`]: https://crates.io/crates/semver
[`Book`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html
[`Book::iter()`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html#method.iter
[`Config`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/config/struct.Config.html
[问题跟踪器]: https://github.com/rust-lang/mdBook/issues