# 编辑器

除了提供可运行的代码示例外，mdBook 还允许以可选的方式使其可编辑。若要启用可编辑代码块，需要在 ***book.toml*** 中添加以下内容：

```toml
[output.html.playground]
editable = true
```

启用可编辑代码块后，必须向代码块添加 `editable` 属性，才能使其可编辑：

~~~markdown
```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```
~~~

上述代码将生成如下可编辑的示例：

```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```

注意可编辑示例中新增的 `Undo Changes` 按钮。

## 自定义编辑器

默认情况下，编辑器为 [Ace](https://ace.c9.io/) 编辑器，但如果需要，可通过提供不同的文件夹来覆盖该功能：

```toml
[output.html.playground]
editable = true
editor = "/path/to/editor"
```

请注意，要使编辑器更改正常工作，需要覆盖 `theme` 文件夹中的 `book.js`，因为它与默认的 Ace 编辑器存在一些耦合。
