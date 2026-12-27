# Markdown

mdBook 的 [解析器](https://github.com/raphlinus/pulldown-cmark) 遵循 [CommonMark](https://commonmark.org/) 规范，并添加了一些扩展，如下所述。
你可以快速参考 [教程](https://commonmark.org/help/tutorial/)，
或者 [实时体验](https://spec.commonmark.org/dingus/) CommonMark。本文档不涵盖完整的 Markdown 介绍，但下面提供了一些基本概念的概览。想要深入了解，可以查阅
[Markdown 指南](https://www.markdownguide.org)。

## 文本和段落

文本的渲染相对直观：

```markdown
Here is a line of text.

This is a new line.
```

看起来就像你预料的那样：

Here is a line of text.

This is a new line.

## 标题

标题使用 `#` 标记，并且应该单独占一行。更多的 `#` 表示较小的标题：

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

## 列表

列表可以是无序或有序的。有序列表将自动排序：

```markdown
* milk
* eggs
* butter

1. carrots
1. celery
1. radishes
```

* milk
* eggs
* butter

1. carrots
1. celery
1. radishes

## 链接

链接到 URL 或本地文件很简单：

```markdown
Use [mdBook](https://github.com/rust-lang/mdBook). 

Read about [mdBook](mdbook.md).

And now [an mdBook link] that is not inline, unlike the above.

A bare url: <https://www.rust-lang.org>.

[an mdBook link]: https://github.com/rust-lang/mdBook
```

Use [mdBook](https://github.com/rust-lang/mdBook). 

Read about [mdBook](mdbook.md).

And now [an mdBook link] that is not inline, unlike the above.

A bare url: <https://www.rust-lang.org>.

[an mdBook link]: https://github.com/rust-lang/mdBook
----

相对链接如果以 `.md` 结尾，将被转换为 `.html` 扩展名。
推荐尽可能使用 `.md` 链接。
这在查看 Markdown 文件的原始内容时很有用，例如在 GitHub 或 GitLab 中自动渲染 Markdown。

链接到 `README.md` 将被转换为 `index.html`。
这是由于一些服务如 GitHub 会自动渲染 README 文件，但 Web 服务器通常期望根文件被命名为 `index.html`。

你可以使用 `#` 片段链接到单独的标题。
例如，`mdbook.md#text-and-paragraphs` 将链接到上面的 [文本和段落](#text-and-paragraphs) 部分。
ID 是通过转换标题生成的，例如将标题转换为小写并将空格替换为短横线。
你可以点击任何标题并在浏览器中查看 URL 来查看片段的样子。

## 图像

包含图像很简单，就像在上面的“链接”部分那样包含链接。以下 Markdown
包含在与本文件同级的 `images` 目录下的 Rust 标志 SVG 图像：

```markdown
![The Rust Logo](images/rust-logo-blk.svg)
```

在使用 mdBook 构建时将生成以下 HTML：

```html
<p><img src="images/rust-logo-blk.svg" alt="The Rust Logo" /></p>
```

当然，这将显示如下图像：

![The Rust Logo](images/rust-logo-blk.svg)

## 扩展

mdBook 提供了一些超出标准 CommonMark 规范的扩展。

### 删除线

文本可以通过在文本周围包裹一个或两个波浪线来在中间显示一条水平线：

```text
An example of ~~strikethrough text~~.
```

此示例将渲染为：

> An example of ~~strikethrough text~~.

这遵循了 [GitHub 删除线扩展][strikethrough]。

### 脚注

脚注会在文本中生成一个小的编号链接，点击后会将读者带到该脚注内容的底部。脚注标签的写法类似于链接引用，带有前导的 ^ 符号。脚注文本的写法类似于链接引用定义，文本跟随标签。示例：

```text
This is an example of a footnote[^note].

[^note]: This text is the contents of the footnote, which will be rendered
    towards the bottom.
```

此示例将渲染为：

> This is an example of a footnote[^note].
>
> [^note]: This text is the contents of the footnote, which will be rendered
>     towards the bottom.

脚注会根据它们写入的顺序自动编号。

### 表格

可以使用管道和破折号来绘制表格的行和列。这些将被翻译为匹配形状的 HTML 表格。示例：

```text
| Header1 | Header2 |
|---------|---------|
| abc     | def     |
```

此示例将渲染类似于以下内容：

| Header1 | Header2 |
|---------|---------|
| abc     | def     |

更多细节请参阅 [GitHub 表格扩展][tables] 的规范。

### 任务列表

任务列表可以作为已完成项目清单使用。示例：

```md
- [x] Complete task
- [ ] Incomplete task
```

这将渲染为：

> - [x] Complete task
> - [ ] Incomplete task

更多细节请参阅 [任务列表扩展] 的规范。

### 智能标点

一些 ASCII 标点序列将自动转换为华丽的 Unicode 字符：

| ASCII sequence | Unicode |
|----------------|---------|
| `--`           | –       |
| `---`          | —       |
| `...`          | …       |
| `"`            | “ 或 ”，取决于上下文 |
| `'`            | ‘ 或 ’，取决于上下文 |

所以，无需手动输入这些 Unicode 字符！

此功能默认启用。
要禁用它，请参阅 [`output.html.smart-punctuation`] 配置选项。

[strikethrough]: https://github.github.com/gfm/#strikethrough-extension-
[tables]: https://github.com/pulldown-cmark/pulldown-cmark/blob/master/pulldown-cmark/specs/definition_lists.txt
[任务列表扩展]: https://github.com/pulldown-cmark/pulldown-cmark/blob/master/pulldown-cmark/specs/tasklist.txt
[`output.html.smart-punctuation`]: configuration/renderers.md#html-renderer-options

### 标题属性

标题属性可以用来定义标题的 ID 和类。例如：

```md
# Example heading {#example-heading .example-class}
```

这将生成一个具有 ID `example-heading` 和类 `example-class` 的标题。

更多信息可以在 [标题属性规范页](https://github.com/raphlinus/pulldown-cmark/blob/master/pulldown-cmark/specs/heading_attrs.txt) 中找到。

### 定义列表

定义列表可以用来定义术语。术语单独列出，后面跟着一个或多个定义。每个定义必须以 `:` 开头（后面可以有 0-2 个空格）。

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

term A
  : This is a definition of term A. Text
    can span multiple lines.

term B
  : This is a definition of term B.
  : This has more than one definition.

术语可以像标题一样点击，浏览器的 URL 将指向该术语。

更多信息请参阅 [定义列表规范](https://github.com/pulldown-cmark/pulldown-cmark/blob/HEAD/pulldown-cmark/specs/definition_lists.txt)。请参阅 [维基百科指南](https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style/Glossaries#General_guidelines_for_writing_glossaries) 了解编写术语表的一般指南。

此功能默认启用。
要禁用它，请参阅 [`output.html.definition-lists`] 配置选项。

[`output.html.definition-lists`]: configuration/renderers.md#html-renderer-options

### 提示

提要是用于突出显示重要信息的特殊类型的通知块。它是通过在块引用中使用特殊标记来实现的。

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

这将渲染为：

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

此功能默认启用。
要禁用它，请参阅 [`output.html.admonitions`] 配置选项。

[`output.html.admonitions`]: configuration/renderers.md#html-renderer-options

## 放大功能

章节内容中的所有图像都具有“放大”功能：你可以点击它来放大，再次点击则缩小。你也可以使用键盘聚焦图像，并按空格键来放大或缩小。
