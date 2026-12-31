# index.hbs

`index.hbs` 是用于渲染书籍的 handlebars 模板。Markdown 文件被处理为 HTML，
然后注入到该模板中。

如果你想更改书籍的布局或样式，你很可能需要稍微修改这个模板。以下是你需要了解的内容。

## 数据

许多数据通过“上下文”暴露给 handlebars 模板。在 handlebars 模板中，你可以使用

```handlebars
{{name_of_property}}
```

来访问这些信息。

以下是暴露出的属性列表：

- ***language*** 书籍的语言，形式为 `en`，在 `book.toml` 中指定（如果未指定，则默认为 `en`）。例如可在 <code
  class="language-html">\<html lang=\"{{ language }}\"></code> 中使用。
- ***title*** 当前页面使用的标题。除非 `book_title` 未设置，否则它与 `{{ chapter_title }} - {{ book_title }}` 相同；在这种情况下，它仅默认为 `chapter_title`。
- ***book_title*** 书籍标题，在 `book.toml` 中指定。
- ***chapter_title*** 当前章节的标题，如 `SUMMARY.md` 中所列。

- ***path*** 从源目录到原始 Markdown 文件的相对路径。
- ***content*** 这是渲染后的 Markdown。
- ***path_to_root*** 这是一条仅包含 `../` 的路径，从当前文件指向书籍根目录。由于原始目录结构会被保留，为相对链接添加该 `path_to_root` 前缀很有用。
- ***previous*** 和 ***next*** 这是用于链接到上一章和下一章的对象。它们包含对应章节的 `title` 和 `link` 属性。
- ***chapters*** 是一个字典数组，形式如下：
  ```json
  {"section": "1.2.1", "name": "name of this chapter", "path": "dir/markdown.md"}
  ```
  包含书籍的所有章节。例如，可用于构建目录（侧边栏）。

## Handlebars 辅助函数

除了可访问的属性之外，你还可以使用一些 handlebars 辅助函数。

### toc

`toc` 辅助函数的用法如下：

```handlebars
{{#toc}}{{/toc}}
```

它输出的内容大致如下，具体取决于书籍的结构：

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

如果你希望使用另一种结构生成目录，可以访问包含所有数据的 `chapters` 属性。目前唯一的限制是，你必须使用 JavaScript 而不是 handlebars 辅助函数来实现。

```html
<script>
var chapters = {{chapters}};
// Processing here
</script>
```

### resource

静态文件的路径。
它隐含地包含 `path_to_root`，
并会考虑文件名中带有哈希的重命名文件。

```handlebars
<link rel="stylesheet" href="{{ resource "css/chrome.css" }}">
```

### fa

mdBook 包含一份来自 [Font Awesome Free 的](https://fontawesome.com) MIT 许可 SVG 文件的副本。它接受三个位置参数：

1. 类型：可选 "solid"、"regular" 或 "brands"（目前不支持
   light 和 duotone）
2. 图标：可从
   [免费图标集](https://fontawesome.com/v6/search)中选择的任何图标
3. ID（可选）：如果包含，则会在图标外层的 `<span>`
   标签上添加 HTML ID 属性。

例如，此 handlebars 语法将变成此 HTML：

```handlebars
{{fa "solid" "print" "print-button"}}
```

```html
<span class=fa-svg id="print-button"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path d="M448 192V77.25c0-8.49-3.37-16.62-9.37-22.63L393.37 9.37c-6-6-14.14-9.37-22.63-9.37H96C78.33 0 64 14.33 64 32v160c-35.35 0-64 28.65-64 64v112c0 8.84 7.16 16 16 16h48v96c0 17.67 14.33 32 32 32h320c17.67 0 32-14.33 32-32v-96h48c8.84 0 16-7.16 16-16V256c0-35.35-28.65-64-64-64zm-64 256H128v-96h256v96zm0-224H128V64h192v48c0 8.84 7.16 16 16 16h48v96zm48 72c-13.25 0-24-10.75-24-24 0-13.26 10.75-24 24-24s24 10.74 24 24c0 13.25-10.75 24-24 24z"/></svg></span>
```
