# 替代后端

一个“后端”只是一个程序，`mdbook` 在渲染书籍过程中会调用该程序。此程序会通过 `stdin` 接收书籍的 JSON 表示形式以及配置信息。后端接收到这些信息后可以自由地执行任意操作。

有关使用后端的更多信息，请参阅 [配置渲染器](../format/configuration/renderers.md)。

社区已经开发了几个后端。
请参阅 [第三方插件](https://github.com/rust-lang/mdBook/wiki/Third-party-plugins) 页面以获取可用后端的列表。

## 设置

本页将指导您创建一个简单的单词计数程序形式的替代后端。
虽然该程序将用 Rust 编写，但也可以使用如 Python 或 Ruby 等其他语言来完成。

首先，您需要创建一个新的二进制程序，并将 `mdbook-renderer` 作为依赖项添加。

```shell
$ cargo new --bin mdbook-wordcount
$ cd mdbook-wordcount
$ cargo add mdbook-renderer
```

当 `mdbook-wordcount` 插件被调用时，`mdbook` 会通过插件的 `stdin` 发送一个 JSON 格式的 `RenderContext`。
为了方便，有一个 `RenderContext::from_json()` 构造函数，可以加载 `RenderContext`。

这是我们的后端加载书籍所必需的全部样板代码。

```rust
// src/main.rs
use std::io;
use mdbook_renderer::RenderContext;

fn main() {
    let mut stdin = io::stdin();
    let ctx = RenderContext::from_json(&mut stdin).unwrap();
}
```

> **注意：** `RenderContext` 包含一个 `version` 字段。这可以让后端判断它是否与调用它的 `mdbook` 版本兼容。
> 这个 `version` 直接来自 `mdbook` 的 `Cargo.toml` 文件中的相应字段。
>
> 建议后端使用 [`semver`] crate 来检查这个字段，并在可能有兼容性问题时发出警告。

## 检查书籍

现在我们的后端拥有一份书籍的副本，让我们来统计每个章节中的单词数量！

由于 `RenderContext` 包含一个 `Book` 字段 (`book`)，并且 `Book` 有一个 `Book::iter()` 方法用于遍历 `Book` 中的所有项，所以这一步骤也非常简单。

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

现在我们已经有了基本的功能，我们希望实际使用它。首先，安装该程序。

```shell
$ cargo install --path .
```

然后切换到您想统计单词数的特定书籍目录，并更新其 `book.toml` 文件。

```diff
  [book]
  title = "mdBook Documentation"
  description = "Create book from markdown files. Like Gitbook but in Rust"
  authors = ["The Rust Team"]
  repository = "https://github.com/rust-lang/mdBook"
  copyright = "2016-2019"
  version = "0.4.0"

+ [output.wordcount]
```

在安装插件后，重新构建书籍：

```shell
$ mdbook build
2018-01-16 11:05:43 [INFO] (mdbook::renderer): Invoking the "wordcount" renderer
2018-01-16 11:05:43 [INFO] (mdbook::renderer): Renderer exited with return code 0
```

可以看到，这个插件的输出被直接传递给用户。插件遵循“沉默规则”，只在必要时生成输出（例如生成错误或警告）。

所有环境变量都会传递给后端，允许您使用常规的 `MDBOOK_LOG` 来控制日志的详细程度。

## 总结

虽然这个例子很牵强，但希望它能展示如何为 `mdbook` 创建一个替代后端。
如果您觉得缺少了什么，不妨在 [问题跟踪器](https://github.com/rust-lang/mdBook/issues) 中创建一个 issue，以便我们可以改进用户指南。

本章开头提到的现有后端可以作为实际操作的很好范例，您可以随意浏览其源代码或提出问题。


[Third Party Plugins]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[`RenderContext`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html
[`RenderContext::from_json()`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html#method.from_json
[`semver`]: https://crates.io/crates/semver
[`Book`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html
[`Book::iter()`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html#method.iter
[`Config`]: https://docs.rs/mdbook-renderer/latest/mdbook_renderer/config/struct.Config.html
[issue tracker]: https://github.com/rust-lang/mdBook/issues
[问题跟踪器]: https://github.com/rust-lang/mdBook/issues
[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[配置渲染器]: ../format/configuration/renderers.md
[gitbook但用rust编写]: ../format/configuration/renderers.md
[mdbook]: https://github.com/rust-lang/mdBook
[mdbook的cargo.toml文件]: https://github.com/rust-lang/mdBook/blob/master/Cargo.toml
[mdbook仓库]: https://github.com/rust-lang/mdBook
[mdbook文档]: https://rust-lang.github.io/mdBook/ 请将这些链接替换为您实际需要的链接。由于文档中的链接可能与您的需求不一致，因此请根据实际需求进行调整。
