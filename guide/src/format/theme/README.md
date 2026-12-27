# 主题

默认渲染器使用一个[handlebars](https://handlebarsjs.com)模板来
渲染你的Markdown文件，并包含在mdBook二进制文件中的默认主题。

主题是完全可定制的，你可以通过在项目根目录的`src`文件夹旁边添加一个`theme`目录来选择性地替换每个主题文件。创建一个新的文件，文件名与你想要覆盖的文件名相同，现在这个文件将会替代默认文件使用。

你可以覆盖的文件如下：

- **_index.hbs_** 是handlebars模板。
- **_head.hbs_** 被追加到HTML `<head>` 部分。
- **_header.hbs_** 内容被追加到每个书籍页面顶部。
- **_css/_** 包含用于样式化的CSS文件。
    - **_css/chrome.css_** 用于UI元素。
    - **_css/general.css_** 是基本样式。
    - **_css/print.css_** 用于打印机输出样式。
    - **_css/variables.css_** 包含其他CSS文件中使用的变量。
- **_book.js_** 主要用于添加客户端功能，比如隐藏/显示侧边栏，改变主题，等等。
- **_highlight.js_** 用于高亮代码片段的JavaScript，通常不需要修改它。
- **_highlight.css_** 是代码高亮的主题。
- **_favicon.svg_** 和 **_favicon.png_** 是将要使用的网站图标。SVG版本由[较新浏览器]使用。
- **fonts/fonts.css** 包含了需要加载的字体定义。自定义字体可以包含在`fonts`目录中。

通常，当你想要调整主题时，并不需要覆盖所有文件。如果你只需要更改样式表，覆盖其他文件是没有必要的。因为自定义文件优先于内置文件，它们不会随着新的修正/功能更新。

**注意：** 当你覆盖一个文件时，可能会破坏一些功能。因此我建议使用默认主题中的文件作为模板，并仅添加/修改你需要的部分。你可以通过使用`mdbook init --theme`自动将默认主题复制到你的源目录中，然后移除你不想覆盖的文件。

`mdbook init --theme` 并不会创建上述列出的所有文件。
一些文件，例如`head.hbs`，并没有内置等价物。
如果你需要它们，只需创建这些文件即可。

如果你完全替换了所有内置主题，请确保也设置了[`output.html.preferred-dark-theme`]在配置中，其默认值为内置的`navy`主题。

[`output.html.preferred-dark-theme`]: ../configuration/renderers.md#html-renderer-options
[较新浏览器]: https://caniuse.com/#feat=link-icon-svg
