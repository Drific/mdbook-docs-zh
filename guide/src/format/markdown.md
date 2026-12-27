# Markdown

mdBook 的 [解析器](https://github.com/raphlinus/pulldown-cmark) 遵循 [CommonMark](https://commonmark.org/) 规范，并包含一些扩展，如下所述。
您可以快速浏览 [教程](https://commonmark.org/help/tutorial/)，
或 [尝试](https://spec.commonmark.org/dingus/) 实时使用 CommonMark。本文档不涵盖 Markdown 的完整概述，但以下是一些基本内容的高层次概述。更深入的体验，请查看
[Markdown 指南](https://www.markdownguide.org)。

## 文本和段落

文本的渲染相对可预测：

```markdown
Here is a line of text.

This is a new line.
```

看起来就像您期望的那样：

这里是一行文本。

这是一行新文本。

## 标题

标题使用 `#` 符号，应单独放在一行中。更多 `#` 表示更小的标题：

```markdown
### 一个标题

一些文本。

#### 一个更小的标题

更多文本。
```

### 一个标题

一些文本。

#### 一个更小的标题

更多文本。

## 列表

列表可以是无序的或有序的。有序列表会自动排序：

```markdown
* 牛奶
* 鸡蛋
* 黄油

1. 胡萝卜
1. 芹菜
1. 萝卜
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
使用 [mdBook](https://github.com/rust-lang/mdBook)。

阅读 [mdBook](mdbook.md)。

现在有一个 [mdBook 链接]，不像上面的链接，不是内联的。

一个裸 URL: <https://www.rust-lang.org>。

[mdBook 链接]: https://github.com/rust-lang/mdBook
```

使用 [mdBook](https://github.com/rust-lang/mdBook)。

阅读 [mdBook](mdbook.md)。

现在有一个 [mdBook 链接]，不像上面的链接，不是内联的。

一个裸 URL: <https://www.rust-lang.org>。

[mdBook 链接]: https://github.com/rust-lang/mdBook

---

相对链接以 `.md` 结尾的会被转换为 `.html` 扩展名。
建议尽可能使用 `.md` 链接。
这在不在 mdBook 外查看 Markdown 文件时很有用，例如在 GitHub 或 GitLab 中，它们会自动渲染 Markdown。

链接到 `README.md` 的会被转换为 `index.html`。
这是因为一些服务（如 GitHub）会自动渲染 README 文件，但 Web 服务器通常期望根文件名为 `index.html`。

您可以使用 `#` 片段链接到单独的标题。
例如，`mdbook.md#text-and-paragraphs` 会链接到上面的 [文本和段落](#text-and-paragraphs) 部分。
ID 是通过将标题转换为小写并将空格替换为破折号创建的。
您可以点击任何标题并查看浏览器中的 URL 以查看片段的样子。

## 图像

包含图像的方式与 _链接_ 部分中所述类似。以下 Markdown
包括在与该文件同一目录下的 `images` 目录中的 Rust 标志 SVG 图像：

```markdown
![The Rust Logo](images/rust-logo-blk.svg)
```

构建时会生成以下 HTML：

```html
<p><img src="images/rust-logo-blk.svg" alt="The Rust Logo" /></p>
```

当然，会显示如下图像：

![The Rust Logo](images/rust-logo-blk.svg)

## 扩展

mdBook 有几个超出标准 CommonMark 规范的扩展。

### 删除线

通过在文本周围包裹一个或两个波浪线字符，可以将文本渲染成带有水平删除线的形式：

```text
这是一个 ~~删除线文本~~ 的例子。
```

此示例将渲染为：

> 这是一个 ~~删除线文本~~ 的例子。

这遵循 [GitHub 删除线扩展][strikethrough]。

### 脚注

脚注会生成一个小的编号链接，点击该链接会将读者带到脚注文本在项目底部的位置。脚注标签的写法类似于链接引用，前面有 ^ 符号。脚注文本的写法类似于链接引用定义，标签后面的文本即为内容。示例：

```text
这是一个脚注[^note]的例子。

[^note]: 这是脚注的内容，会在底部渲染出来。
```

此示例将渲染为：

> 这是一个脚注[^note]的例子。
>
> [^note]: 这是脚注的内容，会在底部渲染出来。

脚注会根据写入的顺序自动编号。

### 表格

可以使用竖线和破折号绘制表格的行和列，这些会被转换为 HTML 表格以匹配形状。示例：

```text
| 头1 | 头2 |
|-----|-----|
| abc | def |
```

此示例将渲染为：

| 头1 | 头2 |
|-----|-----|
| abc | def |

请参阅 [GitHub 表格扩展][tables] 的规范，了解更多确切支持的语法。

### 任务列表

任务列表可以作为已完成事项的清单使用。示例：

```md
- [x] 完成任务
- [ ] 未完成任务
```

这将渲染为：

> - [x] 完成任务
> - [ ] 未完成任务

请参阅 [任务列表扩展] 规范，了解更多详情。

### 智能标点

某些 ASCII 标点序列会自动转换为智能标点：

```text
这是“智能标点”的例子。
```

此示例将渲染为：

这是“智能标点”的例子。

### 标题属性

标题可以有自定义的 HTML ID 和类。这可以让您在更改标题文本时保留相同的 ID，还可以让您向标题添加多个类。

示例：

```md
# 示例标题 { #first .class1 .class2 }
```

这会生成一个含有 `Example heading` 内容、ID `first` 和类 `class1` 和 `class2` 的一级标题。注意属性应该用空格分隔。

更多信息请参阅 [标题属性规范页面](https://github.com/raphlinus/pulldown-cmark/blob/master/pulldown-cmark/specs/heading_attrs.txt)。

### 定义列表

定义列表可用于如词典条目等用途。词典条目单独列出，后跟一个或多个定义。每个定义必须以 `:` 开头（0-2 个空格后）。

示例：

```md
术语 A
  : 这是术语 A 的定义。文本可以跨越多行。

术语 B
  : 这是术语 B 的定义。
  : 这有一个以上的定义。
```

这将渲染为：

术语 A
  : 这是术语 A 的定义。文本可以跨越多行。

术语 B
  : 这是术语 B 的定义。
  : 这有一个以上的定义。

术语和标题一样可以点击，点击会将浏览器的 URL 指向该术语。

更多信息请参阅 [定义列表规范](https://github.com/pulldown-cmark/pulldown-cmark/blob/HEAD/pulldown-cmark/specs/definition_lists.txt) 和 [维基百科词典编写指南](https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style/Glossaries#General_guidelines_for_writing_glossaries)。

此功能默认启用。
要禁用，请参阅 [配置选项](configuration/renderers.md#html-renderer-options)。

### 提示

提示是一种用于高亮重要信息的特殊类型的通知块。它写成一个带特殊标签的引用块。

```md
> [!NOTE]
> 通用信息或附加上下文。

> [!TIP]
> 有用的建议或最佳实践。

> [!IMPORTANT]
> 不可错过的关键信息。

> [!WARNING]
> 突出潜在风险的关键信息。

> [!CAUTION]
> 需要谨慎处理的潜在问题的信息。
```

这将渲染为：

> [!NOTE]
> 通用信息或附加上下文。

> [!TIP]
> 有用的建议或最佳实践。

> [!IMPORTANT]
> 不可错过的关键信息。

> [!WARNING]
> 突出潜在风险的关键信息。

> [!CAUTION]
> 需要谨慎处理的潜在问题的信息。

此功能默认启用。
要禁用，请参阅 [配置选项](configuration/renderers.md#html-renderer-options)。

## 放大

章节中的所有图片都有一个“放大”功能：点击它可以变大，再次点击可以变回原尺寸。您还可以使用键盘聚焦图片，并按下空格键来放大和缩小。
