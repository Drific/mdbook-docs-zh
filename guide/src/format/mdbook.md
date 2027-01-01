# mdBook 特有功能

## 隐藏代码行

mdBook 有一个功能，可以通过在代码行前添加特定前缀来隐藏这些行。

对于 Rust 语言，你可以在行前添加 `# `（`#` 后跟一个空格）来隐藏它们，[如 Rustdoc 中那样][隐藏代码行]。
可以使用 `##` 对该前缀进行转义，以防止隐藏本应以字面字符串 `# ` 开头的行（更多细节请参见 [Rustdoc 文档][隐藏代码行]）。

[隐藏代码行]: https://doc.rust-lang.org/stable/rustdoc/write-documentation/documentation-tests.html#hiding-portions-of-the-example

```bash
# fn main() {
    let x = 5;
    let y = 6;

    println!("{}", x + y);
# }
```

将会渲染为

```rust
# fn main() {
    let x = 5;
    let y = 6;

    println!("{}", x + y);
# }
```

当你点按或将鼠标悬停在代码块上时，会出现一个眼睛图标 (<i class="fa fa-eye"></i>)，用于切换隐藏行的可见性。

默认情况下，此功能仅适用于带有 `rust` 标注的代码示例。
不过，你可以在 `book.toml` 中通过语言名称和前缀字符定义新的行隐藏前缀，为其他语言添加自定义前缀：

```toml
[output.html.code.hidelines]
python = "~"
```

该前缀将隐藏以给定前缀开头的所有行。以上显示了 python 前缀，下面这段内容：

```bash
~hidden()
nothidden():
~    hidden()
    ~hidden()
    nothidden()
```

将会渲染为

```python
~hidden()
nothidden():
~    hidden()
    ~hidden()
    nothidden()
```

可以使用不同的前缀在本地覆盖此行为。这与上面的效果相同：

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

Rust 语言代码块会自动获得一个播放按钮 (<i class="fas fa-play"></i>)，用于执行代码并在代码块正下方显示输出结果。
此功能通过将代码发送到 [Rust playground] 实现。

```rust
println!("Hello, World!");
```

如果没有 `main` 函数，代码会自动被包裹在 `main` 函数中。

如果你希望禁用某个代码块的播放按钮，可以在代码块中包含 `noplayground` 选项，如下所示：

~~~markdown
```rust,noplayground
let mut name = String::new();
std::io::stdin().read_line(&mut name).expect("failed to read line");
println!("Hello {}!", name);
```
~~~

或者，如果你希望禁用书中所有代码块的播放按钮，可以在 `book.toml` 中这样编写配置。

```toml
[output.html.playground]
runnable = false
```

## Rust 代码块属性

在 Rust 代码块中，可以在语言名称之后添加用逗号、空格或制表符分隔的额外属性。例如：

~~~markdown
```rust,ignore
# This example won't be tested.
panic!("oops!");
```
~~~

使用 [测试 `mdbook test`] 测试 Rust 示例时，这些属性尤为重要。
它们使用的属性与 [Rustdoc 属性] 相同，但有少量新增：

* `editable` —— 启用 [编辑器]。
* `noplayground` —— 移除播放按钮，但仍会测试。
* `mdbook-runnable` —— 强制显示播放按钮。
  此属性意在用于与 `ignore` 属性组合：对于不应测试但希望读者可以运行的示例。
* `ignore` —— 不会测试，也不显示播放按钮，但仍会按 Rust 语法高亮。
* `should_panic` —— 执行时应当产生 panic。
* `no_run` —— 测试时编译代码但不运行。
  也不显示播放按钮。
* `compile_fail` —— 代码应编译失败。
* `edition2015`、`edition2018`、`edition2021`、`edition2024` —— 强制使用特定 Rust 版本。
  参见 [全局 `rust.edition`] 以进行全局设置。

[测试 `mdbook test`]: ../cli/test.md
[Rustdoc 属性]: https://doc.rust-lang.org/rustdoc/documentation-tests.html#attributes
[编辑器]: theme/editor.md
[全局 `rust.edition`]: configuration/general.md#rust-options

## 包含文件

使用以下语法，你可以将文件包含到你的书中：

```hbs
\{{#include file.rs}}
```

文件路径必须相对于当前源文件。

如果文件名包含空格，请用双引号包裹路径：

```hbs
\{{#include "file with spaces.rs"}}
```

范围和锚点语法同样放在闭合引号之后：

```hbs
\{{#include "file with spaces.rs":2:10}}
\{{#include "file with spaces.rs":my_anchor}}
```

引号内仅将 `\"` 和 `\\` 视为转义序列；任何其他反斜杠都会作为字面路径字符保留（这对 Windows 风格路径很有用）。未闭合的引号会导致错误。带引号的路径也适用于 `rustdoc_include`。

mdBook 会将包含的文件解释为 Markdown。由于 include 命令通常用于插入代码片段和示例，你通常会用 ```` ``` ```` 包裹该命令，以便在不解释内容的情况下显示文件内容。

````hbs
```
\{{#include file.rs}}
```
````

## 包含文件的一部分
通常你只需要文件的特定部分，例如与示例相关的行。我们支持四种不同的部分包含模式：

```hbs
\{{#include file.rs:2}}
\{{#include file.rs::10}}
\{{#include file.rs:2:}}
\{{#include file.rs:2:10}}
```

第一个命令只包含 `file.rs` 文件中的第二行。第二个命令包含第 10 行之前的所有行，也就是说从第 11 行直到文件末尾的行会被省略。第三个命令包含从第 2 行开始的所有行，也就是说第一行会被省略。最后一个命令包含由第 2 行到第 10 行组成的 `file.rs` 摘录。

为避免在修改包含的文件时破坏你的书，你还可以使用锚点而不是行号来包含特定部分。锚点是成对的匹配行。开始锚点的行必须匹配正则表达式 `ANCHOR:\s*[\w_-]+`，同样结束行必须匹配正则表达式 `ANCHOR_END:\s*[\w_-]+`。这允许你在任何类型的注释行中放置锚点。

考虑要包含的以下文件：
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

在书中，你只需要：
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

包含在锚点内的行中若包含锚点模式，则这些行会被忽略。

## 包含文件但最初隐藏除指定行以外的所有内容

`rustdoc_include` 辅助命令用于包含来自外部 Rust 文件的代码，这些文件包含完整示例，但最初只显示用行号或锚点指定的特定行，方式与 `include` 相同。

不在行号范围内或不在锚点之间的行仍会被包含，但它们前面会加上 `#`。这样，读者可以展开片段以查看完整示例，而当你运行 `mdbook test` 时，Rustdoc 会使用完整示例。

例如，考虑一个名为 `file.rs` 的文件，其中包含此 Rust 程序：

```rust
fn main() {
    let x = add_one(2);
    assert_eq!(x, 3);
}

fn add_one(num: i32) -> i32 {
    num + 1
}
```

你可以使用以下语法包含一个最初只显示第 2 行的片段：

````hbs
To call the `add_one` function, we pass it an `i32` and bind the returned value to `x`:

```rust
\{{#rustdoc_include file.rs:2}}
```
````

这与我们手动插入代码并使用 `#` 隐藏除第 2 行以外所有内容的效果相同：

````hbs
To call the `add_one` function, we pass it an `i32` and bind the returned value to `x`:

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

也就是说，它看起来如下（点击“展开”图标即可查看文件其余部分）：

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

使用以下语法，你可以将可运行的 Rust 文件插入书中：

```hbs
\{{#playground file.rs}}
```

Rust 文件路径必须相对于当前源文件。

当点击播放时，代码片段会被发送到 [Rust playground] 进行编译和运行。结果会被返回并直接显示在代码下方。

渲染后的代码片段如下所示：

{{#playground example.rs}}

在文件名后传递的任何额外值都会作为代码块属性包含在内。
例如，`\{{#playground example.rs editable}}` 会创建如下代码块：

~~~markdown
```rust,editable
# Contents of example.rs here.
```
~~~

而 `editable` 属性会启用 [编辑器]，如 [Rust 代码块属性](#rust-code-block-attributes) 中所述。

[Rust playground]: https://play.rust-lang.org/

## 控制页面 \<title\>

一个章节可以通过在页面顶部附近包含 `\{{#title ...}}` 来设置不同于其在目录（侧边栏）中条目的 \<title\>。

```hbs
\{{#title My Title}}
```

## mdBook 提供的 HTML 类

<img class="right" src="images/rust-logo-blk.svg" alt="Rust 标志">

### `class="left"` 和 `"right"`

这些类默认提供，用于通过内联 HTML 使图片浮动。

```html
<img class="right" src="images/rust-logo-blk.svg" alt="The Rust logo">
```

### `class="hidden"`

带有 `hidden` 类的 HTML 标签不会显示。

```html
<div class="hidden">This will not be seen.</div>
```

<div class="hidden">这不会被看到。</div>

## Font Awesome 图标

mdBook 包含 [Font Awesome 免费版](https://fontawesome.com) 第 6 版 MIT 许可证的 SVG 文件副本。它模拟 `<i>` 语法，但将结果转换为内联 SVG。仅包含常规、实体和品牌图标；浅色图标等付费功能未包含。

例如，给定以下 HTML 语法：

```hbs
The result looks like this: <i class="fa-solid fa-print"></i>
```

结果如下所示：<i class="fa-solid fa-print"></i>

可在[免费图标集](https://fontawesome.com/v6/search)中查看可用图标。
