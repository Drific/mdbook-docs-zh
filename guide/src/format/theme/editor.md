# 编辑器

除了提供可运行的代码沙盒之外，mdBook 还可选地允许编辑代码。为了启用可编辑代码块，需要在 ***book.toml*** 中添加以下配置：

```toml
[output.html.playground]
editable = true
```

启用可编辑代码块后，需要在代码块中添加 `editable` 属性以使其可编辑：

~~~markdown
```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```
~~~

这样将会在页面上生成一个可编辑的代码沙盒：

```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```

请注意可编辑代码沙盒中的新 `撤销更改` 按钮。

## 自定义编辑器

默认情况下，编辑器是 [Ace](https://ace.c9.io/) 编辑器，但可以提供不同的文件夹来覆盖默认编辑器：

```toml
[output.html.playground]
editable = true
editor = "/path/to/editor"
```

请注意，为了使编辑器更改正确生效，需要覆盖 `theme` 文件夹中的 `book.js`，因为该文件与默认的 Ace 编辑器有耦合关系。
