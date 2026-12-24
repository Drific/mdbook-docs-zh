# Custom fonts

自 v0.5 版本起，字体被视为静态资源，因此会被指纹化。
[这带来了关于如何从 CSS 文件中引用它们的混淆](https://github.com/rust-lang/mdBook/issues/2958)
以下是一个示例，展示如何进行操作：

请注意，所有位于 `./theme/fonts/` 下的字体将被视为静态字体，并会被指纹化。  
另外，根据 [主题文档](index.html#theme)，也可以在 `./theme/fonts/fonts.css` 中声明额外字体，这也被视为静态字体。

这使我们能够在 `/theme/fonts/fonts.css` 中使用 [`resource` helper](index-hbs.html#resource)：

```css
@font-face {
    font-family: 'custom-font';
    src: url('{{ resource "fonts/Roboto.ttf" }}') format('truetype');
}
```

`{{ resource "fonts/Roboto.ttf" }}`将会被替换为文件的指纹化名称，现在任何包含`font-family: custom-font`的HTML块都将使用Roboto字体。

In my case:

```bash
$ ls book/fonts/
fonts-f9156add.css  Roboto-27bccdc7.ttf
```
