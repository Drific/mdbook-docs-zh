# Markdown

mdBook 的[解析器](https://github.com/raphlinus/pulldown-cmark)遵循 [CommonMark](https://commonmark.org/) 规范，并包含下文描述的一些扩展。
你可以快速查看[教程](https://commonmark.org/help/tutorial/)，
或实时[体验](https://spec.commonmark.org/dingus/) CommonMark。完整的 Markdown 概述不属于本文档的范围，但下面是部分基础内容的高层概览。若想获得更深入的了解，请查看
[Markdown 指南](https://www.markdownguide.org)。

## 文本与段落

文本渲染相对可预测： 

```markdown
Here is a line of text.

This is a new line.
```

看起来可能正如你所料：

这里有一行文本。

这是一个新行。

## 标题

标题使用 `#` 标记，并应单独成行。更多的 `#` 表示更小的标题：

```markdown
### A heading 

Some text.

#### A smaller heading 

More text.
```

### 一个标题 

一些文本。

#### 一个更小的标题 

更多文本。

## 列表

列表可以是无序或有序。有序列表会自动编号：

```markdown
* milk
* eggs
* butter

1. carrots
1. celery
1. radishes
```

* 牛奶
* 鸡蛋
* 黄油

1. 胡萝卜
1. 芹菜
1. 萝卜

## 链接

链接到 URL 或本地文件很简单：

```markdown
Use [mdBook](https://github.com/rust-lang/mdBook). 

Read about [mdBook](mdbook.md).

And now [an mdBook link] that is not inline, unlike the above.

A bare url: <https://www.rust-lang.org>.

[an mdBook link]: https://github.com/rust-lang/mdBook
```

使用 [mdBook](https://github.com/rust-lang/mdBook)。 

阅读关于 [mdBook](mdbook.md)。

现在是 [mdBook 链接]，不像上面那样是内联链接。

一个裸 URL：<https://www.rust-lang.org>。

[mdBook 链接]: https://github.com/rust-lang/mdBook
----

以 `.md` 结尾的相对链接会被转换为 `.html` 扩展名。
建议尽可能使用 `.md` 链接。
这在 mdBook 外部查看 Markdown 文件时很有用，例如在 GitHub 或 GitLab 上，这些服务会自动渲染 Markdown。

链接到 `README.md` 会被转换为 `index.html`。
这样处理是因为 GitHub 等某些服务会自动渲染 README 文件，但 Web 服务器通常期望根文件名为 `index.html`。

你可以使用 `#` 片段链接到单独的标题。
例如，`mdbook.md#text-and-paragraphs` 会链接到上面的[文本与段落](#text-and-paragraphs)节。
该 ID 由标题文本转换生成，例如转换为小写并将空格替换为短横线。
你可以点击任意标题，查看浏览器中的 URL，了解片段的样子。

## 图片

在 Markdown 中包含图片只需要加入一个图片链接，类似于上面的_链接_节。下面的 Markdown
包含位于本文件同级 `images` 目录中的 Rust 标志 SVG 图片：

```markdown
![The Rust Logo](images/rust-logo-blk.svg)
```

使用 mdBook 构建时，这会生成以下 HTML：

```html
<p><img src="images/rust-logo-blk.svg" alt="The Rust Logo" /></p>
```

当然，这也会像下面这样显示图片：

![Rust 标志](images/rust-logo-blk.svg)

## 扩展

mdBook 在标准 CommonMark 规范之外还有若干扩展。

### 删除线

可以通过在文本每侧添加一个或两个波浪线字符，使文本渲染时中间带有水平删除线：

```text
An example of ~~strikethrough text~~.
```

此示例渲染为：

> 一个 ~~删除线文本~~ 的示例。

这遵循 [GitHub 删除线扩展][删除线]。

### 脚注

脚注会在文本中生成一个小型编号链接，点击后会将读者跳转到该条目底部的脚注文本。脚注
标签的书写方式类似链接引用，只是在前面加一个脱字符。脚注文本的书写方式类似链接引用定义，
标签后跟文本。示例：

```text
This is an example of a footnote[^note].

[^note]: This text is the contents of the footnote, which will be rendered
    towards the bottom.
```

此示例渲染为：

> 这是一个脚注[^note]的示例。
>
> [^note]: 这段文本是脚注的内容，它会渲染到
>     页面底部。

脚注会根据书写顺序自动编号。

### 表格

表格可以使用竖线和短横线来绘制行和列。这些内容会被转换为形状匹配的 HTML 表格。示例：

```text
| Header1 | Header2 |
|---------|---------|
| abc     | def     |
```

此示例渲染效果类似：

| 标题1 | 标题2 |
|---------|---------|
| 甲 | 乙 |

更多确切语法细节，请参阅 [GitHub 表格扩展][表格] 规范。

### 任务列表

任务列表可用作已完成事项的清单。示例：

```md
- [x] Complete task
- [ ] Incomplete task
```

这将渲染为：

> - [x] 已完成任务
> - [ ] 未完成任务

更多细节，请参阅[任务列表扩展]规范。

### 智能标点

某些 ASCII 标点序列会自动转换为精致的 Unicode 字符：

| ASCII 序列 | Unicode |
|----------------|---------|
| `--`           | –       |
| `---`          | —       |
| `...`          | …       |
| `"`            | “ 或 ”，取决于上下文 |
| `'`            | ‘ 或 ’，取决于上下文 |

因此，无需手动输入这些 Unicode 字符！

此功能默认启用。
若要禁用它，请参阅 [`output.html.smart-punctuation`][智能标点] 配置选项。

[删除线]: https://github.github.com/gfm/#strikethrough-extension-
[表格]: https://github.github.com/gfm/#tables-extension-
[任务列表扩展]: https://github.github.com/gfm/#task-list-items-extension-
[智能标点]: configuration/renderers.md#html-renderer-options

### 标题属性

标题可以具有自定义 HTML ID 和类。这使你在更改标题文本时仍可以保持同一 ID，也允许你在标题中添加多个类。

示例：
```md
# Example heading { #first .class1 .class2 }
```

这会使标题级别为 1，内容为 `Example heading`，ID 为 `first`，类为 `class1` 和 `class2`。请注意，属性之间应使用空格分隔。

更多信息可以在[标题属性规范页面](https://github.com/raphlinus/pulldown-cmark/blob/master/pulldown-cmark/specs/heading_attrs.txt)中找到。

### 定义列表

定义列表可用于术语表条目。术语单独成行，随后是一个或多个定义。每个定义必须以 `:` 开头（前面可有 0-2 个空格）。

示例：

```md
term A
  : This is a definition of term A. Text
    can span multiple lines.

term B
  : This is a definition of term B.
  : This has more than one definition.
```

这将渲染为：

术语 A
  : 这是术语 A 的定义。文本可以
    跨多行。

术语 B
  : 这是术语 B 的定义。
  : 它有多个定义。

术语就像标题一样可点击，这会将浏览器 URL 直接指向该术语。

更多关于语法细节的信息，请参阅[定义列表规范](https://github.com/pulldown-cmark/pulldown-cmark/blob/HEAD/pulldown-cmark/specs/definition_lists.txt)。关于编写术语表的指南，请参阅[维基百科术语表指南](https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style/Glossaries#General_guidelines_for_writing_glossaries)。

此功能默认启用。
若要禁用它，请参阅 [`output.html.definition-lists`][定义列表] 配置选项。

[定义列表]: configuration/renderers.md#html-renderer-options

### 提示块

提示块是一种特殊类型的标注或通知块，用于突出重要信息。它写成块引用，并在第一行带有特殊标记。

```md
> [!NOTE]
> General information or additional context.

> [!TIP]
> A helpful suggestion or best practice.

> [!IMPORTANT]
> Key information that shouldn't be missed.

> [!WARNING]
> Critical information that highlights a potential risk.

> [!CAUTION]
> Information about potential issues that require caution.
```

这些将渲染为：

> [!NOTE]
> 一般信息或附加上下文。

> [!TIP]
> 有用的建议或最佳实践。

> [!IMPORTANT]
> 不应错过的关键信息。

> [!WARNING]
> 突出潜在风险的重要信息。

> [!CAUTION]
> 需要注意的潜在问题信息。

此功能默认启用。
若要禁用它，请参阅 [`output.html.admonitions`][提示块] 配置选项。

[提示块]: configuration/renderers.md#html-renderer-options

## 放大

所有章节内容中的图片都具有“放大”功能：你可以点击图片使其变大，再次点击即可缩小。你也可以使用键盘聚焦图片，并按空格键放大或缩小。
