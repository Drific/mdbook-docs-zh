# mdBook-specific features

## Hiding code lines

mdBook 中有一个功能，可以让你通过在代码行前添加特定前缀来隐藏代码行。

对于 Rust 语言，你可以使用 `# ` (`#` 后跟一个空格) 来隐藏行 [就像你使用 Rustdoc 那样][隐藏 rustdoc]。  
这个前缀可以通过 `##` 进行转义，以防止一行应该以字面字符串 `# ` 开头时被隐藏（如需更多细节，请参见 [Rustdoc 的文档][隐藏 rustdoc]）。

[隐藏 rustdoc]: https://doc.rust-lang.org/stable/rustdoc/write-documentation/documentation-tests.html#hiding-portions-of-the-example

```bash
# fn main() {
    let x = 5;
    let y = 6;

println!("{}", x + y);
# }
```

Will render as

```rust
# fn main() {
    let x = 5;
    let y = 6;
```

println!("{}", x + y);
# }
```

当您轻触或将鼠标悬停在代码块上时，会出现一个眼睛图标（<i class="fa fa-eye"></i>），用于切换隐藏行的显示与隐藏。

默认情况下，这仅对带有`rust`注释的代码示例有效。
不过，您可以通过在`book.toml`中添加新的行隐藏前缀来为其他语言定义自定义前缀：/no_think

```toml
[output.html.code.hidelines]
python = "~"
```

前缀将隐藏所有以给定前缀开头的行。使用上面显示的 python 前缀，这：/no_think

```bash
~hidden()
nothidden():
~    hidden()
    ~hidden()
    nothidden()
```

will render as

```python
~hidden()
nothidden():
~    hidden()
    ~hidden()
    nothidden()
```

这种行为可以通过使用不同的前缀在本地进行覆盖。这与上面的效果相同：/no_think

~~~markdown
```python,hidelines=!!!
!!!hidden()
nothidden():
!!!    hidden()
    !!!hidden()
    nothidden()
```
~~~

## Rust playground

Rust语言的代码块会自动获得一个播放按钮(<i class="fas fa-play"></i>)，该按钮会执行代码并在代码块下方显示输出结果。
这是通过将代码发送到[Rust Playground]来实现的。

```rust
println!("Hello, World!");
```

如果不存在 `main` 函数，那么代码将自动被封装在其中一个里面。

如果你想禁用代码块的播放按钮，可以在代码块中包含 `noplayground` 选项，如下所示：

~~~markdown
```rust,noplayground
let mut name = String::new();
std::io::stdin().read_line(&mut name).expect("failed to read line");
println!("Hello {}!", name);
```
~~~

或者，如果你想在你的书中禁用所有代码块的播放按钮，可以像这样将配置写入 `book.toml`。

```toml
[output.html.playground]
runnable = false
```

## Rust code block attributes

Rust代码块中可以包含额外的属性，这些属性以逗号、空格或制表符分隔，位于语言标识符之后。例如：

~~~markdown
```rust,ignore
# This example won't be tested.
panic!("oops!");
```
~~~

这些在使用 [mdbook test] 测试 Rust 示例时尤为重要。
它们使用与 [rustdoc 属性] 相同的属性，还有一些附加项：

* `editable` --- 启用 [编辑器]。
* `noplayground` --- 移除播放按钮，但仍会进行测试。
* `mdbook-runnable` --- 强制显示播放按钮。
  这是为了与 `ignore` 属性结合使用，用于那些不应被测试，但希望允许读者运行的示例。
* `ignore` --- 不进行测试，也不显示播放按钮，但仍以 Rust 语法高亮显示。
* `should_panic` --- 执行时应引发 panic。
* `no_run` --- 测试时会编译代码，但不会运行。
  同时也不会显示播放按钮。
* `compile_fail` --- 代码应无法编译。
* `edition2015`, `edition2018`, `edition2021`, `edition2024` --- 强制使用特定的 Rust 版本。
  参见 [rust.edition] 以全局设置此选项。

[mdbook test]: ../cli/test.md
[rustdoc 属性]: https://doc.rust-lang.org/rustdoc/documentation-tests.html#attributes
[编辑器]: theme/editor.md
[rust.edition]: configuration/general.md#rust-options

## Including files

使用以下语法，您可以将文件包含到您的书本中：

```hbs
\{{#include file.rs}}
```

文件路径必须相对于当前源文件。

如果文件名包含空格，请将路径用双引号括起来：

```hbs
\{{#include "file with spaces.rs"}}
```

范围和锚点语法在闭合引号之后的工作方式也相同：

```hbs
\{{#include "file with spaces.rs":2:10}}
\{{#include "file with spaces.rs":my_anchor}}
```

在引号内只有 `\"` 和 `\\` 被视为转义序列；其他反斜杠则作为字面路径字符保留（对于 Windows 风格的路径很有用）。未闭合的引号会导致错误。引号路径也适用于 `rustdoc_include`。

mdBook 会将包含的文件解释为 Markdown。由于 include 命令通常用于插入代码片段和示例，因此您经常会使用 ```` ``` ```` 包裹该命令以显示文件内容而不进行解释。

````hbs
```
\{{#include file.rs}}
```
````

## 包含文件的一部分
通常你只需要文件中的特定部分，例如示例中的相关行。我们支持四种不同的部分包含模式：

```hbs
\{{#include file.rs:2}}
\{{#include file.rs::10}}
\{{#include file.rs:2:}}
\{{#include file.rs:2:10}}
```

第一个命令仅包含文件 `file.rs` 的第二行。第二个命令包含所有直到第10行的内容，即第11行到最后的行被排除。第三个命令包含从第2行开始的所有行，即第一行被排除。最后一个命令包含 excerpt `file.rs` 的第2行到第10行的内容。

为了避免在修改包含的文件时破坏您的书，您也可以使用锚点来包含特定部分，而不是使用行号。  
锚点是一对匹配的行。开始锚点的行必须匹配正则表达式 `ANCHOR:\s*[\w_-]+`，同样，结束锚点的行也必须匹配正则表达式 `ANCHOR_END:\s*[\w_-]+`。这允许您将锚点放在任何类型的注释行中。

考虑包含以下文件：
```rs
/* ANCHOR: all */

// ANCHOR: component
struct Paddle {
    hello: f32,
}
// ANCHOR_END: component

////////// ANCHOR: system
impl System for MySystem { ... }
////////// ANCHOR_END: system

/* ANCHOR_END: all */
```

然后在书中，你只需要做的是：
````hbs
Here is a component:
```rust,no_run,noplayground
\{{#include file.rs:component}}
```

Here is a system:
```rust,no_run,noplayground
\{{#include file.rs:system}}
```

This is the full file.
```rust,no_run,noplayground
\{{#include file.rs:all}}
```
````

包含锚点模式的行在包含的锚点中会被忽略。

## 包含一个文件但最初隐藏所有内容，仅显示指定行

`rustdoc_include`助手用于包含来自外部Rust文件的代码，这些文件包含完整的示例，但只最初显示通过行号或锚点指定的特定行，方式与`include`相同。

不在行号范围或锚点之间的行仍将被包含，但它们将被 `#` 开头。这样，读者可以展开代码片段以查看完整示例，而且在运行 `mdbook test` 时，Rustdoc 将使用完整示例。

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

我们可以使用以下语法来包含一个仅初始显示第2行的代码片段：

要调用 `add_one` 函数，我们传入一个 `i32`，并将返回值绑定到 `x`：

```rust
\{{#rustdoc_include file.rs:2}}
```
````

这将与我们手动插入代码并隐藏除第2行以外的所有内容的效果相同，使用 `#`

要调用 `add_one` 函数，我们需要传入一个 `i32`，并将返回值绑定到 `x`：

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
````

也就是说，它看起来像这样（点击“展开”图标以查看文件的其余部分）：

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

使用以下语法，您可以将可运行的 Rust 文件插入到您的书本中：

```hbs
\{{#playground file.rs}}
```

Rust 文件的路径必须相对于当前源文件。

点击播放按钮后，代码片段将被发送到 [Rust Playground] 进行编译和运行。结果会返回并在代码下方直接显示。

以下是一个渲染后的代码片段示例：

{{#playground example.rs}}

在文件名之后传递的任何额外值将作为代码块的属性包含进去。
例如 `\{{#playground example.rs editable}}` 会创建如下所示的代码块：

~~~markdown
```rust,editable
# Contents of example.rs here.
```
~~~

并且 `editable` 属性将启用 [编辑器]，如[Rust 代码块属性](#rust-code-block-attributes)中所述。

[Rust Playground]: https://play.rust-lang.org/

## Controlling page \<title\>

一个章节可以通过在页面顶部附近包含一个 `\{{#title ...}}`，来设置一个与目录（侧边栏）中条目不同的 \<title\>。

```hbs
\{{#title My Title}}
```

## mdBook 提供的 HTML 类

<img class="right" src="images/rust-logo-blk.svg" alt="The Rust logo">

### `class="left"` and `"right"`

这些类默认提供，用于内联 HTML 浮动图片。

```html
<img class="right" src="images/rust-logo-blk.svg" alt="The Rust logo">
```

### `class="hidden"`

HTML标签带有类`hidden`将不会被显示。

```html
<div class="hidden">This will not be seen.</div>
```

<div class="hidden">This will not be seen.</div>

## Font-Awesome icons

mdBook 包含了 [Font Awesome Free](https://fontawesome.com) 版本 6 的 MIT 许可的 SVG 文件。它模拟了 `<i>` 语法，但将结果转换为内联 SVG。仅包含常规、实心和品牌图标；付费功能如浅色图标则不包含。

例如，给定以下 HTML 语法：

```hbs
The result looks like this: <i class="fa-solid fa-print"></i>
```

The result looks like this: <i class="fa-solid fa-print"></i>

查看可用的图标集合 [free icon set](https://fontawesome.com/v6/search)。