# SUMMARY.md

摘要文件用于让 mdBook 知道应包含哪些章节、它们应按什么顺序出现、层级结构如何，以及源文件位于何处。没有此文件，就不会生成书籍。

此 Markdown 文件必须命名为 `SUMMARY.md`。它的格式非常严格，并且必须遵循以下列出的结构，以便易于解析。以下未指定的任何元素，无论是格式还是文本，很可能最多被忽略，或者在尝试构建书籍时可能导致错误。

### 结构

1. ***标题*** - 虽然可选，但常见做法是以标题开头，通常使用 <code
   class="language-markdown"># Summary</code>。不过解析器会忽略这一点，因此可以省略。
   ```markdown
   # Summary
   ```

1. ***前缀章节*** - 在主要的编号章节之前，可以添加不会被编号的前缀章节。这对于前言、引言等很有用。不过，存在一些约束：前缀章节不能嵌套；它们都应位于根层级。一旦添加了编号章节，就不能再添加前缀章节。
   ```markdown
   [A Prefix Chapter](relative/path/to/markdown.md)

   - [First Chapter](relative/path/to/markdown2.md)
   ```

1. ***部分标题*** -
   一级标题可用作随后编号章节的标题。这可用于在逻辑上分隔书的不同部分。
   标题渲染为不可点击文本。
   标题是可选的，编号章节可以按需要拆分为任意数量的部分。
   部分标题必须是 h1 标题（一个 `#`），其他标题层级会被忽略。
   ```markdown
   # My Part Title

   - [First Chapter](relative/path/to/markdown.md)
   ```

1. ***编号章节*** - 编号章节概述书的主要内容，并且可以嵌套，从而形成良好的层级结构
   （章节、子章节等）。
   ```markdown
   # Title of Part

   - [First Chapter](relative/path/to/markdown.md)
   - [Second Chapter](relative/path/to/markdown2.md)
      - [Sub Chapter](relative/path/to/markdown3.md)

   # Title of Another Part

   - [Another Chapter](relative/path/to/markdown4.md)
   ```
   编号章节可以用 `-` 或 `*` 表示（不要混用分隔符）。 
   
1. ***后缀章节*** - 与前缀章节类似，后缀章节不编号，但位于编号章节之后。
   ```markdown
   - [Last Chapter](relative/path/to/markdown.md)

   [Title of Suffix Chapter](relative/path/to/markdown2.md)
   ```

1. ***草稿章节*** - 草稿章节是没有文件因而没有内容的章节。
   草稿章节的目的是标示将来仍要编写的章节。
   或者，当仍在规划书的结构、频繁调整书的结构时，可用于避免创建文件。
   在 HTML 渲染器中，草稿章节会在目录中渲染为禁用链接，正如你在左侧目录中看到的下一章。
   草稿章节的书写方式与普通章节相同，但不写文件路径。
   ```markdown
   - [Draft Chapter]()
   ```

1. ***分隔符*** - 分隔符可以添加在任何其他元素之前、之间或之后。它们会在生成的目录中形成一条由 HTML 渲染出的行。分隔符是一行仅包含连字符且至少有三个连字符的行：`---`。
   ```markdown
   # My Part Title
   
   [A Prefix Chapter](relative/path/to/markdown.md)

   ---

   - [First Chapter](relative/path/to/markdown2.md)
   ```
  

### 示例

下面是本指南 `SUMMARY.md` 的 Markdown 源文件，以及渲染到左侧的目录。

```markdown
{{#include ../SUMMARY.md}}
```
