# 替代后端

一个“后端”实际上只是一个程序，该程序会在 `mdbook` 渲染书籍过程中被调用。这个程序通过标准输入接收书籍的 JSON 表示形式和配置信息。一旦后端接收到这些信息，它可以自由地进行任何操作。

有关使用后端的更多信息，请参阅 [配置渲染器](../format/configuration/renderers.md)。

社区已经开发了多个后端。
请参阅 [第三方插件](https://github.com/rust-lang/mdBook/wiki/Third-party-plugins) 页面以获取可用后端列表。

## 设置

本页将引导您创建一个简单的单词计数程序作为替代后端。尽管它将用 Rust 编写，但也可以使用像 Python 或 Ruby 这样的语言来完成。

首先，您需要创建一个新的二进制程序并将 `mdbook-renderer` 添加为依赖项。

```shell
$ cargo new --bin mdbook-wordcount
$ cd mdbook-wordcount
$ cargo add mdbook-renderer
```

当我们的 `mdbook-wordcount` 插件被调用时，`mdbook` 会通过插件的标准输入向其发送一个表示 `RenderContext` 的 JSON 版本。为了方便，有一个 `RenderContext::from_json()` 构造函数可以从标准输入加载 `RenderContext`。

这是我们的后端加载书籍所需的全部样板代码。

```rust
// src/main.rs
use std::io;
use mdbook_renderer::RenderContext;

fn main() {
    let mut stdin = io::stdin();
    let ctx = RenderContext::from_json(&mut stdin).unwrap();
}
```

> **注意：** `RenderContext` 包含一个 `version` 字段。这使得后端可以确定它们是否与调用它的 `mdbook` 版本兼容。这个 `version` 直接来自于 `mdbook` 的 `Cargo.toml` 文件中的相应字段。
>
> 建议后端使用 `semver` 库来检查这个字段，并在可能存在兼容性问题时发出警告。

## 检查书籍

现在我们的后端有了书籍的副本，让我们来统计每个章节的单词数量！

因为 `RenderContext` 包含一个 `Book` 字段（`book`），并且 `Book` 有一个 `iter()` 方法用于遍历 `Book` 中的所有项目，所以这一步与第一步一样简单。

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

要启用后端，需要重新安装它并构建书籍。

```shell
$ cargo install --path . --force
$ mdbook build /path/to/book
...
2018-01-16 21:21:39 [INFO] (mdbook::renderer): 调用 "wordcount" 后端
mdBook: 126
Command Line Tool: 224
init: 283
init 有奇数个单词！
2018-01-16 21:21:39 [ERROR] (mdbook::renderer): 后端退出时返回非零状态码。
2018-01-16 21:21:39 [ERROR] (mdbook::utils): 错误：渲染失败
2018-01-16 21:21:39 [ERROR] (mdbook::utils):    原因： "mdbook-wordcount" 后端失败
```

如您所见，插件的子进程输出会被立即传递给用户。建议插件遵循“静默规则”，仅在必要时生成输出（例如生成时的错误或警告）。

所有环境变量都会传递给后端，允许您使用常见的 `MDBOOK_LOG` 来控制日志详细程度。

## 总结

尽管这个示例有些牵强，但它应该足以展示如何为 `mdbook` 创建一个替代后端。如果您觉得缺少某些内容，请随时在 [问题跟踪器](https://github.com/rust-lang/mdBook/issues) 中创建一个问题，以便我们可以改进用户指南。

前面提到的现有后端应该作为实际应用的很好示例，因此您可以查阅源代码或提出问题。

[第三方插件](https://github.com/rust-lang/mdBook/wiki/Third-party-plugins)  
[`RenderContext`](https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html)  
[`RenderContext::from_json()`](https://docs.rs/mdbook-renderer/latest/mdbook_renderer/struct.RenderContext.html#method.from_json)  
[`semver`](https://crates.io/crates/semver)  
[`Book`](https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html)  
[`Book::iter()`](https://docs.rs/mdbook-renderer/latest/mdbook_renderer/book/struct.Book.html#method.iter)  
[`Config`](https://docs.rs/mdbook-renderer/latest/mdbook_renderer/config/struct.Config.html)  
[问题跟踪器](https://github.com/rust-lang/mdBook/issues)
