# 编辑器

除了提供可运行的代码沙盒外，mdBook 还可选地允许代码块进行编辑。为了启用可编辑代码块，需要在 ***book.toml*** 中添加以下内容：

```toml
[output.html.playground]
editable = true
```

启用可编辑代码块后，必须在代码块中添加 `editable` 属性使其可编辑：

~~~markdown
```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```
~~~

这将生成一个可编辑的沙盒：

```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```

请注意可编辑沙盒中的新 `撤销更改` 按钮。

## 自定义编辑器

默认情况下，编辑器是 [Ace](https://ace.c9.io/) 编辑器，但如需使用其他编辑器，可以通过提供不同的文件夹来覆盖默认编辑器：

```toml
[output.html.playground]
editable = true
editor = "/path/to/editor"
```

请注意，为了使编辑器更改正常工作，需要覆盖 `theme` 文件夹中的 `book.js` 文件，因为它与默认的 Ace 编辑器有耦合关系。
