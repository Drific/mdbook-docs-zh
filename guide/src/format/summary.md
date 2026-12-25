# SUMMARY.md

摘要文件被 mdBook 用来知道包含哪些章节，这些章节应该以什么顺序出现，它们的层级结构是怎样的，以及源文件的位置在哪里。没有这个文件，就没有书籍。

这个 Markdown 文件必须命名为 `SUMMARY.md`。它的格式要求非常严格，必须按照下面的结构进行编排，以便于解析。任何未在下面指定的元素，无论是格式还是文本内容，最有可能被忽略，或者在尝试构建书籍时导致错误。

### Structure

1. ***标题*** - 虽然可选，但通常以标题开始是常见做法，一般为 <code
   class="language-markdown"># Summary</code>。不过解析器会忽略这个标题，也可以省略。

1. ***前置章节*** - 在主编号章节之前，可以添加前置章节，这些章节不会被编号。这对于前言、引言等非常有用。不过，有一些限制。前置章节不能嵌套；它们都应该在根级别。而且，一旦添加了编号章节，就不能再添加前置章节。
   ```markdown
   [A Prefix Chapter](relative/path/to/markdown.md)

   - [First Chapter](relative/path/to/markdown2.md)
   ```

1. ***章节标题*** -
   一级标题可以作为以下编号章节的标题。
   这可以用来逻辑性地分隔书籍的不同部分。
   标题会显示为不可点击的文本。
   章节标题是可选的，编号章节可以按需拆分成多个部分。
   章节标题必须是 h1 标题（一个 `#`），其他标题级别将被忽略。
   ```markdown
   # My Part Title

   - [First Chapter](relative/path/to/markdown.md)
   ```

1. ***带编号的章节*** - 带编号的章节概述了书籍的主要内容
   并且可以嵌套，从而形成一个良好的层次结构
   （章节、子章节等）。
   ```markdown
   # 一部分的标题

- [第一章](relative/path/to/markdown.md)
   - [第二章](relative/path/to/markdown2.md)
      - [子章节](relative/path/to/markdown3.md)

   # Title of Another Part

- [另一个章节](relative/path/to/markdown4.md)
   ```
   Numbered chapters can be denoted with either `-` or `*` (do not mix delimiters). 
   
1. ***Suffix Chapter*** - Like prefix chapters, suffix chapters are unnumbered, but they come after 
   numbered chapters.
   ```markdown
   - [上一章](relative/path/to/markdown.md)

[后缀章节标题](relative/path/to/markdown2.md)
   ```

1. ***草稿章节*** - 草稿章节是没有文件和内容的章节。
   草稿章节的目的是表示尚未撰写的未来章节。
   或者在仍在规划书籍结构时，为了避免在频繁修改书籍结构时创建文件。
   在HTML渲染器中，草稿章节会在目录中显示为禁用的链接，正如左侧目录中下一章所显示的那样。
   草稿章节的写法与普通章节相同，只是不写文件路径。
   ```markdown
   - [Draft Chapter]()
   ```

1. ***分隔符*** - 分隔符可以在任何其他元素之前、之间以及之后添加。它们会在构建的目录表中生成一个 HTML 渲染的分隔线。分隔符是一个仅包含连字符且至少有三个连字符的行：`---`。
   ```markdown
   # 我的章节标题
   
   [一个前缀章节](relative/path/to/markdown.md)

   ---

   - [First Chapter](relative/path/to/markdown2.md)
   ```
  

### Example

以下是本指南的`SUMMARY.md`的Markdown源代码，以及渲染后的目录表。

```markdown
{{#include ../SUMMARY.md}}
```
