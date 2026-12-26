# MathJax 支持

mdBook 可选支持通过[MathJax](https://www.mathjax.org/)渲染数学公式。

要启用 MathJax 支持，您需要在 `book.toml` 文件的 `output.html` 部分添加 `mathjax-support` 键。

```toml
[output.html]
mathjax-support = true
```

>**注意:** MathJax 通常使用的分隔符目前还不支持。您不能使用 `$$ ... $$` 作为分隔符，并且 `\(...\)` 分隔符需要额外的一个反斜杠才能工作。希望这个限制很快会被解除。

>**注意:** 当在 MathJax 块中使用双反斜杠（例如在命令 `\begin{cases} \frac 1 2 \\ \frac 3 4 \end{cases}` 中）时，您需要添加 _两个额外的_ 反斜杠（例如，`\begin{cases} \frac 1 2 \\\\ \frac 3 4 \end{cases}`）。

### 行内公式
行内公式使用 `\\(` 和 `\\)` 分隔。例如，要渲染以下行内公式 `\\( \int x dx = \frac{x^2}{2} + C \\)`，您可以写成：
```
\\( \int x dx = \frac{x^2}{2} + C \\)
```

### 块公式
块公式使用 `\\[` 和 `\\]` 分隔。要渲染以下公式

\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]

您可以写成：

```bash
\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]
```
