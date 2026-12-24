# index.hbs

`index.hbs` 是用于渲染书籍的 handlebars 模板。Markdown 文件会被处理成 HTML，然后注入到该模板中。

如果你想更改书籍的布局或样式，很可能需要对这个模板进行一些修改。以下是你需要了解的内容。

## Data

很多数据通过“context”暴露给handlebars模板。在handlebars模板中，您可以使用/{number}来访问这些信息。

```handlebars
{{name_of_property}}
```

这里是一个暴露的属性列表：

- ***language*** 书籍的语言形式为 `en`，如在 `book.toml` 中所指定（若未指定，则默认为 `en`）。例如用于 <code
  class="language-html">\<html lang=\"{8}\"></code>。
- ***title*** 当前页面使用的标题。这与 `{{ chapter_title }} - {{ book_title }}` 相同，除非 `book_title` 未设置，此时则默认为 `chapter_title`。
- ***book_title*** 书籍的标题，如在 `book.toml` 中所指定。
- ***chapter_title*** 当前章节的标题，如在 `SUMMARY.md` 中所列出。

- ***path*** 从源目录到原始 markdown 文件的相对路径。
- ***content*** 这是渲染后的 markdown 内容。
- ***path_to_root*** 这是一个仅包含 `../` 的路径，指向当前文件的书的根目录。由于原始目录结构被保留，因此可以将相对链接前缀添加此 `path_to_root`。
- ***previous*** 和 ***next*** 这些对象用于链接到前一章和下一章。它们包含相应章节的 `title` 和 `link` 属性。
- ***chapters*** 是一个字典数组，形式为 ```json
  {"section": "1.2.1", "name": "name of this chapter", "path": "dir/markdown.md"}
  ```，包含书中的所有章节。例如，用于构建目录（侧边栏）。

## Handlebars helpers

除了你可以访问的属性之外，还有一些 Handlebars 辅助函数可供使用。

### toc

toc helper 的用法如下

```handlebars
{{#toc}}{{/toc}}
```

并输出一些看起来像这样的内容，具体取决于你的书的结构

```html
<ul class="chapter">
    <li><a href="link/to/file.html">Some chapter</a></li>
    <li>
        <ul class="section">
            <li><a href="link/to/other_file.html">Some other Chapter</a></li>
        </ul>
    </li>
</ul>
```

如果你想制作一个结构不同的目录，你可以访问 chapters 属性，其中包含所有数据。目前唯一的限制是你必须使用 JavaScript 而不是 handlebars 辅助函数来实现。

```html
<script>
var chapters = {{chapters}};
// Processing here
</script>
```

### resource

静态文件的路径。
它隐式包含 `path_to_root`，
并处理文件名中带有哈希值的重命名文件。

```handlebars
<link rel="stylesheet" href="{{ resource "css/chrome.css" }}">
```

### fa

mdBook 包含 [Font Awesome Free 的](https://fontawesome.com)  
MIT 许可的 SVG 文件。它接受三个位置参数：

1. 类型：可以是 "solid"、"regular" 和 "brands" 中的一种（目前不支持 "light" 和 "duotone"）
2. 图标：从
   [免费图标集](https://fontawesome.com/v6/search) 中选择任意一个
3. ID（可选）：如果提供，将会在图标的包裹 `<span>` 标签中添加一个 HTML ID 属性

例如，这种 handlebars 语法将变成以下 HTML：

```handlebars
{{fa "solid" "print" "print-button"}}
```

```html
<span class=fa-svg id="print-button"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path d="M448 192V77.25c0-8.49-3.37-16.62-9.37-22.63L393.37 9.37c-6-6-14.14-9.37-22.63-9.37H96C78.33 0 64 14.33 64 32v160c-35.35 0-64 28.65-64 64v112c0 8.84 7.16 16 16 16h48v96c0 17.67 14.33 32 32 32h320c17.67 0 32-14.33 32-32v-96h48c8.84 0 16-7.16 16-16V256c0-35.35-28.65-64-64-64zm-64 256H128v-96h256v96zm0-224H128V64h192v48c0 8.84 7.16 16 16 16h48v96zm48 72c-13.25 0-24-10.75-24-24 0-13.26 10.75-24 24-24s24 10.74 24 24c0 13.25-10.75 24-24 24z"/></svg></span>
```
