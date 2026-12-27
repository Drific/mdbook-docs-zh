# MathJax 支持

mdBook 可选支持通过[MathJax](https://www.mathjax.org/)显示数学方程。

要启用 MathJax 支持，需要在 `book.toml` 文件中的 `output.html` 部分添加 `mathjax-support` 键并设置为 `true`。

```toml
[output.html]
mathjax-support = true
```

>**注意:** MathJax 通常使用的分隔符尚未支持。目前不能使用 `$$ ... $$` 分隔符，而 `\[ ... \]` 分隔符需要额外的反斜杠才能工作。希望这一限制很快会被取消。

>**注意:** 当你在 MathJax 块中使用双反斜杠（例如在 `\begin{cases} \frac 1 2 \\ \frac 3 4 \end{cases}` 命令中）时，需要添加 _两个额外的_ 反斜杠（例如 `\begin{cases} \frac 1 2 \\\\ \frac 3 4 \end{cases}`）。

### 行内方程
行内方程使用 `\\(` 和 `\\)` 分隔。例如，要显示以下行内方程 \\( \int x dx = \frac{x^2}{2} + C \\)，你需要写：

```
\\( \int x dx = \frac{x^2}{2} + C \\)
```

### 块方程
块方程使用 `\\[` 和 `\\]` 分隔。要显示以下方程

\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]

你需要写：

```bash
\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]
```
