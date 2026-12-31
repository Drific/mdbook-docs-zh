# 预处理程序

*预处理程序* 只是一段在书籍加载之后、渲染之前立即运行的代码，允许你更新和修改这本书。可能的使用场景包括：

- 创建自定义辅助语法，如 `\{{#include /path/to/file.md}}`
- 用 MathJax 等效表达式替换 LaTeX 风格表达式（`$$ \frac{1}{3} $$`）

如需了解如何使用预处理程序，请参见[配置预处理程序](../format/configuration/preprocessors.md)。

## 接入 MDBook

MDBook 使用一个相当简单的机制来发现第三方插件。
系统会在 `book.toml` 中添加一个新表（例如，为 `foo` 预处理程序添加 `[preprocessor.foo]`），然后 `mdbook` 会尝试在构建过程中调用 `mdbook-foo` 程序。

一旦定义了预处理程序并开始构建过程，mdBook 会执行 `preprocessor.foo.command` 键中定义的命令两次。
第一次运行预处理程序，以确定它是否支持给定的渲染器。
mdBook 向该进程传递两个参数：第一个参数是字符串 `supports`，第二个参数是渲染器名称。
如果预处理程序支持给定的渲染器，则应以状态码 0 退出；如果不支持，则应返回非零退出码。

如果预处理程序支持该渲染器，mdbook 会第二次运行它，并将 JSON 数据传入 stdin。
JSON 是一个数组 `[context, book]`，其中 `context` 是序列化后的 [`PreprocessorContext`] 对象，`book` 是包含书籍内容的 [`Book`] 对象。

预处理程序应将 [`Book`] 对象的 JSON 格式输出到 stdout，并附带它希望执行的任何修改。

最简单的入门方式是自己实现 `Preprocessor` trait（例如在 `lib.rs` 中实现），然后创建一个 shell 二进制文件，将输入转换为正确的 `Preprocessor` 方法。为方便起见，`examples/` 目录中有[一个空操作预处理程序示例]，它可以很容易地改编为其他预处理程序。

<details>
<summary>示例空操作预处理程序</summary>

```rust
// nop-preprocessors.rs

{{#include ../../../examples/nop-preprocessor.rs}}
```
</details>

## 实现预处理程序的提示

通过将 `mdbook-preprocessor` 作为库引入，预处理程序可以访问现有的处理书籍的基础设施。

例如，自定义预处理程序可以使用 [`parse_input()`] 函数来反序列化写入 `stdin` 的 JSON。然后可以通过 [`Book::for_each_mut()`] 就地修改 `Book` 的每个章节，并使用 `serde_json` crate 将其写入 `stdout`。

章节可以直接访问（递归遍历各个章节），也可以通过 `Book::for_each_mut()` 便捷方法访问。

`chapter.content` 只是一个恰好是 Markdown 的字符串。虽然完全可以使用正则表达式或手动查找和替换，但你可能更希望将输入处理成更适合计算机处理的形式。[`mdbook-markdown`] crate 公开了 mdBook 用于解析 Markdown 的 [`pulldown-cmark`][pc] crate。[`pulldown-cmark-to-cmark`][pctc] crate 可用于将事件转换回 Markdown 文本。

下面的代码块展示了如何从 Markdown 中移除所有强调标记，同时不会意外破坏文档。

```rust
{{#rustdoc_include ../../../examples/remove-emphasis/mdbook-remove-emphasis/src/main.rs:remove_emphasis}}
```

如需了解更多细节，请查看[完整示例源码][emphasis-example]。

## 使用其他语言实现预处理程序

由于 mdBook 利用 stdin 和 stdout 与预处理程序通信，因此使用 Rust 以外的语言实现预处理程序也很简单。
下面的代码展示了如何用 Python 实现一个简单的预处理程序，它会修改第一章的内容。
下面的示例遵循上文所示的配置，其中 `preprocessor.foo.command` 实际指向一个 Python 脚本。

```python
import json
import sys


if __name__ == '__main__':
    if len(sys.argv) > 1: # we check if we received any argument
        if sys.argv[1] == "supports": 
            # then we are good to return an exit status code of 0, since the other argument will just be the renderer's name
            sys.exit(0)

    # load both the context and the book representations from stdin
    context, book = json.load(sys.stdin)
    # and now, we can just modify the content of the first chapter
    book['items'][0]['Chapter']['content'] = '# Hello'
    # we are done with the book's modification, we can just print it to stdout, 
    print(json.dumps(book))
```

## 日志记录

你可以像[日志预处理程序示例]所示的那样，将预处理程序输出接入 MDBook 的日志记录器：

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
[一个空操作预处理程序示例]: https://github.com/rust-lang/mdBook/blob/main/examples/nop-preprocessor.rs
[`parse_input()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/fn.parse_input.html
[`Book::for_each_mut()`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html#method.for_each_mut
[`PreprocessorContext`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/struct.PreprocessorContext.html
[`Book`]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html
[`mdbook-markdown`]: https://docs.rs/mdbook-markdown/latest/mdbook_markdown/
[日志预处理程序示例]: https://github.com/rust-lang/mdBook/tree/main/examples/log-preprocessor/
