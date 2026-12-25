# 编辑器

除了提供可运行的代码 playground 之外，mdBook 还可选地允许它们被编辑。为了启用可编辑的代码块，需要在 ***book.toml*** 中添加以下内容：

```toml
[output.html.playground]
editable = true
```

启用可编辑代码块后，必须向代码块添加`editable`属性才能使其可编辑：

~~~markdown
```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```
~~~

上述将生成一个可编辑的练习场：

```rust,editable
fn main() {
    let number = 5;
    print!("{}", number);
}
```

注意可编辑代码框中的新 `撤销更改` 按钮。

## 自定义编辑器

默认使用的编辑器是[Ace](https://ace.c9.io/)编辑器，但如果有需要，可以通过提供不同的文件夹来覆盖其功能：

```toml
[output.html.playground]
editable = true
editor = "/path/to/editor"
```

请注意，为了使编辑器更改正确工作，需要覆盖 `theme` 文件夹内的 `book.js`，因为其中有一些与默认的 Ace 编辑器的耦合。