# index.hbs

`index.hbs` 是用于渲染书籍的 Handlebars 模板。Markdown 文件被处理为 HTML，然后注入到该模板中。

如果你想更改书籍的布局或样式，你可能需要稍微修改这个模板。这里是你需要了解的内容。

## 数据

许多数据通过“context”暴露给handlebars模板。在handlebars模板中，你可以通过以下方式访问这些信息：

```handlebars
{{name_of_property}}
```

这里列出了一些暴露的属性：

- ***language*** 书的语言形式为 `en`，如在 `book.toml` 中指定（未指定时默认为 `en`）。可用于在 <code class="language-html">&lt;html lang="{{ language }}"&gt;</code> 中。
- ***title*** 当前页面使用的标题。此值与 `{{ chapter_title }} - {{ book_title }}` 相同，除非 `book_title` 在 `book.toml` 中未设置，则默认为 `chapter_title`。
- ***book_title*** 书的标题，如在 `book.toml` 中指定。
- ***chapter_title*** 当前章节的标题，如在 `SUMMARY.md` 中列出。

- ***path*** 相对于源目录的原始 Markdown 文件的相对路径。
- ***content*** 这是渲染后的 Markdown 内容。
- ***path_to_root*** 这是一个包含仅由 `../` 构成的路径，指向当前文件所在书籍的根目录。由于原始目录结构被保留，因此对于相对链接前缀使用此 `path_to_root` 很有用。
- ***previous*** 和 ***next*** 这些对象用于链接到上一章和下一章。它们包含对应章节的 `title` 和 `link` 属性。
- ***chapters*** 是一个包含书籍中所有章节的字典数组，形式如下：
  ```json
  {"section": "1.2.1", "name": "本章名称", "path": "dir/markdown.md"}
  ```
  它例如用于构建目录（侧边栏）。

## Handlebars助手

除了可以访问的属性之外，还有一些 Handlebars 帮助程序可供使用。

### 目录

toc 辅助工具的使用方法如下：

```handlebars
{{#toc}}{{/toc}}
```

并根据你的书的结构输出类似的内容

```html
<ul class="章节">
    <li><a href="link/to/file.html">某个章节</a></li>
    <li>
        <ul class="部分">
            <li><a href="link/to/other_file.html">另一个章节</a></li>
        </ul>
    </li>
</ul>
```

如果您希望使用其他结构创建目录，您可以访问包含所有数据的 chapters 属性。目前的限制是，您必须使用 JavaScript 而不是 handlebars 辅助函数来实现这一点。

```html
<script>
var chapters = {{chapters}};
// 处理代码
</script>
```

### 资源

静态文件的路径。
它隐含地包含了`path_to_root`，
并且考虑到了文件名中带有哈希的重命名文件。

```handlebars
<link rel="stylesheet" href="{{ resource "css/chrome.css" }}">
```

### fa

mdBook 包含了 [Font Awesome Free](https://fontawesome.com) 的 MIT 许可的 SVG 文件。它接受三个位置参数：

1. 类型：一种为 "solid"、"regular" 和 "brands"（目前不支持 light 和 duotone）
2. 图标：从 [免费图标集](https://fontawesome.com/v6/search) 中选择的任何图标
3. ID（可选）：如果包含，则会在图标的包裹 `<span>` 标签中添加一个 HTML ID 属性

例如，这个 handlebars 语法将会变成这样的 HTML：

```handlebars
{{fa "solid" "print" "打印按钮"}}
```

```html
<span class=fa-svg id="print-button"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path d="M448 192V77.25c0-8.49-3.37-16.62-9.37-22.63L393.37 9.37c-6-6-14.14-9.37-22.63-9.37H96C78.33 0 64 14.33 64 32v160c-35.35 0-64 28.65-64 64v112c0 8.84 7.16 16 16 16h48v96c0 17.67 14.33 32 32 32h320c17.67 0 32-14.33 32-32v-96h48c8.84 0 16-7.16 16-16V256c0-35.35-28.65-64-64-64zm-64 256H128v-96h256v96zm0-224H128V64h192v48c0 8.84 7.16 16 16 16h48v96zm48 72c-13.25 0-24-10.75-24-24 0-13.26 10.75-24 24-24s24 10.74 24 24c0 13.25-10.75 24-24 24z"/></svg></span>
```