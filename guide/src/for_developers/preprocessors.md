# 预处理器

预处理器仅是用于在加载书籍后立即运行的代码，以在渲染前更新和修改书籍。可能的应用场景包括：

- 创建自定义辅助功能，如 `\{{#include /path/to/file.md}}`
- 将 LaTeX 风格的表达式（如 `$$ \frac{1}{3} $$`）替换成 MathJax 等价表达式

更多关于使用预处理器的信息请参阅 [配置预处理器](../format/configuration/preprocessors.md)。

## 集成 MDBook

MDBook 使用一种相当简单的机制来发现第三方插件。在 `book.toml` 中添加一个新的表（例如 `[preprocessor.foo]` 对于 `foo` 预处理器），然后 `mdbook` 将尝试在构建过程中调用 `mdbook-foo` 程序。

一旦预处理器被定义并且构建过程开始，mdBook 将执行命令定义在 `preprocessor.foo.command` 键中的命令两次。第一次运行预处理器以确定它是否支持给定的渲染器。mdBook 向进程传递两个参数：第一个参数是字符串 `supports`，第二个参数是渲染器名称。如果预处理器支持给定的渲染器，它应该以退出状态码 0 结束；否则，返回非零退出状态码。

如果预处理器支持渲染器，那么 mdbook 将第二次运行预处理器，通过标准输入传递 JSON 数据。JSON 数据包含 `[context, book]` 数组，其中 `context` 是 `PreprocessorContext` 对象的序列化版本，`book` 是包含书籍内容的 `Book` 对象。

预处理器应该通过标准输出返回修改后的 `Book` 对象的 JSON 格式。

最简单的方法是通过创建您自己的 `Preprocessor` 特性的实现（例如在 `lib.rs` 中），然后创建一个 shell 二进制文件，将输入转换为正确的 `Preprocessor` 方法。方便的是，`examples/` 目录中有一个 [示例无操作预处理器]，可以轻松地适应其他预处理器。

<details>
<summary>示例无操作预处理器</summary>

```rust
// nop-preprocessors.rs

{{#include ../../../examples/nop-preprocessor.rs}}
```
</details>

## 实现预处理器的提示

通过引入 `mdbook-preprocessor` 库，预处理器可以获得处理书籍的现有基础设施。

例如，自定义预处理器可以使用 `parse_input()` 函数将 JSON 数据从标准输入反序列化。然后，可以通过 `Book::for_each_mut()` 方法对 `Book` 中的每一章进行就地修改，并使用 `serde_json` 库将修改后的结果写入标准输出。

可以通过直接递归遍历章节或使用 `Book::for_each_mut()` 方法访问章节。

`chapter.content` 是一个字符串，恰好是 Markdown。虽然可以使用正则表达式或手动查找替换，但您可能希望将其转换为更便于计算机处理的格式。`mdbook-markdown` 库暴露了 `pulldown-cmark` 库用于解析 Markdown。`pulldown-cmark-to-cmark` 库可以将事件转换回 Markdown 文本。

以下代码块展示了如何从 Markdown 中删除所有强调内容，而不会意外破坏文档。

```rust
{{#rustdoc_include ../../../examples/remove-emphasis/mdbook-remove-emphasis/src/main.rs:remove_emphasis}}
```

有关更多详细信息，请参阅 [完整示例源代码][emphasis-example]。

## 使用不同语言实现预处理器

mdBook 通过标准输入和标准输出与预处理器通信，这使得使用其他语言实现预处理器变得容易。以下代码展示了如何使用 Python 实现一个简单的预处理器，它将修改第一个章节的内容。下面的示例遵循上述配置，`preprocessor.foo.command` 实际指向一个 Python 脚本。

```python
import json
import sys


if __name__ == '__main__':
    if len(sys.argv) > 1: # 我们检查是否接收到任何参数
        if sys.argv[1] == "supports": 
            # 然后我们可以返回退出状态码 0，因为另一个参数将是渲染器名称
            sys.exit(0)

    # 从标准输入加载 context 和 book 表示
    context, book = json.load(sys.stdin)
    # 现在，我们可以修改第一个章节的内容
    book['items'][0]['Chapter']['content'] = '# Hello'
    # 我们完成了书籍的修改，可以直接将其打印到标准输出
    print(json.dumps(book))
```

## 日志

您可以通过插入选项将预处理器输出连接到 MdBook 的日志系统，如 [log-preprocessor 示例] 所示：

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
[示例无操作预处理器]: https://github.com/rust-lang/mdBook/blob/main/examples/nop-preprocessor.rs
[`parse_input()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/fn.parse_input.html
[`Book::for_each_mut()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html#method.for_each_mut
[`PreprocessorContext`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/struct.PreprocessorContext.html
[`Book`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html
[`mdbook-markdown`]: https://docs.rs/mdbook-markdown/latest/mdbook_markdown/
[log-preprocessor 示例]: https://github.com/rust-lang/mdBook/tree/main/examples/log-preprocessor/
