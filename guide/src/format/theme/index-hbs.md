# index.hbs

`index.hbs` 是用于渲染书籍的 Handlebars 模板。Markdown 文件会被处理成 HTML 并注入到该模板中。

如果你想更改书籍的布局或样式，你可能需要稍微修改这个模板。以下是你需要了解的内容。

## 数据

许多数据通过“上下文”暴露给 Handlebars 模板。在 Handlebars 模板中，你可以使用以下语法访问这些信息：

```handlebars
{{name_of_property}}
```

以下是暴露的属性列表：

- ***language*** 书籍的语言，形式为 `en`，在 `book.toml` 中指定（如果没有指定，默认为 `en`）。例如，可以在 `<html lang="{{ language }}">` 中使用。
- ***title*** 当前页面的标题。这与 `{{ chapter_title }} - {{ book_title }}` 相同，除非 `book_title` 在 `book.toml` 中未设置，此时默认为 `chapter_title`。
- ***book_title*** 书籍的标题，从 `book.toml` 中指定。
- ***chapter_title*** 当前章节的标题，从 `SUMMARY.md` 中列出。
- ***path*** 从源目录到原始 Markdown 文件的相对路径。
- ***content*** 渲染后的 Markdown 内容。
- ***path_to_root*** 一个包含 `../` 的路径，从当前文件指向书籍的根目录。由于原始目录结构被保留，因此可以使用此 `path_to_root` 作为相对链接的前缀。
- ***previous*** 和 ***next*** 这些对象用于链接到上一章和下一章。它们包含对应章节的 `title` 和 `link` 属性。
- ***chapters*** 是一个字典数组，形式为
  ```json
  {"section": "1.2.1", "name": "章节名称", "path": "dir/markdown.md"}
  ```
  包含所有章节的信息。例如，可以用于构建目录（侧边栏）。

## Handlebars 帮助函数

除了可以访问的属性，还有一些 Handlebars 帮助函数可供使用。

### toc

`toc` 帮助函数使用如下：

```handlebars
{{#toc}}{{/toc}}
```

输出如下，具体形式取决于书籍的结构：

```html
<ul class="chapter">
    <li><a href="link/to/file.html">某些章节</a></li>
    <li>
        <ul class="section">
            <li><a href="link/to/other_file.html">其他章节</a></li>
        </ul>
    </li>
</ul>
```

如果你想生成具有不同结构的目录，可以访问包含所有数据的 `chapters` 属性。目前的限制是，你必须使用 JavaScript 而不是 Handlebars 帮助函数来完成此操作。

```html
<script>
var chapters = {{chapters}};
// 处理代码
</script>
```

### resource

静态文件的路径。
它隐含包含 `path_to_root`，并且考虑了文件名中包含哈希的文件。

```handlebars
<link rel="stylesheet" href="{{ resource "css/chrome.css" }}">
```

### fa

mdBook 包含 [Font Awesome Free](https://fontawesome.com) 的 MIT 许可证的 SVG 文件副本。它接受三个位置参数：

1. 类型：`solid`、`regular` 和 `brands`（light 和 duotone 目前不支持）
2. 图标：从 [免费图标集](https://fontawesome.com/v6/search) 中选择
3. ID（可选）：如果包含，则会在图标的 `<span>` 包围标签中添加一个 HTML `id` 属性

例如，以下 Handlebars 语法将生成如下 HTML：

```handlebars
{{fa "solid" "print" "print-button"}}
```

```html
<span class="fa-svg" id="print-button"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path d="M448 192V77.25c0-8.49-3.37-16.62-9.37-22.63L393.37 9.37c-6-6-14.14-9.37-22.63-9.37H96C78.33 0 64 14.33 64 32v160c-35.35 0-64 28.65-64 64v112c0 8.84 7.16 16 16 16h48v96c0 17.67 14.33 32 32 32h320c17.67 0 32-14.33 32-32v-96h48c8.84 0 16-7.16 16-16V256c0-35.35-28.65-64-64-64zm-64 256H128v-96h256v96zm0-224H128V64h192v48c0 8.84 7.16 16 16 16h48v96zm48 72c-13.25 0-24-10.75-24-24 0-13.26 10.75-24 24-24s24 10.74 24 24c0 13.25-10.75 24-24 24z"/></svg></span>
```
