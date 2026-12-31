# 自定义字体

自 v0.5 起，字体被视为静态资源，因此会进行指纹处理。
[这带来了一些困惑](https://github.com/rust-lang/mdBook/issues/2958)，主要在于如何从 CSS 文件中引用这些字体。
下面是一个示例，展示如何实现：

提醒一下，所有位于 `./theme/fonts/` 下的字体都会被视为静态资源，并会进行指纹处理。  
此外，根据[主题文档](index.html#theme)，也可以在 `./theme/fonts/fonts.css` 中声明额外的字体，该文件同样被视为静态资源。

这使我们能够在 `/theme/fonts/fonts.css` 中使用 [`resource` 辅助函数](index-hbs.html#resource)：

```css
@font-face {
    font-family: 'custom-font';
    src: url('{{ resource "fonts/Roboto.ttf" }}') format('truetype');
}
```

`{{ resource "fonts/Roboto.ttf" }}` 会被替换为该文件的指纹名称，此后任何带有 `font-family: custom-font` 的 HTML 块都会使用 Roboto 字体。

在我的示例中：

```bash
$ ls book/fonts/
fonts-f9156add.css  Roboto-27bccdc7.ttf
```
