# 自定义字体

自 v0.5 版本以来，字体被视为静态资源并进行指纹处理。
[这带来了混淆](https://github.com/rust-lang/mdBook/issues/2958)，关于如何从 CSS 文件中引用它们。
这是一个示例，展示如何进行引用：

提醒一下，所有位于 `./theme/fonts/` 目录下的字体将被视为静态资源并进行指纹处理。
另外，根据 [主题文档](index.html#theme)，可以在 `./theme/fonts/fonts.css` 中声明额外的字体，该文件也视为静态资源。

这使我们能够利用 `/theme/fonts/fonts.css` 中的 [`resource` 辅助函数](index-hbs.html#resource)：

```css
@font-face {
    font-family: 'custom-font';
    src: url('{{ resource "fonts/Roboto.ttf" }}') format('truetype');
}
```

`{{ resource "fonts/Roboto.ttf" }}` 将被替换为文件的指纹名称，现在任何带有 `font-family: custom-font` 的 HTML 块都将使用 Roboto 字体。

在我的情况下：

```bash
$ ls book/fonts/
fonts-f9156add.css  Roboto-27bccdc7.ttf
```
