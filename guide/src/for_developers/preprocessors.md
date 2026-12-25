# Preprocessors

一个*预处理器*只是在书籍加载后、渲染前立即运行的一段代码，允许你更新和修改书籍。可能的用例包括：

- 创建自定义助手，如 `\{{#include /path/to/file.md}}`
- 将 latex 风格的表达式 (`$$ \frac{1}{3} $$`) 替换为 mathjax 等效形式

参见 [配置预处理器](../format/configuration/preprocessors.md) 以获取有关使用预处理器的更多信息。

## Hooking into MDBook

MDBook 使用一个相对简单的机制来发现第三方插件。
在 `book.toml` 中添加一个新表（例如 `[preprocessor.foo]` 用于 `foo` 预处理器），然后 `mdbook` 会在构建过程中尝试调用 `mdbook-foo` 程序。

一旦预处理器被定义并且构建过程开始，mdBook 会执行 `preprocessor.foo.command` 键中定义的命令两次。  
第一次运行预处理器以确定它是否支持给定的渲染器。  
mdBook 会向进程传递两个参数：第一个参数是字符串 `supports`，第二个参数是渲染器名称。  
如果预处理器支持给定的渲染器，应以状态码 0 退出；如果不支持，则应返回非零的退出码。

如果预处理器支持渲染器，那么 mdbook 会再次运行它，并将 JSON 数据传递到标准输入中。
该 JSON 包含一个 `[context, book]` 数组，其中 `context` 是序列化后的对象 [PreprocessorContext]，而 `book` 是一个 [Book] 对象，包含书籍的内容。

预处理器应将它希望进行的任何修改后的[Book]对象的JSON格式输出到标准输出。

最简单的方法是通过创建你自己的`Preprocessor` trait实现（例如在`lib.rs`中），然后创建一个shell二进制文件，将输入转换为正确的`Preprocessor`方法。为了方便，`examples/`目录中有一个[一个示例无操作预处理器]，可以轻松地适应其他预处理器。

<details>
<summary>Example no-op preprocessor</summary>

```rust
// nop-preprocessors.rs /no_think

{{#include ../../../examples/nop-preprocessor.rs}}
```
</details>

## 实现预处理器的提示

通过将 `mdbook-preprocessor` 作为库引入，预处理器可以访问现有的用于处理书籍的基础设施。

例如，一个自定义预处理器可以使用 [parse_input()] 函数来反序列化写入 `stdin` 的 JSON。然后可以通过 [Book::for_each_mut()] 修改 `Book` 的每一章，再使用 `serde_json` crate 将其写入 `stdout`。

章节可以通过直接访问（通过递归遍历章节）或通过 `Book::for_each_mut()` 方便方法进行访问。

`chapter.content`只是一个字符串，恰好是markdown格式。虽然可以使用正则表达式或者手动查找替换，但你可能更希望将输入转换为更便于计算机处理的形式。[mdbook-markdown] crate暴露了[`pulldown-cmark`][pc] crate，该crate被mdBook用来解析Markdown。[`pulldown-cmark-to-cmark`][pctc] crate可以用来将事件转换回markdown文本。

以下代码块展示了如何从 markdown 中删除所有强调内容，而不会意外破坏文档。

```rust
{{#rustdoc_include ../../../examples/remove-emphasis/mdbook-remove-emphasis/src/main.rs:remove_emphasis}}
```

查看 [完整示例源码][强调示例] 以获取更多细节。

## 用另一种语言实现预处理器

mdBook 通过使用 stdin 和 stdout 与预处理器进行通信，使得用非 Rust 语言实现它们变得非常容易。
以下代码展示了如何在 Python 中实现一个简单的预处理器，它将修改第一章节的内容。
下面的例子遵循了上面所示的配置，其中 `preprocessor.foo.command` 实际上指向一个 Python 脚本。

```python
import json
import sys

if __name__ == '__main__':
    if len(sys.argv) > 1: # 我们检查是否接收到任何参数
        if sys.argv[1] == "supports": 
            # 然后我们可以返回一个退出状态码 0，因为其他参数只是渲染器的名称
            sys.exit(0)

# 从标准输入加载上下文和书籍表示
    context, book = json.load(sys.stdin)
    # 现在，我们可以直接修改第一章节的内容
    book['items'][0]['Chapter']['content'] = '# 你好'
    # 书籍修改完成，只需将其打印到标准输出
    print(json.dumps(book))

## Logging

您可以将预处理器的输出连接到 mdBook 的日志记录器，如 [日志预处理器示例] 所示：

```rust,ignore
fn run(&self, _ctx: &PreprocessorContext, book: Book) -> Result<Book> {
    init_logger();
    info!("It works");
    warn!("It works");
    Ok(book)
}
```

[强调示例]: https://github.com/rust-lang/mdBook/tree/main/examples/remove-emphasis/
[pc]: https://crates.io/crates/pulldown-cmark
[pctc]: https://crates.io/crates/pulldown-cmark-to-cmark
[一个示例无操作预处理器]: https://github.com/rust-lang/mdBook/blob/main/examples/nop-preprocessor.rs
[parse_input()]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/fn.parse_input.html
[Book::for_each_mut()]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html#method.for_each_mut
[PreprocessorContext]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/struct.PreprocessorContext.html
[Book]: https://docs.rs/mdbook-preprocessor/latest/mdbook_preprocessor/book/struct.Book.html
[mdbook-markdown]: https://docs.rs/mdbook-markdown/latest/mdbook_markdown/
[日志预处理器示例]: https://github.com/rust-lang/mdBook/tree/main/examples/log-preprocessor/
