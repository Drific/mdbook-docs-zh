# Markdown

mdBook 的 [解析器](https://github.com/raphlinus/pulldown-cmark) 遵循 [CommonMark](https://commonmark.org/) 规范，并包含以下一些扩展。你可以通过快速 [教程](https://commonmark.org/help/tutorial/) 学习，或 [实时尝试](https://spec.commonmark.org/dingus/) CommonMark。本文档不包含完整的 Markdown 概述，但下面是一些基础知识的高层次概述。如需更深入的体验，请查看 [Markdown 指南](https://www.markdownguide.org)。

## Text and paragraphs

文本的渲染相对可预测：

这里有一行文字。

This is a new line.
```

看起来会像你预期的那样：

Here is a line of text.

This is a new line.

## Headings

标题使用 `#` 标记，并且应单独成行。更多的 `#` 表示更小的标题：

```markdown
### A heading 

Some text.

#### A smaller heading 

More text.
```

### A heading 

Some text.

#### A smaller heading 

More text.

## Lists

列表可以是无序的或有序的。有序列表会自动排序：

* 牛奶
* 鸡蛋
* 黄油

1. 胡萝卜
1. 青菜
1. 芹菜

* milk
* eggs
* butter

1. 胡萝卜
1. 青菜
1. 芹菜

## Links

链接到一个 URL 或本地文件很简单：

```markdown
Use [mdBook](https://github.com/rust-lang/mdBook). 

Read about [mdBook](mdbook.md).

现在是[一个 mdBook 链接]，不是内联的，与上面不同。

A bare url: <https://www.rust-lang.org>.

[一个 mdBook 链接]: https://github.com/rust-lang/mdBook
```

Use [mdBook](https://github.com/rust-lang/mdBook). 

Read about [mdBook](mdbook.md).

现在是[一个 mdBook 链接]，不是内联的，不同于上面的例子。

A bare url: <https://www.rust-lang.org>.

[一个 mdBook 链接]: https://github.com/rust-lang/mdBook
----

以`.md`结尾的相对链接将被转换为`.html`扩展名。
在可能的情况下，建议使用`.md`链接。
这在在mdBook之外查看Markdown文件时非常有用，例如在GitHub或GitLab上，这些平台会自动渲染Markdown。

指向 `README.md` 的链接将被转换为 `index.html`。  
这是由于某些服务（如 GitHub）会自动渲染 README 文件，但 Web 服务器通常期望根文件名为 `index.html`。

您可以使用 `#` 片段链接到特定的标题。  
例如，`mdbook.md#text-and-paragraphs` 会链接到上面的 [Text and Paragraphs](#text-and-paragraphs) 部分。  
ID 是通过将标题进行转换生成的，例如转换为小写并用连字符替换空格。  
您可以点击任意标题，然后查看浏览器中的 URL，以了解片段的具体形式。

## Images

包含图片只需包含一个指向它们的链接，这与上面的 _链接_ 部分类似。以下 markdown 包含了位于与当前文件同一级别的 `images` 目录中的 Rust 标志 SVG 图像：

```markdown
![The Rust Logo](images/rust-logo-blk.svg)
```

当使用 mdBook 构建时，会生成以下 HTML：

```html
<p><img src="images/rust-logo-blk.svg" alt="The Rust Logo" /></p>
```

当然，它会像这样显示图像：

![The Rust Logo](images/rust-logo-blk.svg)

## Extensions

mdBook 除了标准的 CommonMark 规范之外，还有一些扩展功能。

### Strikethrough

文本可以通过在文本两侧各使用一个或两个波浪线字符来用一条水平线穿过中间进行渲染：

```text
An example of ~~strikethrough text~~.
```

This example will render as:

> ~~划掉文本的例子~~

这使用了 [GitHub Strikethrough 扩展][删除线]。

### Footnotes

脚注会在文本中生成一个小型的编号链接，点击该链接会将读者带到项目底部的脚注文本。脚注标签的写法类似于链接参考，以一个箭头开头。脚注文本的写法类似于链接参考定义，标签之后跟随文本。示例：

这是一个脚注[^note]的例子。

[^note]: This text is the contents of the footnote, which will be rendered
    向下靠近底部。

This example will render as:

> 这是脚注[^note]的一个例子。
>
> [^note]：这段文字是脚注的内容，将会被渲染在页面底部。

脚注会根据脚注的书写顺序自动编号。

### Tables

表格可以通过使用竖线和破折号来绘制表格的行和列。这些将被转换为形状相符的 HTML 表格。示例：

```text
| Header1 | Header2 |
|---------|---------|
| abc     | def     |
```

此示例将渲染得与以下内容类似：

| Header1 | Header2 |
|---------|---------|
| abc     | def     |

查看 [GitHub Tables 扩展][表格] 的规范，以获取有关支持的精确语法的更多详细信息。

### Task lists

任务列表可以用作已完成项目的检查清单。  
示例：

```md
- [x] Complete task
- [ ] Incomplete task
```

This will render as:

> - [x] 完成任务
> - [ ] 未完成任务

请参阅 [任务列表扩展] 的规范以获取更多详细信息。

### Smart punctuation

一些ASCII标点符号序列将自动转换为花哨的Unicode字符：

| ASCII序列 | Unicode |
|----------|---------|
| `--`      | –       |
| `---`     | —       |
| `...`     | …       |
| `"`      | “ 或 ”，根据上下文而定 |
| `'`      | ‘ 或 ’，根据上下文而定 |

所以，不需要手动输入这些 Unicode 字符！

此功能默认启用。
如需禁用，请参阅 [output.html.smart-punctuation] 配置选项。

[删除线]: https://github.github.com/gfm/#strikethrough-extension-
[表格]: https://github.github.com/gfm/#tables-extension-
[任务列表扩展]: https://github.github.com/gfm/#task-list-items-extension-
[output.html.smart-punctuation]: configuration/renderers.md#html-renderer-options

### Heading attributes

标题可以拥有自定义的 HTML ID 和类。这使您即使更改标题文本也能保持相同的 ID，还可以在标题中添加多个类。

Example:
```md
# Example heading { #first .class1 .class2 }
```

这会创建一个带有内容 `Example heading`、ID `first` 和类 `class1` 和 `class2` 的一级标题。请注意，属性之间应以空格分隔。

更多信息请参见 [heading attrs spec page](https://github.com/raphlinus/pulldown-cmark/blob/master/pulldown-cmark/specs/heading_attrs.txt)。

### Definition lists

定义列表可用于诸如术语表条目之类的内容。术语单独成行，后面跟着一个或多个定义。每个定义必须以 `:` 开始（在 0-2 个空格之后）。

Example:

term A
  : 这是 term A 的定义。文本
    可以跨越多行。

term B
  ：这是 term B 的定义。
  ：这有多个定义。

This will render as:

术语 A
  ：这是术语 A 的定义。文本
    可以跨多行。

term B
  : 这是 term B 的定义。
  : 这有多个定义。

术语也可以像标题一样点击，这将把浏览器的URL直接指向该术语。

查看 [定义列表规范](https://github.com/pulldown-cmark/pulldown-cmark/blob/HEAD/pulldown-cmark/specs/definition_lists.txt) 以获取有关语法具体细节的更多信息。查看 [维基百科词典指南](https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style/Glossaries#General_guidelines_for_writing_glossaries) 以了解如何编写词典的一些指导原则。

此功能默认启用。
要禁用它，请参阅 [output.html.definition-lists] 配置选项。

[output.html.definition-lists]: configuration/renderers.md#html-renderer-options

### Admonitions

一种 admonition 是一种特殊的 callout 或 notice 块，用于突出显示重要信息。它以一个带有特殊标记的块引用形式书写。

> [!NOTE]
> 一般信息或额外上下文。

> [!提示]
> 一个有用的建议或最佳实践

> [!IMPORTANT]
> 不可错过的重要信息

> [!WARNING]
> 关键信息，强调潜在风险。

> [!注意]
> 需要谨慎对待的潜在问题信息。

These will render as:

> [!NOTE]
> 一般信息或额外上下文

> [!提示]
> 一个有用的建议或最佳实践

> [!IMPORTANT]
> 不可错过的重要信息

> [!警告]
> 提示潜在风险的关键信息。

> [!注意]
> 关于需要谨慎对待的潜在问题。

此功能默认启用。
如需禁用，请参阅 [output.html.admonitions] 配置选项。

[output.html.admonitions]: configuration/renderers.md#html-renderer-options

## Zoom-in

所有章节内容中的图片都有“放大”功能：你可以点击图片使其变大，再次点击则恢复原尺寸。你也可以使用键盘来聚焦图片，按空格键即可放大或缩小图片。