# 主题

默认渲染器使用一个[handlebars](https://handlebarsjs.com)模板来
渲染你的Markdown文件，并且包含在mdBook二进制文件中默认的主题。

主题完全可自定义，您可以通过在项目根目录中 `src` 文件夹旁边添加一个 `theme` 目录来选择性地替换主题中的每个文件。创建一个与您想要覆盖的文件同名的新文件，现在将使用该文件而不是默认文件。

以下是你可以覆盖的文件：

- **_index.hbs_** 是 Handlebars 模板。
- **_head.hbs_** 附加到 HTML 的 `<head>` 部分。
- **_header.hbs_** 内容附加在每一本书页面的顶部。
- **_css/_** 包含用于书籍样式的 CSS 文件。
    - **_css/chrome.css_** 用于 UI 元素。
    - **_css/general.css_** 是基础样式。
    - **_css/print.css_** 用于打印机输出的样式。
    - **_css/variables.css_** 包含在其他 CSS 文件中使用的变量。
- **_book.js_** 主要用于添加客户端功能，如隐藏 / 显示侧边栏，更改主题等。
- **_highlight.js_** 用于高亮显示代码片段的 JavaScript，通常不需要修改它。
- **_highlight.css_** 用于代码高亮显示的主题。
- **_favicon.svg_** 和 **_favicon.png_** 是将要使用的网页图标。SVG 版本被 [新浏览器] 使用。
- **fonts/fonts.css** 包含加载哪些字体的定义。自定义字体可以放在 `fonts` 目录中。

通常，当你想要调整主题时，并不需要覆盖所有文件。如果你只需要在样式表中进行更改，那么覆盖其他文件是没有必要的。因为自定义文件的优先级高于内置文件，所以它们不会随着新修复的错误或新增的功能而更新。

**注意：** 当你覆盖一个文件时，有可能会破坏某些功能。因此我建议使用默认主题中的文件作为模板，并且只添加或修改你需要的部分。你可以通过使用 `mdbook init --theme` 自动将默认主题复制到你的源目录中，然后只需移除你不希望覆盖的文件。

`mdbook init --theme` 不会创建上面列出的每个文件。
一些文件，如 `head.hbs`，没有内置的等效文件。
如果您需要这些文件，只需创建它们。

如果您完全替换所有内置主题，请确保在配置中也设置
[`output.html.preferred-dark-theme`]，其默认值为内置的 `navy` 主题。

[`output.html.preferred-dark-theme`]: ../configuration/renderers.md#html-render器选项
[新的浏览器]: https://caniuse.com/#feat=link-icon-svg