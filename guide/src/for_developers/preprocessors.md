# 前置处理器

前置处理器只是一个在加载书籍后和渲染前运行的代码片段，可以更新和修改书籍内容。可能的用途包括：

- 创建自定义助手，如 `\{{#include /path/to/file.md}}`
- 将 LaTeX 风格的表达式（如 `$$ \frac{1}{3} $$`）替换为其 MathJax 等价形式

有关使用前置处理器的更多信息，请参见 [配置前置处理器](../format/configuration/preprocessors.md)。

## 集成 MDBook

MDBook 使用一个简单的机制来发现第三方插件。
在 `book.toml` 中添加一个新的表（例如 `[preprocessor.foo]` 用于 `foo` 前置处理器），然后 `mdbook` 会在构建过程中尝试调用 `mdbook-foo` 程序。

一旦定义了前置处理器并且构建过程开始后，mdBook 会执行 `preprocessor.foo.command` 键定义的命令两次。
第一次运行前置处理器以确定它是否支持给定的渲染器。
mdBook 会向进程传递两个参数：第一个参数是字符串 `supports`，第二个参数是渲染器名称。
如果前置处理器支持给定的渲染器，则应退出状态码为 0，否则返回非零退出码。

如果前置处理器支持渲染器，mdBook 会第二次运行它，通过标准输入传递 JSON 数据。
JSON 数据由 `[context, book]` 数组组成，其中 `context` 是序列化的对象 `[PreprocessorContext]`，`book` 是包含书籍内容的 `[Book]` 对象。

前置处理器应通过标准输出返回 `[Book]` 对象的 JSON 格式，包含任何所需的修改。

最简单的方法是通过实现 `Preprocessor` 特性（例如在 `lib.rs` 中）创建自己的实现，然后创建一个 shell 二进制文件将输入转换为正确的 `Preprocessor` 方法。
为了方便，`examples/` 目录中有一个 [示例空操作前置处理器] 可以轻松地用于其他前置处理器。

<details>
<summary>示例空操作前置处理器</summary>

```rust
// nop-preprocessors.rs

{{#include ../../../examples/nop-preprocessor.rs}}
```
</details>

## 实现前置处理器的提示

通过将 `mdbook-preprocessor` 作为库引入，前置处理器可以访问现有的处理书籍的基础设施。

例如，自定义前置处理器可以使用
[`parse_input()`] 函数将 JSON 数据反序列化为从标准输入读取的数据。
然后可以通过 `Book::for_each_mut()` 方法逐章修改 `Book` 的内容，并使用 `serde_json` 库将修改后的内容输出到标准输出。

可以通过直接递归遍历章节或使用 `Book::for_each_mut()` 方法来访问章节。

章节的内容是一个字符串，正好是 Markdown。虽然可以使用正则表达式或手动查找替换，但你可能更希望将输入转换为更便于计算机处理的格式。
`mdbook-markdown` 库暴露了 `mdBook` 使用的 `pulldown-cmark` 库，用于解析 Markdown。`pulldown-cmark-to-cmark` 库可以将事件转换回 Markdown 文本。

以下代码块展示了如何移除 Markdown 中的所有斜体标记，而不影响文档结构。

```rust
{{#rustdoc_include ../../../examples/remove-emphasis/mdbook-remove-emphasis/src/main.rs:remove_emphasis}}
```

更多详细信息请参见 [完整示例源码][emphasis-example]。

## 使用其他语言实现前置处理器

MDBook 通过标准输入和标准输出与前置处理器通信，这使得使用其他语言实现前置处理器变得容易。
以下代码展示了如何用 Python 实现一个简单的前置处理器，它将修改书籍的第一个章节的内容。
下面的例子遵循上面的配置，其中 `preprocessor.foo.command` 实际指向一个 Python 脚本。

```python
import json
import sys


if __name__ == '__main__':
    if len(sys.argv) > 1: # 我们检查是否接收到任何参数
        if sys.argv[1] == "supports": 
            # 如果我们支持，则返回退出状态码 0，因为其他参数将是渲染器的名称
            sys.exit(0)

    # 从标准输入加载上下文和书籍表示
    context, book = json.load(sys.stdin)
    # 现在，我们可以直接修改第一个章节的内容
    book['items'][0]['Chapter']['content'] = '# Hello'
    # 我们完成对书籍的修改，可以直接将其输出到标准输出
    print(json.dumps(book))
```

## 日志记录

你可以将前置处理器的输出连接到 MdBook 的日志记录器，如 [log-preprocessor 示例] 所示：

```rust,ignore
fn run(&self, _ctx: &PreprocessorContext, book: Book) -> Result<Book> {
    init_logger();
    info!("It works");
    warn!("It works");
    Ok(book)
}
```

[emphasis-example]: https://github.com/rust-lang/mdBook/tree/main/examples/remove-emphasis/
[pc]: https://crates.io/crates/pulldown-cmark
[pctc]: https://crates.io/crates/pulldown-cmark-to-cmark
[an example no-op preprocessor]: https://github.com/rust-lang/mdBook/blob/main/examples/nop-preprocessor.rs
[`parse_input()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/fn.parse_input.html
[`Book::for_each_mut()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html#method.for_each_mut
[`PreprocessorContext`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/struct.PreprocessorContext.html
[`Book`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html
[`mdbook-markdown`]: https://docs.rs/mdbook-markdown/latest/mdbook_markdown/
[log-preprocessor example]: https://github.com/rust-lang/mdBook/tree/main/examples/log-preprocessor/
