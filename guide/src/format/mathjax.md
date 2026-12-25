# MathJax支持

mdBook 可以通过[MathJax](https://www.mathjax.org/)支持可选的数学公式。

要启用 MathJax，请在 `book.toml` 文件的 `output.html` 部分添加 `mathjax-support` 关键字。

```toml
[output.html]
mathjax-support = true
```

>**注意：** MathJax 通常使用的分隔符目前还不支持。您目前无法使用 `$$ ... $$` 分隔符，并且需要额外的一个反斜杠使 `\(...\)` 分隔符生效。希望这个限制能尽快解除。

>**注意：** 当你在 MathJax 块中使用双反斜杠（例如在命令如 `\begin{cases} \frac 1 2 \\ \frac 3 4 \end{cases}` 中）时，你需要添加_两个额外的_反斜杠（例如，`\begin{cases} \frac 1 2 \\\\ \frac 3 4 \end{cases}`）。

### 内联公式
内联公式由 `\\(` 和 `\\)` 限定。例如，要渲染以下内联公式 \\( \int x dx = \frac{x^2}{2} + C \\)，你需要编写如下内容：
```
\\( \int x dx = \frac{x^2}{2} + C \\)
```

### 块级公式
块级公式通过 `\\[` 和 `\\]` 进行分隔。要渲染以下公式

\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]

你会写：

```bash
\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]
```