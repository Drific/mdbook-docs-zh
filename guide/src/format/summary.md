# SUMMARY.md

摘要文件由 mdBook 使用，以确定要包含哪些章节、章节的顺序、层次结构以及源文件的位置。没有这个文件，就无法生成书籍。

此 Markdown 文件必须命名为 `SUMMARY.md`。其格式非常严格，必须遵循以下结构，以便于解析。任何未在下面指定的元素（无论是格式还是文本），可能会被忽略，或者在尝试构建书籍时可能会导致错误。

### 结构

1. ***标题*** - 尽管是可选的，但通常会在文件开头加上一个标题，通常为 <code class="language-markdown"># Summary</code>。不过，解析器会忽略这个标题，因此可以省略。
   ```markdown
   # Summary
   ```

1. ***前缀章节*** - 在主要编号章节之前，可以添加前缀章节，这些章节不会编号。这在编写序言、介绍等部分时非常有用。不过，前缀章节有一些约束：前缀章节不能嵌套，所有前缀章节都应位于根级别；一旦添加了编号章节，就不能再添加前缀章节。
   ```markdown
   [一个前缀章节](relative/path/to/markdown.md)

   - [第一章](relative/path/to/markdown2.md)
   ```

1. ***部分标题*** -
   一级标题可以作为后续编号章节的标题。这可以用于逻辑上分离书籍的不同部分。部分标题是可选的，编号章节可以分为任意多的部分。部分标题必须是 h1 标题（一个 `#`），其他级别的标题会被忽略。
   ```markdown
   # 我的部分标题

   - [第一章](relative/path/to/markdown.md)
   ```

1. ***编号章节*** - 编号章节是书籍的主要内容，并且可以嵌套，形成层次结构（章节、子章节等）。
   ```markdown
   # 部分标题

   - [第一章](relative/path/to/markdown.md)
   - [第二章](relative/path/to/markdown2.md)
      - [子章节](relative/path/to/markdown3.md)

   # 另一部分标题

   - [另一章](relative/path/to/markdown4.md)
   ```
   编号章节可以用 `-` 或 `*` 表示（不要混用分隔符）。

1. ***后缀章节*** - 和前缀章节类似，后缀章节是未编号的，但它们出现在编号章节之后。
   ```markdown
   - [最后一章](relative/path/to/markdown.md)

   [后缀章节标题](relative/path/to/markdown2.md)
   ```

1. ***草稿章节*** - 草稿章节是没有文件和内容的章节。草稿章节的目的是标示尚未编写的内容。或者，在书籍结构尚未确定时，避免创建文件。草稿章节在 HTML 渲染器中会显示为禁用的链接，在目录中显示为不可点击的链接。草稿章节的编写方式与普通章节相同，但不需要写文件路径。
   ```markdown
   - [草稿章节]()
   ```

1. ***分隔符*** - 分隔符可以在任何其他元素之前、之间或之后添加。它们会在生成的目录中生成一条 HTML 格式的线。分隔符是一行仅包含至少三个连字符的线：`---`。
   ```markdown
   # 我的部分标题
   
   [一个前缀章节](relative/path/to/markdown.md)

   ---

   - [第一章](relative/path/to/markdown2.md)
   ```

### 示例

以下是此指南的 `SUMMARY.md` 文件的 Markdown 源代码，右侧显示了生成的目录。

```markdown
{{#include ../SUMMARY.md}}
```
