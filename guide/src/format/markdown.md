# Markdown

mdBook 的 [解析器](https://github.com/raphlinus/pulldown-cmark) 遵循 [CommonMark](https://commonmark.org/) 规范，并包含一些扩展，如下所述。
您可以快速浏览 [教程](https://commonmark.org/help/tutorial/)，
或者 [尝试](https://spec.commonmark.org/dingus/) 实时使用 CommonMark。Markdown 的完整概述超出了本文档的范围，但以下是一个高层次的基本概述。如需深入了解，请参阅
[Markdown Guide](https://www.markdownguide.org)。

## 文本和段落

文本渲染相对可预测：

这里是一行文本。

这是新的一行。
```

将看起来像你预期的那样：

这里是一行文本。

这是一行新内容。

## 标题

标题使用`#`标记，并且应该单独占一行。更多的`#`表示更小的标题：

### 一个标题

一些文本。

#### 一个较小的标题

更多文本。
```

### 一个标题

一些文本。

#### 一个小一点的标题

更多文本。

## 列表

列表可以是无序的或有序的。有序列表会自动排序：

```markdown
* 牛奶
* 鸡蛋
* 黄油
```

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

链接到 URL 或本地文件非常简单：

使用 [mdBook](https://github.com/rust-lang/mdBook)。

阅读 [mdBook](mdbook.md)。

而现在有一个[mdBook链接]不是内联的，与上面的不同。

[id]: an_mdbook_link_that_is_not_inline_unlike_the_above.md "mdBook链接"

一个裸露的url: <https://www.rust-lang.org>

[一个 mdBook 链接]: https://github.com/rust-lang/mdBook
```

使用 [mdBook](https://github.com/rust-lang/mdBook)。

阅读 [mdBook](mdbook.md)。

而现在有一个[mdBook链接]并不内联，与上述不同。

[id]: an_mdbook_link "mdBook链接"

一个裸露的URL: <https://www.rust-lang.org>

[一个 mdBook 链接]: https://github.com/rust-lang/mdBook

相对链接以 `.md` 结尾的将被转换为 `.html` 扩展名。
建议尽可能使用 `.md` 链接。
这在不在 mdBook 外部查看 Markdown 文件时很有用，例如在 GitHub 或 GitLab 上，这些平台会自动渲染 Markdown。

链接到 `README.md` 的链接将被转换为 `index.html`。
这是因为一些服务（如 GitHub）会自动渲染 README 文件，但 Web 服务器通常期望根文件名为 `index.html`。

您可以使用 `#` 片段链接到单独的标题。
例如，`mdbook.md#text-and-paragraphs` 会链接到上面的 [文本和段落](#text-and-paragraphs) 部分。
ID 是通过将标题转换为小写并将空格替换为破折号来创建的。
您可以点击任何标题并查看浏览器中的 URL 以查看片段的样子。

## 图像

包含图片就像包含链接一样简单，如同上面的 _链接_ 部分所示。以下 Markdown 代码
包含了位于与该文件同级的 `images` 目录中的 Rust 标志 SVG 图像：

```markdown
![The Rust Logo](images/rust-logo-blk.svg)
```

构建时使用mdBook生成的HTML如下：

```html
<p><img src="images/rust-logo-blk.svg" alt="Rust 徽标" /></p>
```

当然会像下面这样显示图片：

![The Rust Logo](images/rust-logo-blk.svg)

## 扩展插件

mdBook 除了标准的 CommonMark 规范之外，还具有几个扩展。

### 删除线

文本可以通过在中间加上一条水平线来渲染，方法是用一个或两个波浪字符包围文本的每一侧：

```text
~~删除线文本~~的示例。
```

此示例将渲染为：

> 一个带~~删除线文本~~的例子。

这遵循了[GitHub 删除线扩展][strikethrough]。

### 脚注

脚注会在文本中生成一个小的带编号的链接，当读者点击该链接时会跳转到位于页面底部的脚注文本。脚注标签的写法类似于链接引用，前面带有一个插入符。脚注文本的写法类似于链接引用定义，文本跟随在标签之后。示例：

这是脚注的示例[^note].

[^note]: 这是脚注的内容，将会在页面底部显示。  
```

此示例将显示为：

> 这是一个脚注的例子[^note]。
>
> [^note]: 这是脚注的内容，将在页面底部显示。

脚注会根据脚注书写的顺序自动生成编号。

### 表格

表格可以使用管道和破折号来绘制行和列。这些将被转换为与形状匹配的 HTML 表格。示例：

```text
| 标题1 | 标题2 |
|-------|-------|
| abc   | def   |
```

这个示例将类似地显示为这个：

| 标题1 | 标题2 |
|-------|-------|
| abc   | def   |

参见[GitHub Tables扩展][tables]的规范，以获取支持的确切语法的详细信息。

### 任务列表

任务列表可以用来作为已完成项目的检查清单。
示例：

```md
- [x] 完成任务
- [ ] 未完成任务
```

这将渲染为：

> - [x] 完成任务
> - [ ] 未完成任务

参见[任务列表扩展]规范以获取更多详情。

[任务列表扩展]: specification-for-the-task-list-extension

### 智能标点符号

某些 ASCII 标点符号序列将自动转换为花式 Unicode 字符：

| ASCII 序列 | Unicode |
|----------------|---------|
| `--`           | –       |
| `---`          | —       |
| `...`          | …       |
| `"`            | “或” ，根据上下文 |
| `'`            | ‘或’ ，根据上下文 |

所以，不需要手动输入那些 Unicode 字符了！

此功能默认启用。
要禁用它，请参见[`output.html.smart-punctuation`]配置选项。

[删除线]: https://github.github.com/gfm/#strikethrough-extension-
[表格]: https://github.github.com/gfm/#tables-extension-
[任务列表扩展]: https://github.github.com/gfm/#task-list-items-extension-
[`output.html.smart-punctuation`]: configuration/renderers.md#html-renderer-options

### 标题属性

headings 可以有自定义的 HTML ID 和类。这使您可以在更改标题文本时保持相同的 ID，还可以在标题中添加多个类。

```md
# 示例标题 { #first .class1 .class2 }
```

这创建了一个级别为1的标题，内容为`示例标题`，ID为`first`，类为`class1`和`class2`。注意属性应该用空格分隔。

更多信息可以在 [heading attrs spec page](https://github.com/raphlinus/pulldown-cmark/blob/master/pulldown-cmark/specs/heading_attrs.txt) 找到。

### 定义列表

定义列表可以用于诸如词汇表条目之类的内容。术语单独占一行，后面跟有一个或多个定义。每个定义必须以 `:` 开始（后面可以有 0-2 个空格）。

示例:

```md
term A
  : 这是术语A的定义。文本
    可以跨多行。

term B
  : 这是 term B 的定义。
  : 它有不止一个定义。

这将渲染为：

term A
  : 这是 term A 的定义。文本可以跨多行。

term B
  : 这是 term B 的定义。
  : 它有不止一个定义。

术语是可以点击的，就像标题一样，点击后浏览器的 URL 会直接指向该术语。

参见[定义列表规范](https://github.com/pulldown-cmark/pulldown-cmark/blob/HEAD/pulldown-cmark/specs/definition_lists.txt)以获取有关语法细节的更多信息。参见[Wikipedia词典指南](https://en.wikipedia.org/wiki/Wikipedia:Manual_of_Style/Glossaries#General_guidelines_for_writing_glossaries)以获取编写词典的一些建议。

此功能默认启用。
要禁用它，请参见[`output.html.definition-lists`]配置选项。

[`输出.html.定义列表`]: configuration/renderers.md#html-renderer-options

### 警告事项

警示是一种特殊的提示或通知块，用于突出显示重要信息。它以带有特殊标签的第一行代码块引用的形式编写。

```md
> [!NOTE]
> 通用信息或额外 context。
```

> [!TIP]
> 一个有用的建议或最佳实践。

> [!IMPORTANT]
> 关键信息不容错过。

> [!WARNING]
> 关键信息，突出潜在风险。

> [!CAUTION]
> 潜在问题的警告信息。
```

这些将渲染为：

> [!NOTE]
> 通用信息或额外 context。

> [!TIP]
> 一个有用的建议或最佳实践。

> [!IMPORTANT]
> 关键信息，不应错过。

> [!WARNING]
> 关键信息，突出潜在风险。

> [!CAUTION]
> 关于需要谨慎对待的潜在问题的信息。

此功能默认启用。
要禁用它，请参见[`output.html.admonitions`]配置选项。

[`output.html.admonitions`]: configuration/renderers.md#html-render器选项

## 放大查看

所有章节内容中的图片都具有“放大”功能：你可以单击图片使其变大，再次单击使其缩小。你也可以使用键盘聚焦图片，并按下空格键进行放大和缩小。