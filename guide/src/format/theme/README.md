# 主题

默认渲染器使用 [handlebars](https://handlebarsjs.com) 模板来
渲染你的 Markdown 文件，并且包含在 mdBook 二进制文件中的默认主题。

主题是完全可定制的，你可以通过在项目根目录的 `src` 文件夹旁边添加一个 `theme` 目录来选择性地替换每一个文件。创建一个你想要覆盖的文件名的新文件，那么该文件就会替代默认文件。

你可以覆盖的文件包括：

- **_index.hbs_** 是 handlebars 模板。
- **_head.hbs_** 会追加到 HTML `<head>` 部分。
- **_header.hbs_** 内容会追加到每本书的页面顶部。
- **_css/_** 包含用于书籍样式的 CSS 文件。
    - **_css/chrome.css_** 用于 UI 元素。
    - **_css/general.css_** 是基础样式。
    - **_css/print.css_** 是用于打印机输出的样式。
    - **_css/variables.css_** 包含其他 CSS 文件中使用的变量。
- **_book.js_** 主要用于添加客户端功能，比如隐藏 / 显示侧边栏，更改主题等。
- **_highlight.js_** 是用于高亮代码片段的 JavaScript，通常不需要修改。
- **_highlight.css_** 是代码高亮的主题。
- **_favicon.svg_** 和 **_favicon.png_** 是将使用的网站图标。SVG 版本被 [新浏览器] 使用。
- **fonts/fonts.css** 包含要加载的字体定义。自定义字体可以包含在 `fonts` 目录中。

通常，当你想要调整主题时，你不需要覆盖所有文件。如果你只需要在样式表中进行修改，没有必要覆盖其他所有文件。因为自定义文件优先于内置文件，因此它们不会随着新的修复 / 功能更新。

**注意：** 当你覆盖一个文件时，可能会破坏一些功能。因此我建议使用默认主题中的文件作为模板，并且只添加 / 修改你需要的部分。你可以使用 `mdbook init --theme` 自动将默认主题复制到你的源目录中，然后移除你不想要覆盖的文件。

`mdbook init --theme` 不会创建上述列出的所有文件。
例如，像 `head.hbs` 这样的文件没有内置的等效文件。
只需要创建你需要的文件即可。

如果你完全替换了所有内置主题，请确保也设置[`output.html.preferred-dark-theme`] 配置项，默认为内置的 `navy` 主题。

[`output.html.preferred-dark-theme`]: ../configuration/renderers.md#html-renderer-options
[newer browsers]: https://caniuse.com/#feat=link-icon-svg
