# MathJax 支持

mdBook 可选支持通过[MathJax](https://www.mathjax.org/)实现数学方程。

要启用 MathJax，请在 `book.toml` 文件的 `output.html` 部分添加 `mathjax-support` 键。

```toml
[output.html]
mathjax-support = true
```

>**注意：** MathJax 通常使用的分隔符尚未支持。当前无法使用 `$$ ... $$` 作为分隔符，且 `\[ ... \]` 分隔符需要额外的一个反斜杠才能使用。希望这项限制能尽快解除。

>**注意：** 当你在 MathJax 块中使用双反斜杠（例如在 `\begin{cases} \frac 1 2 \\ \frac 3 4 \end{cases}` 命令中）时，你需要添加 _两个额外的_ 反斜杠（例如，`\begin{cases} \frac 1 2 \\\\ \frac 3 4 \end{cases}`）。

### 行内方程
行内方程通过 `\\(` 和 `\\)` 分隔。例如，要显示以下行内方程 \\( \int x dx = \frac{x^2}{2} + C \\)，你应编写如下代码：
```
\\( \int x dx = \frac{x^2}{2} + C \\)
```

### 块级方程
块级方程通过 `\\[` 和 `\\]` 分隔。要显示以下方程

\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]

你应编写如下代码：

```bash
\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]
```
