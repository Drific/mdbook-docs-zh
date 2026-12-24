# Theme

默认的渲染器使用一个 [handlebars](https://handlebarsjs.com) 模板来
渲染您的 markdown 文件，并且随 mdBook 二进制文件一起包含了一个默认主题。

该主题完全可自定义，您可以通过在项目根目录下添加一个`theme`目录，来选择性地替换主题中的每一个文件。创建一个与您想要覆盖的文件同名的新文件，这样该文件就会替代默认文件被使用。

这里是你可覆盖的文件：

- **_index.hbs_** 是 handlebars 模板。
- **_head.hbs_** 会附加到 HTML `<head>` 部分。
- **_header.hbs_** 内容会附加到每本书的页面顶部。
- **_css/_** 包含用于样式书的 CSS 文件。
    - **_css/chrome.css_** 用于 UI 元素。
    - **_css/general.css_** 是基础样式。
    - **_css/print.css_** 是打印输出的样式。
    - **_css/variables.css_** 包含用于其他 CSS 文件的变量。
- **_book.js_** 主要用于添加客户端功能，例如隐藏 / 显示侧边栏、更改主题等。
- **_highlight.js_** 是用于突出显示代码片段的 JavaScript，您不需要修改它。
- **_highlight.css_** 是用于代码突出显示的主题。
- **_favicon.svg_** 和 **_favicon.png_** 是将要使用的 favicon。SVG 版本由 [更新的浏览器] 使用。
- **fonts/fonts.css** 包含要加载的字体定义。自定义字体可以包含在 `fonts` 目录中。

通常，当你想要调整主题时，你不需要覆盖所有文件。如果你只需要修改样式表，就没有必要覆盖其他所有文件。因为自定义文件会优先于内置文件，因此它们不会随着新修复 / 功能而更新。

**注意：** 当你覆盖一个文件时，可能会破坏一些功能。因此我建议你使用默认主题中的文件作为模板，只添加/修改你需要的部分。你可以通过使用 `mdbook init --theme` 将默认主题自动复制到你的源目录中，然后仅删除你不希望覆盖的文件。

`mdbook init --theme` 不会创建上述列表中的每一个文件。
一些文件，例如 `head.hbs`，没有内置的等价文件。
如果需要的话，只需创建该文件即可。

如果你完全替换了所有内置主题，请确保也在配置中设置 [输出.html.首选深色主题]，其默认值为内置的 `navy` 主题。

[输出.html.首选深色主题]: ../configuration/renderers.md#html-renderer-options
[更新的浏览器]: https://caniuse.com/#feat=link-icon-svg
