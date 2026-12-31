# 替代后端

“后端”只是在书籍渲染过程中由 `mdbook` 调用的一个程序。该程序会通过 `stdin` 接收书籍和配置信息的 JSON 表示形式。后端收到这些信息后，可以自由决定如何处理它们。

有关如何使用后端，请参见[配置渲染器](../format/configuration/renderers.md)。

社区已经开发了若干后端。参见[第三方插件] wiki 页面获取可用后端列表。

## 设置

本页将引导你创建一个自己的替代后端，形式是一个简单的单词计数程序。虽然它将使用 Rust 编写，但同样可以使用 Python 或 Ruby 等语言实现。

首先，你要创建一个新的二进制程序，并将 `mdbook-renderer` 作为依赖项。

```shell
$ cargo new --bin mdbook-wordcount
$ cd mdbook-wordcount
$ cargo add mdbook-renderer
```

当我们的 `mdbook-wordcount` 插件被调用时，`mdbook` 会通过插件的 `stdin` 发送 [`RenderContext`] 的 JSON 版本。为了方便起见，有一个 [`RenderContext::from_json()`] 构造函数，可以加载一个 `RenderContext`。

这已包含后端加载书籍所需的全部样板代码。

```rust
// src/main.rs
use std::io;
use mdbook_renderer::RenderContext;

fn main() {
    let mut stdin = io::stdin();
    let ctx = RenderContext::from_json(&mut stdin).unwrap();
}
```

> **注意：** `RenderContext` 包含一个 `version` 字段。这让后端能够判断自己是否与调用它的 `mdbook` 版本兼容。这个 `version` 直接来自 `mdbook` 对应 `Cargo.toml` 中的同名字段。
>
> 建议后端使用 [`semver`] 库检查此字段，并在可能存在兼容性问题时发出警告。

## 检查书籍

现在后端已经有了书籍的一份副本，让我们统计每一章有多少个单词！

由于 `RenderContext` 包含一个 [`Book`] 字段（`book`），而 `Book` 具有 [`Book::iter()`] 方法，可遍历 `Book` 中的所有项目，因此这一步也和第一步一样简单。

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
```

## 启用后端

现在基础功能已经运行起来，我们想真正使用它。首先，安装程序。

```shell
$ cargo install --path .
```

然后 `cd` 到你想要统计单词数的特定书籍目录，并更新其 `book.toml` 文件。

```diff
  [book]
  title = "mdBook Documentation"
  description = "Create book from markdown files. Like Gitbook but implemented in Rust"
  authors = ["Mathieu David", "Michael-F-Bryan"]

+ [output.html]

+ [output.wordcount]
```

当 `mdbook` 将书籍加载到内存时，它会检查你的 `book.toml` 文件，通过查找所有 `output.*` 表来尝试确定要使用哪些后端。如果没有提供，则会回退到使用默认的 HTML 渲染器。

值得注意的是，这意味着如果你想添加自己的自定义后端，还需要确保添加 HTML 后端，即使其表保持为空。

现在你只需像平常一样构建书籍，一切应该 *开箱即用*。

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

我们之所以不需要指定 `wordcount` 后端的完整名称/路径，是因为 `mdbook` 会根据约定*推断*程序名称。`foo` 后端的可执行文件通常称为 `mdbook-foo`，并在 `book.toml` 中具有关联的 `[output.foo]` 条目。要显式告诉 `mdbook` 调用哪个命令（它可能需要命令行参数，或者是一个解释型脚本），你可以使用 `command` 字段。

```diff
  [book]
  title = "mdBook Documentation"
  description = "Create book from markdown files. Like Gitbook but implemented in Rust"
  authors = ["Mathieu David", "Michael-F-Bryan"]

  [output.html]

  [output.wordcount]
+ command = "python /path/to/wordcount.py"
```

## 配置

现在假设你不想统计某一章节的单词数（它可能是生成的文本/代码等）。标准做法是通过通常的 `book.toml` 配置文件，向你的 `[output.foo]` 表添加条目。

`Config` 大致可视为一个嵌套的哈希映射，允许你调用 `get()` 等方法访问配置内容，并有一个 `get_deserialized()` 便捷方法，用于检索值并自动反序列化到任意类型 `T`。

为了实现这一点，我们将创建自己的可序列化 `WordcountConfig` 结构体，用于封装该后端的所有配置。

首先将 `serde` 和 `serde_derive` 添加到你的 `Cargo.toml`，

```
$ cargo add serde serde_derive
```

然后你可以创建配置结构体，

```rust
use serde_derive::{Serialize, Deserialize};

...

#[derive(Debug, Default, Serialize, Deserialize)]
#[serde(default, rename_all = "kebab-case")]
pub struct WordcountConfig {
  pub ignores: Vec<String>,
}
```

现在我们需要从 `RenderContext` 中反序列化出 `WordcountConfig`，然后添加一个检查，以确保我们跳过被忽略的章节。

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
```

## 输出与报告失败

虽然在构建书籍时将单词计数打印到终端很方便，将它们输出到某个文件也可能是个好主意。`mdbook` 通过 [`RenderContext`] 中的 `destination` 字段告诉后端应将任何生成的输出放置在哪里。

```diff
+ use std::fs::{self, File};
+ use std::io::{self, Write};
- use std::io;
  use mdbook::renderer::RenderContext;
  use mdbook::book::{BookItem, Chapter};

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

> **注意：** 不保证目标目录一定存在或为空（`mdbook` 可能保留之前的内容，以便后端进行缓存），因此始终最好使用 `fs::create_dir_all()` 创建它。
>
> 如果目标目录已存在，不要假设它会是空的。为了让后端缓存之前运行的结果，`mdbook` 可能会在目录中留下旧内容。

在处理书籍时总是可能发生错误（只需看看我们已经写过的所有 `unwrap()`），因此 `mdbook` 会将非零退出代码解释为渲染失败。

例如，如果我们想确保所有章节都有*偶数*个单词，遇到奇数时则报错退出，那么你可以这样做：

```diff
+ use std::process;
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
+               eprintln!("{} has an odd number of words!", ch.name);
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
```

现在，如果我们重新安装后端并构建书籍，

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

正如你可能已经注意到的，插件子进程的输出会立即传递给用户。鼓励插件遵循“沉默规则”，只在必要时生成输出（例如生成过程中的错误或警告）。

所有环境变量都会传递给后端，允许你使用通常的 `MDBOOK_LOG` 来控制日志详细级别。

## 总结

尽管这个示例有些刻意，但希望它足以展示如何为 `mdbook` 创建替代后端。如果你觉得还缺少什么，不要犹豫，在[问题跟踪器]中提交一个问题，以便我们改进用户指南。

本章开头提到的现有后端应该能很好地展示实际项目中如何实现，因此欢迎快速浏览源代码或提问。

[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[`RenderContext`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html
[`RenderContext::from_json()`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html#method.from_json
[`semver`]: https://crates.io/crates/semver
[`Book`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html
[`Book::iter()`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html#method.iter
[`Config`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/config/struct.Config.html
[问题跟踪器]: https://github.com/rust-lang/mdBook/issues
