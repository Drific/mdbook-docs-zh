# mdBook 特定功能

## 隐藏代码行

mdBook 中有一个功能，可以让您通过在代码行前添加特定前缀来隐藏代码行。

对于 Rust 语言，可以在行前添加 `# `（`#` 后跟一个空格）来隐藏这些行 [就像在 Rustdoc 中一样][rustdoc-hide]。 使用 `##` 可以转义该前缀，防止以字符串 `# ` 开头的行被隐藏（详情参见 [Rustdoc 的文档][rustdoc-hide]）。

[rustdoc-hide]: https://doc.rust-lang.org/stable/rustdoc/write-documentation/documentation-tests.html#hiding-portions-of-the-example

```bash
# fn main() {
    let x = 5;
    let y = 6;

    println!("{}", x + y);
# }
```

这将会渲染成

```rust
# fn main() {
    let x = 5;
    let y = 6;

    println!("{}", x + y);
# }
```

当您点击或悬停在代码块上方时，会出现一个眼睛图标（<i class="fa fa-eye"></i>），可以切换隐藏行的可见性。

默认情况下，这仅适用于标记为 `rust` 的代码示例。不过，您可以通过在 `book.toml` 文件中定义新的行隐藏前缀来为其他语言定义自定义前缀：

```toml
[output.html.code.hidelines]
python = "~"
```

此前缀会隐藏所有以该前缀开始的行。 使用上述的 Python 前缀，如下代码：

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

此行为可以通过使用不同的前缀在本地进行覆盖。 这与上述效果相同：

~~~markdown
```python,hidelines=!!!
!!!hidden()
nothidden():
!!!    hidden()
    !!!hidden()
    nothidden()
```
~~~

## Rust 玩耍区

Rust 代码块会自动带有播放按钮（<i class="fas fa-play"></i>），点击后会执行代码并在代码块下方显示输出结果。
这通过将代码发送到 [Rust 玩耍区] 来实现。

```rust
println!("Hello, World!");
```

如果没有 `main` 函数，代码会自动包裹在一个 `main` 函数中。

如果您希望禁用某个代码块的播放按钮，可以在代码块中包含 `noplayground` 选项，如下所示：

~~~markdown
```rust,noplayground
let mut name = String::new();
std::io::stdin().read_line(&mut name).expect("failed to read line");
println!("Hello {}!", name);
```
~~~

或者，如果您希望在整个书中禁用所有代码块的播放按钮，可以在 `book.toml` 中进行如下配置：

```toml
[output.html.playground]
runnable = false
```

## Rust 代码块属性

可以在 Rust 代码块中通过逗号、空格或制表符分隔的项在语言名称后附加额外的属性。例如：

~~~markdown
```rust,ignore
# 此示例不会被测试。
panic!("oops!");
```
~~~

这些属性在使用 [`mdbook test`] 测试 Rust 代码块时特别有用。有关更多详情，请参阅 [Rust 代码块属性](#rust-code-block-attributes)。

[Rust 玩耍区]: https://play.rust-lang.org/

## 控制页面标题

章节可以通过在页面顶部包含一个 `\{{#title ...}}` 来设置与目录条目不同的页面标题。

```hbs
\{{#title My Title}}
```

## mdBook 提供的 HTML 类

<img class="right" src="images/rust-logo-blk.svg" alt="The Rust logo">

### `class="left"` 和 `"right"`

这些类默认提供，用于内联 HTML 来浮动图像。

```html
<img class="right" src="images/rust-logo-blk.svg" alt="The Rust logo">
```

### `class="hidden"`

具有 `hidden` 类的 HTML 标签不会显示。

```html
<div class="hidden">这将不会被看到。</div>
```

<div class="hidden">这将不会被看到。</div>

## Font-Awesome 图标

mdBook 包含了 Font Awesome Free 的 MIT 许可的 SVG 文件版本。 它模仿了 `<i>` 语法，但将其结果转换为内联 SVG。只包括了常规、实心和品牌图标；未包括付费的轻量级图标。

例如，给定以下 HTML 语法：

```hbs
结果看起来像这样: <i class="fa-solid fa-print"></i>
```

结果看起来像这样: <i class="fa-solid fa-print"></i>

更多可用图标可以在 [免费图标集](https://fontawesome.com/v6/search) 中查看。
