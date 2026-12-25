# 预处理器

预处理器只不过是书本加载后立即运行的一段代码，在书本渲染之前对其进行更新和修改。可能的使用场景包括：

- 创建自定义助手如 `\{{#include /path/to/file.md}}`
- 用其 MathJax 相当的表达式替换 latex 风格的表达式（`$$ \frac{1}{3} $$`）

参见[配置预处理器](../format/configuration/preprocessors.md)以获取有关使用预处理器的更多信息。

## MDBook集成

MDBook 使用一种相对简单的机制来发现第三方插件。
在 `book.toml` 中添加一个新的表（例如 `[preprocessor.foo]` 用于 `foo` 预处理器），然后 `mdbook` 将尝试在构建过程中调用 `mdbook-foo` 程序。

一旦预处理器被定义并且构建过程开始，mdBook 会执行在 `preprocessor.foo.command` 键中定义的命令两次。
第一次运行预处理器以确定它是否支持给定的渲染器。
mdBook 会向进程传递两个参数：第一个参数是字符串 `supports`，第二个参数是渲染器名称。
如果预处理器支持给定的渲染器，它应该退出并返回状态码 0，否则返回非零状态码。

如果预处理器支持渲染器，则mdbook会再次运行它，并通过stdin传递JSON数据。
该JSON由`[context, book]`数组组成，其中`context`是序列化对象[`PreprocessorContext`]，而`book`是一个包含书籍内容的[`Book`]对象。

预处理器应将 [`Book`] 对象的 JSON 格式返回到标准输出，包含任何它希望进行的修改。

最简单的入门方法是创建您自己的`Preprocessor` trait实现（例如在`lib.rs`中），然后创建一个shell二进制文件，将输入转换为正确的`Preprocessor`方法。为了方便起见，`examples/`目录下有一个[示例空操作预处理器]，可以轻松地适应其他预处理器。

<details>
<summary>示例无操作预处理器</summary>

```rust
// nop-preprocessors.rs
```

{{#include ../../../examples/nop-preprocessor.rs}}
```
</details>

## 实现预处理器的提示

通过将 `mdbook-preprocessor` 作为库引入，预处理器可以访问处理书籍的现有基础设施。

例如，一个自定义预处理器可以使用
[`parse_input()`] 函数将 JSON 反序列化为写入 `stdin` 的内容。然后，可以通过 [`Book::for_each_mut()`] 对 `Book` 的每一章进行就地修改，最后使用 `serde_json` crate 将其写入 `stdout`。

章节可以通过直接访问（通过递归遍历章节）或使用 `Book::for_each_mut()` 方便方法来访问。

`chapter.content`只是一个字符串，恰好是Markdown格式的。虽然你可以使用正则表达式或手动查找并替换，但你可能希望将输入转换为更便于计算机处理的形式。[`mdbook-markdown`] crate暴露了mdBook使用的[`pulldown-cmark`][pc] crate来解析Markdown。[`pulldown-cmark-to-cmark`][pctc] crate可以将事件转换回Markdown文本。

以下代码块展示了如何从 Markdown 中移除所有强调格式，而不意外地破坏文档。

```rust
{{#rustdoc_include ../../../examples/remove-emphasis/mdbook-remove-emphasis/src/main.rs:remove_emphasis}}
```

参见[重点示例源代码][emphasis-example]以获取更多详情。

## 使用不同语言实现预处理器

mdBook 使用 stdin 和 stdout 与预处理器通信，这使得用 Rust 以外的语言实现预处理器变得容易。
以下代码展示了如何用 Python 实现一个简单的预处理器，该预处理器将修改第一章的内容。
下面的示例遵循上面的配置，其中 `preprocessor.foo.command` 实际上指向一个 Python 脚本。

```python
import json
import sys
```

```python
if __name__ == '__main__':
    if len(sys.argv) > 1: # 我们检查是否接收到任何参数
        if sys.argv[1] == "supports": 
            # 既然我们接收到参数，可以返回退出状态码0，因为其他参数只是渲染器的名称
            sys.exit(0)
```

# 从标准输入加载上下文和书籍表示
    context, book = json.load(sys.stdin)
    # 现在，我们只需修改第一个章节的内容
    book['items'][0]['Chapter']['content'] = '# 你好'
    # 我们已经完成了书籍的修改，可以直接将其打印到标准输出
    print(json.dumps(book))
```

## 日志记录

您可以将预处理器输出连接到MdBook的日志记录器，如[log-preprocessor 示例]所示：

```rust,ignore
fn run(&self, _ctx: &PreprocessorContext, book: Book) -> Result<Book> {
    init_logger();
    info!("它能运行");
    warn!("它能运行");
    Ok(book)
}
```

[强调示例]: https://github.com/rust-lang/mdBook/tree/main/examples/remove-emphasis/
[pc]: https://crates.io/crates/pulldown-cmark
[pctc]: https://crates.io/crates/pulldown-cmark-to-cmark
[一个不操作的预处理器示例]: https://github.com/rust-lang/mdBook/blob/main/examples/nop-preprocessor.rs
[`parse_input()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/fn.parse_input.html
[`Book::for_each_mut()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html#method.for_each_mut
[`PreprocessorContext`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/struct.PreprocessorContext.html
[`Book`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html
[`mdbook-markdown`]: https://docs.rs/mdbook-markdown/latest/mdbook_markdown/
[日志预处理器示例]: https://github.com/rust-lang/mdBook/tree/main/examples/log-preprocessor/