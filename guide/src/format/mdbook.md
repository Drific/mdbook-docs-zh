# mdBook 特定功能

## 代码行隐藏

mdBook 提供了一个特性，允许你在代码行前添加特定前缀来隐藏这些代码行。

对于 Rust 语言，你可以用 `# `（`#` 后跟一个空格）前缀来隐藏这些行 [如 Rustdoc 中所示][rustdoc-hide]。你可以使用 `##` 来转义这个前缀，以防止实际字符串 `# ` 被隐藏（详见 [Rustdoc 文档][rustdoc-hide]）。

[rustdoc-hide]: https://doc.rust-lang.org/stable/rustdoc/write-documentation/documentation-tests.html#hiding-portions-of-the-example

```bash
# fn main() {
    let x = 5;
    let y = 6;

    println!("{}", x + y);
# }
```

这将渲染为

```rust
# fn main() {
    let x = 5;
    let y = 6;

    println!("{}", x + y);
# }
```

当你点击或悬停在代码块上时，会有一个眼睛图标（<i class="fa fa-eye"></i>）用于切换隐藏行的显示。

默认情况下，这仅适用于注释为 `rust` 的代码示例。
不过，你可以通过在 `book.toml` 中添加新的行隐藏前缀来自定义其他语言的行为：

```toml
[output.html.code.hidelines]
python = "~"
```

这个前缀将隐藏以该前缀开始的所有行。使用上面的 python 前缀，这段代码：

```bash
~hidden()
nothidden():
~    hidden()
    ~hidden()
    nothidden()
```

将渲染为

```python
~hidden()
nothidden():
~    hidden()
    ~hidden()
    nothidden()
```

你也可以通过在代码块中定义不同的前缀来覆盖此默认行为。这与上述相同：

~~~markdown
```python,hidelines=!!!
!!!hidden()
nothidden():
!!!    hidden()
    !!!hidden()
    nothidden()
```
~~~

## Rust 代码块执行功能

Rust 语言代码块将自动带有执行按钮（<i class="fas fa-play"></i>），点击按钮后代码将被执行并显示在代码块下方。
该功能通过将代码发送到 [Rust Playground] 来实现。

```rust
println!("Hello, World!");
```

如果没有 `main` 函数，代码会自动包裹在 `main` 函数中。

如果你想禁用某个代码块的执行按钮，可以在代码块中包含 `noplayground` 选项，如下所示：

~~~markdown
```rust,noplayground
let mut name = String::new();
std::io::stdin().read_line(&mut name).expect("failed to read line");
println!("Hello {}!", name);
```
~~~

或者，如果你想禁用所有代码块的执行按钮，可以在 `book.toml` 中添加如下配置：

```toml
[output.html.playground]
runnable = false
```

## Rust 代码块属性

可以在 Rust 代码块中使用逗号、空格或制表符分隔的附加属性。例如：

~~~markdown
```rust,ignore
# 这个示例不会被测试。
panic!("oops!");
```
~~~

这些属性在使用 `mdbook test` 测试 Rust 示例时特别重要。
这些属性与 [rustdoc 属性] 使用相同的属性，但有一些新增：

* `editable` --- 启用 [编辑器]。
* `noplayground` --- 移除执行按钮，但仍然会被测试。
* `mdbook-runnable` --- 强制显示执行按钮。
  该属性通常与 `ignore` 属性结合使用，以允许读者运行未测试的示例。
* `ignore` --- 不会被测试且没有执行按钮，但仍然会以 Rust 语法高亮显示。
* `no_run` --- 不会被执行且没有执行按钮，但仍然会以 Rust 语法高亮显示。
* `no_main` --- 没有 `main` 函数的 Rust 代码块。

[Rust Playground]: https://play.rust-lang.org/

## 控制页面 `<title>`

章节可以通过在页面顶部包含 `\{{#title ...}}` 来设置与目录（侧边栏）不同的 `<title>`。

```hbs
\{{#title 我的标题}}
```

## mdBook 提供的 HTML 类

<img class="right" src="images/rust-logo-blk.svg" alt="Rust 标志">

### `class="left"` 和 `"right"`

这些类默认提供，用于使内联 HTML 图片浮动。

```html
<img class="right" src="images/rust-logo-blk.svg" alt="Rust 标志">
```

### `class="hidden"`

带有 `hidden` 类的 HTML 标签不会显示。

```html
<div class="hidden">这将不会被看到。</div>
```

<div class="hidden">这将不会被看到。</div>

## Font-Awesome 图标

mdBook 包含了 [Font Awesome Free](https://fontawesome.com) 版本 6 的 MIT 许可证 SVG 文件。它模仿了 `<i>` 语法，但将结果转换为内联 SVG。它仅包括普通、实心和品牌图标；付费功能如轻量级图标未被包括。

例如，给定如下 HTML 语法：

```hbs
结果如下所示：<i class="fa-solid fa-print"></i>
```

结果如下所示：<i class="fa-solid fa-print"></i>

有关可用的图标，请参阅 [免费图标集](https://fontawesome.com/v6/search)。
