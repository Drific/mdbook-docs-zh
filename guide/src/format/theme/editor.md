# Editor

除了提供可运行的代码游乐场外，mdBook 还可以选择性地允许它们可编辑。为了启用可编辑的代码块，需要将以下内容添加到 ***book.toml*** 中：

```toml
[output.html.playground]
editable = true
```

在启用可编辑代码块后，必须向代码块添加 `editable` 属性以使其可编辑：

~~~markdown
```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```
~~~

上面的内容将生成一个可编辑的 Playground：

```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```

注意可编辑的游乐场中新增的 `Undo Changes` 按钮。

## Customizing the editor

默认情况下，编辑器是[Ace](https://ace.c9.io/)编辑器，但如果需要，可以通过提供不同的文件夹来覆盖其功能：

```toml
[output.html.playground]
editable = true
editor = "/path/to/editor"
```

请注意，为了使编辑器的更改能够正常工作，`book.js` 需要在 `theme` 文件夹中被覆盖，因为它与默认的 Ace 编辑器存在一些耦合关系。