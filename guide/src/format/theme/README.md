# 主题

默认渲染器使用 [handlebars](https://handlebarsjs.com) 模板来渲染你的 Markdown 文件，并且附带一个包含在 mdBook 二进制文件中的默认主题。

主题完全可自定义，你可以通过在项目根目录中 `src` 文件夹旁边添加一个 `theme` 目录来选择性地用自己的文件替换主题中的每个文件。创建一个与要覆盖的文件同名的新文件，然后该文件就会代替默认文件被使用。

以下是可以覆盖的文件：

- **_index.hbs_** 是 handlebars 模板。
- **_head.hbs_** 会附加到 HTML `<head>` 部分。
- **_header.hbs_** 的内容会附加到每本书页的顶部。
- **_css/_** 包含用于设置书籍样式的 CSS 文件。
    - **_css/chrome.css_** 用于 UI 元素。
    - **_css/general.css_** 是基础样式。
    - **_css/print.css_** 是打印机输出的样式。
    - **_css/variables.css_** 包含其他 CSS 文件中使用的变量。
- **_book.js_** 主要用于添加客户端功能，例如隐藏/取消隐藏侧边栏、更改主题等。
- **_highlight.js_** 是用于高亮显示代码片段的 JavaScript，你通常不需要修改它。
- **_highlight.css_** 是用于代码高亮的主题。
- **_favicon.svg_** 和 **_favicon.png_** 是将会使用的网站图标（favicon）。SVG 版本由[较新的浏览器]使用。
- **fonts/fonts.css** 包含应加载哪些字体的定义。自定义字体可以放在 `fonts` 目录中。

通常，当你想要调整主题时，不需要覆盖所有文件。如果你只需要更改样式表，就没有必要覆盖所有其他文件。因为自定义文件优先于内置文件，它们不会随新的修复/功能更新。

**注意：** 当你覆盖一个文件时，可能会破坏某些功能。因此我建议使用默认主题中的文件作为模板，只添加/修改你需要的部分。你可以使用 `mdbook init --theme` 自动将默认主题复制到你的源代码目录中，然后只删除你不想覆盖的文件。

`mdbook init --theme` 不会创建上面列出的每个文件。
有些文件（例如 `head.hbs`）没有内置的等价文件。
如果需要，请直接创建该文件。

如果你完全替换所有内置主题，请确保同时在配置中设置
[`output.html.preferred-dark-theme`]，它默认为内置的 `navy` 主题。

[`output.html.preferred-dark-theme`]: ../configuration/renderers.md#html-renderer-options
[较新的浏览器]: https://caniuse.com/#feat=link-icon-svg
