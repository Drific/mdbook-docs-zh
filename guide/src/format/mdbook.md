# mdBook特定功能

## 隐藏代码行

mdBook 中有一个功能，可以让你通过在代码行前添加特定前缀来隐藏这些代码行。

对于 Rust 语言，你可以用 `# ` （`#` 后跟一个空格）前缀来隐藏这些行 [就像你会在 Rustdoc 中做的那样][rustdoc-hide]。
可以通过 `##` 来转义以防止那些应该以字面字符串 `# ` 开始的行被隐藏（详情请参阅 [Rustdoc 的文档][rustdoc-hide]）。

[rustdoc-hide]: https://doc.rust-lang.org/stable/rustdoc/write-documentation/documentation-tests.html#隐藏示例的某些部分

```bash
# fn main() {
    let x = 5;
    let y = 6;
```

```println!("{}", x + y);
# }
```

将渲染为

```rust
# fn main() {
    let x = 5;
    let y = 6;
```

println!("{}", x + y);
# }

当您点击或鼠标悬停在代码块上时，会显示一个眼睛图标（<i class="fa fa-eye"></i>），该图标将切换隐藏行的可见性。

默认情况下，这仅适用于用 `rust` 注释的代码示例。
但是，你可以通过在 `book.toml` 中添加带有语言名称和前缀字符的新行隐藏前缀来自定义其他语言的前缀：

```toml
[output.html.code.hidelines]
python = "~"
```

前缀将隐藏任何以该前缀开头的行。使用上述的 python 前缀，这将隐藏：

```bash
~隐藏()
不隐藏():
~    隐藏()
    ~隐藏()
    不隐藏()
```

将渲染为

```python
~隐藏()
不隐藏():
~    隐藏()
    ~隐藏()
    不隐藏()
```

此行为可以通过使用不同的前缀在当地进行覆盖。这与上述效果相同：

~~~markdown
```python,hidelines=!!!
!!!隐藏()
nothidden():
!!!    隐藏()
    !!!隐藏()
    nothidden()
```
~~~

## Rust游乐场

Rust语言代码块会自动获得一个播放按钮（<i class="fas fa-play"></i>），点击该按钮可以执行代码并在代码块下方显示输出。
这是通过将代码发送到[Rust Playground]来实现的。

```rust
println!("你好，世界！");
```

如果没有 `main` 函数，则代码会自动包裹在一个 `main` 函数中。

如果您希望禁用代码块的播放按钮，可以在代码块中包含 `noplayground` 选项，如下所示：

~~~markdown
```rust,noplayground
let mut name = String::new();
std::io::stdin().read_line(&mut name).expect("failed to read line");
println!("你好 {}!", name);
```
~~~

或者，如果您希望禁用书中的所有代码块的播放按钮，可以在 `book.toml` 中像这样写配置。

```toml
[output.html.playground]
runnable = false
```

## Rust代码块属性

附加属性可以包含在 Rust 代码块中，只需在语言术语之后用逗号、空格或制表符分隔的术语来添加。例如：

~~~markdown
```rust,ignore
# 此示例不会被测试。
panic!("oops!");
```
~~~

这些在使用[`mdbook test`]测试Rust示例时尤为重要。
这些使用与[rustdoc attributes]相同的属性，但有一些额外的添加：

* `editable` --- 启用 [编辑器]。
* `noplayground` --- 移除播放按钮，但仍然会进行测试。
* `mdbook-runnable` --- 强制显示播放按钮。
  这通常与 `ignore` 属性结合使用，用于不应测试但读者可以运行的示例。
* `ignore` --- 不会进行测试且不显示播放按钮，但仍然会以 Rust 语法高亮显示。
* `should_panic` --- 执行时应引发 panic。
* `no_run` --- 代码在测试时会被编译，但不会运行。
  同时也不显示播放按钮。
* `compile_fail` --- 代码应无法编译。
* `edition2015`, `edition2018`, `edition2021`, `edition2024` --- 强制使用特定的 Rust 版本。
  参见 [`rust.edition`] 以全局设置此选项。

[`mdbook test`]: ../cli/test.md
[rustdoc attributes]: https://doc.rust-lang.org/rustdoc/documentation-tests.html#attributes
[编辑器]: theme/editor.md
[`rust.edition`]: configuration/general.md#rust-options

## 包含文件

使用以下语法，您可以将文件包含到您的书中：

```hbs
\{{#include file.rs}}
```

文件路径必须相对于当前源文件来确定。

如果文件名包含空格，请将路径用双引号括起来：

```hbs
\{{#include "文件_with_空格.rs"}}
```

范围和锚点语法在闭合引号之后也一样工作：

```hbs
\{{#include "file with spaces.rs":2:10}}
\{{#include "file with spaces.rs":my_anchor}}
```

在引号中只有 `\"` 和 `\\` 被视为转义序列；其他反斜杠将保留为字面路径字符（适用于 Windows 风格的路径）。未闭合的引号是错误。带引号的路径对 `rustdoc_include` 也有效。

mdBook 会将包含的文件解释为 Markdown。由于 include 命令通常用于插入代码片段和示例，你通常会用 ```` ``` ```` 包裹命令，以显示文件内容而不进行解释。

````hbs
```
\{{#include file.rs}}
```
````

## 包含文件的部分内容
通常你只需要文件中的特定部分，例如示例的相关行。我们支持四种不同的部分包含模式：

```hbs
\{{#include file.rs:2}}
\{{#include file.rs::10}}
\{{#include file.rs:2:}}
\{{#include file.rs:2:10}}
```

第一个命令只包含文件 `file.rs` 的第二行。第二个命令包含从第一行到第十行的所有行，即省略了从第十一行到文件末尾的所有行。第三个命令包含从第二行开始的所有行，即省略了第一行。最后一个命令包含了 `file.rs` 中从第二行到第十行的片段。

为了在修改包含文件时避免破坏你的书籍，你还可以使用书签而不是行号来包含特定的部分。
书签是一对匹配的行。开始书签的行必须匹配正则表达式 `ANCHOR:\s*[\w_-]+`，同样，结束书签的行必须匹配正则表达式 `ANCHOR_END:\s*[\w_-]+`。这允许你在任何类型的注释行中放置书签。

考虑包含以下文件：
```rs
/* ANCHOR: all */
```

// ANCHOR: 组件
struct Paddle {
    hello: f32,
}
// ANCHOR_END: 组件

////////// ANCHOR: 系统
impl System for MySystem { ... }
////////// ANCHOR_END: 系统

/* ANCHOR_END: all */
```

然后在书中，你只需要这样做：
````hbs
这里是一个组件：
```rust,no_run,noplayground
\{{#include file.rs:组件}}
```

```rust,no_run,noplayground
\{{#include file.rs:系统}}
```

这是完整的文件。
```rust,no_run,noplayground
\{{#include file.rs:all}}
````
````

包含锚点模式的行将被忽略。

## 包含一个文件但初始状态下只显示指定的行隐藏其余行

`rustdoc_include` 辅助函数用于包含外部 Rust 文件中的代码，这些文件包含完整示例，但初始只显示用行号或锚点指定的特定行，与 `include` 的用法相同。

不在行号范围内的行或在锚点之间的行仍将被包含，但它们会被
用 `#` 作为前缀。这样，读者可以展开代码段以查看完整示例，并且
当您运行 `mdbook test` 时，Rustdoc 会使用完整示例。

例如，考虑一个名为 `file.rs` 的文件，其中包含以下 Rust 程序：

```rust
fn main() {
    let x = add_one(2);
    assert_eq!(x, 3);
}
```

fn add_one(num: i32) -> i32 {
    num + 1
}
```

我们可以使用以下语法包括一个初始只显示第2行的代码片段：

````hbs
调用 `add_one` 函数时，我们传递一个 `i32` 类型的参数，并将返回值绑定到 `x`：

```rust
\{{#rustdoc_include 文件.rs:2}}
```
````

这将与我们手动插入代码并使用 `#` 隐藏除第 2 行以外的所有内容的效果相同：

````hbs
调用 `add_one` 函数时，我们传递一个 `i32` 类型的参数，并将返回值绑定到 `x`：

```rust
# fn main() {
    let x = add_one(2);
#     assert_eq!(x, 3);
# }
#
# fn add_one(num: i32) -> i32 {
#     num + 1
# }
```

也就是说，它看起来像这样（点击“展开”图标查看文件的其余部分）：

```rust
# fn main() {
    let x = add_one(2);
#     assert_eq!(x, 3);
# }
#
# fn add_one(num: i32) -> i32 {
#     num + 1
# }
```

## 插入可运行的 Rust 文件

使用以下语法，您可以将可运行的 Rust 文件插入到您的书中：

```hbs
\{{#playground file.rs}}
```

Rust 文件的路径必须相对于当前源文件。

当点击“播放”时，代码片段将被发送到[Rust Playground]进行编译和运行。结果将被发送回来并在代码下方直接显示。

以下是一个渲染后的代码片段的样子：

{{#playground example.rs}}

任何附加在文件名后的值将被包含为代码块的属性。
例如 `\{{#playground example.rs editable}}` 将创建如下代码块：

~~~markdown
```rust,editable
# example.rs 的内容在这里。
```
~~~

并且 `editable` 属性将启用 [编辑器]，如 [Rust 代码块属性](#rust-code-block-attributes) 中所述。

[Rust在线编译器]: https://play.rust-lang.org/

## 控制页面\<title\>

一个章节可以通过在页面顶部包含 `\{{#title ...}}` 来设置一个与目录（侧边栏）中条目不同的 \<title\>。

```hbs
\{{#title 我的标题}}
```

## mdBook提供的HTML类

<img class="right" src="images/rust-logo-blk.svg" alt="Rust 徽标">

### `class="left"` 和 `"right"`

这些类由默认提供，用于使内联HTML中的图片浮动。

```html
<img class="right" src="images/rust-logo-blk.svg" alt="Rust 徽标">
```

### `class="hidden"`

HTML标签带有类 `hidden` 的将不会显示。

```html
<div class="hidden">这将不会被看到。</div>
```

<div class="hidden">This will not be seen.</div>

## Font-Awesome 图标

mdBook 包含了 Font Awesome Free 版本 6 的 [MIT 许可证下的 SVG 文件](https://fontawesome.com) 的副本。它模拟了 `<i>` 语法，但将结果转换为内联 SVG。仅包含常规、实心和品牌图标；不包含付费功能如轻量图标。

例如，给定此HTML语法：

```hbs
结果如下所示：<i class="fa-solid fa-print"></i>
```

结果如下所示：<i class="fa-solid fa-print"></i>

查看[免费图标集](https://fontawesome.com/v6/search)以获取可用图标。