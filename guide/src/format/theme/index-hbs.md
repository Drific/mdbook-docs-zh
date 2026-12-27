# index.hbs

`index.hbs` 是用于渲染书籍的 handlebars 模板。markdown 文件被处理为 HTML，然后注入到该模板中。

如果你想改变书籍的布局或样式，可能需要稍微修改这个模板。以下是你需要知道的内容。

## 数据

大量的数据通过 "context" 暴露给 handlebars 模板。在 handlebars 模板中，你可以使用

```handlebars
{{name_of_property}}
```

来访问这些信息。以下是暴露的属性列表：

- ***language*** 书籍的语言形式为 `en`，在 `book.toml` 中指定（如果未指定，则默认为 `en`）。例如可以在 <code class="language-html"><html lang="{{ language }}"></code> 中使用。
- ***title*** 当前页面的标题。这与 `{{ chapter_title }} - {{ book_title }}` 相同，除非 `book_title` 在 `book.toml` 中未设置，此时默认为 `chapter_title`。
- ***book_title*** 书籍的标题，由 `book.toml` 中指定。
- ***chapter_title*** 当前章节的标题，由 `SUMMARY.md` 列出。
- ***path*** 相对于源目录的原始 markdown 文件的相对路径。
- ***content*** 这是已渲染的 markdown 内容。
- ***path_to_root*** 这是一个包含 `../` 的路径，指向书籍的根目录。由于原始目录结构被保留，因此对相对链接使用此 `path_to_root` 非常有用。
- ***previous*** 和 ***next*** 这些对象用于链接到前一章节和后一章节。它们包含相应章节的 `title` 和 `link` 属性。
- ***chapters*** 是一个包含所有书籍章节的字典数组，格式如下：

```json
{"section": "1.2.1", "name": "章节名称", "path": "dir/markdown.md"}
```

它用于构造例如目录（侧边栏）。

## Handlebars 辅助函数

除了可以访问的属性外，还有一些 handlebars 辅助函数供你使用。

### toc

toc 辅助函数的使用方法如下：

```handlebars
{{#toc}}{{/toc}}
```

根据书籍的结构，它输出类似以下内容：

```html
<ul class="chapter">
    <li><a href="link/to/file.html">一些章节</a></li>
    <li>
        <ul class="section">
            <li><a href="link/to/other_file.html">一些其他章节</a></li>
        </ul>
    </li>
</ul>
```

如果你希望使用另一种结构的 toc，你可以访问包含所有数据的 `chapters` 属性。目前的限制是，你必须使用 JavaScript 而不是 handlebars 辅助函数来实现。

```html
<script>
var chapters = {{chapters}};
// 处理代码
</script>
```

### resource

静态文件的路径。
它隐式包含 `path_to_root`，并考虑到文件名被哈希重命名的情况。

```handlebars
<link rel="stylesheet" href="{{ resource "css/chrome.css" }}">
```

### fa

mdBook 包含了 [Font Awesome Free](https://fontawesome.com) 的 MIT 许可证 SVG 文件。它接受三个位置参数：

1. 类型：一个 "solid"、"regular" 或 "brands"（light 和 duotone 当前不支持）
2. 图标：任何从 [免费图标集](https://fontawesome.com/v6/search) 选择的图标
3. ID（可选）：如果包含，将向图标的 `<span>` 包裹标签添加一个 HTML ID 属性

例如，这个 handlebars 语法将生成以下 HTML：

```handlebars
{{fa "solid" "print" "print-button"}}
```

```html
<span class=fa-svg id="print-button"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path d="M448 192V77.25c0-8.49-3.37-16.62-9.37-22.63L393.37 9.37c-6-6-14.14-9.37-22.63-9.37H96C78.33 0 64 14.33 64 32v160c-35.35 0-64 28.65-64 64v112c0 8.84 7.16 16 16 16h48v96c0 17.67 14.33 32 32 32h320c17.67 0 32-14.33 32-32v-96h48c8.84 0 16-7.16 16-16V256c0-35.35-28.65-64-64-64zm-64 256H128v-96h256v96zm0-224H128V64h192v48c0 8.84 7.16 16 16 16h48v96zm48 72c-13.25 0-24-10.75-24-24 0-13.26 10.75-24 24-24s24 10.74 24 24c0 13.25-10.75 24-24 24z"/></svg></span>
```
