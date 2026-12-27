# 主题

默认渲染器使用 [handlebars](https://handlebarsjs.com) 模板来
渲染您的 Markdown 文件，并包含在 mdBook 二进制文件中的默认主题。

主题是完全可定制的，您可以通过在项目根目录中 `src` 文件夹旁边添加一个 `theme` 目录来选择性地替换主题中的每个文件。创建一个与您要覆盖的文件同名的新文件，现在该文件将取代默认文件。

您可以覆盖以下文件：

- **_index.hbs_** 是 handlebars 模板。
- **_head.hbs_** 附加到 HTML `<head>` 部分。
- **_header.hbs_** 内容附加到每本书的每一页顶部。
- **_css/_** 包含用于样式化书籍的 CSS 文件。
    - **_css/chrome.css_** 用于 UI 元素。
    - **_css/general.css_** 是基础样式。
    - **_css/print.css_** 是打印机输出的样式。
    - **_css/variables.css_** 包含其他 CSS 文件中使用的变量。
- **_book.js_** 主要用于添加客户端功能，例如隐藏 / 显示侧边栏，更改主题，...
- **_highlight.js_** 用于高亮代码片段的 JavaScript，通常不需要修改。
- **_highlight.css_** 是代码高亮的主题。
- **_favicon.svg_** 和 **_favicon.png_** 是用于显示的 favicon 图标。SVG 版本被 [较新的浏览器] 使用。
- **fonts/fonts.css** 包含要加载的字体定义。
  自定义字体可以包含在 `fonts` 目录中。

通常，当您想要调整主题时，不需要覆盖所有文件。如果您只需要更改样式表，就没有必要覆盖所有其他文件。因为自定义文件优先于内置文件，它们不会随着新修复 / 功能的更新而更新。

**注意：** 当您覆盖一个文件时，可能会破坏一些功能。因此，我建议使用默认主题中的文件作为模板，并仅添加 / 修改您需要的内容。您可以使用 `mdbook init --theme` 自动将默认主题复制到您的源目录中，只需删除您不想覆盖的文件。

`mdbook init --theme` 不会创建上面列出的所有文件。
有些文件，例如 `head.hbs`，没有内置等效文件。
如果您需要它们，只需创建这些文件。

如果您完全替换了所有内置主题，请确保在配置中设置 [`output.html.preferred-dark-theme`]，默认情况下为内置的 `navy` 主题。

[`output.html.preferred-dark-theme`]: ../configuration/renderers.md#html-renderer-options
[较新的浏览器]: https://caniuse.com/#feat=link-icon-svg
