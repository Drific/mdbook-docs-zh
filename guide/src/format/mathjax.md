# MathJax 支持

mdBook 通过 [MathJax](https://www.mathjax.org/) 提供对数学公式的可选支持。

要启用 MathJax，你需要在 `book.toml` 的 `output.html` 部分下添加 `mathjax-support` 键。

```toml
[output.html]
mathjax-support = true
```

>**注意：** MathJax 通常使用的定界符尚未支持。你目前无法将 `$$ ... $$` 用作定界符，并且 `\[ ... \]` 定界符需要额外的反斜杠才能工作。希望这一限制很快会被解除。

>**注意：** 当你在 MathJax 块中使用双反斜杠时（例如在 `\begin{cases} \frac 1 2 \\ \frac 3 4 \end{cases}` 这样的命令中），你需要添加 _两个额外的_ 反斜杠（例如，`\begin{cases} \frac 1 2 \\\\ \frac 3 4 \end{cases}`）。


### 内联公式
内联公式由 `\\(` 和 `\\)` 分隔。因此，例如，要渲染以下内联公式 \\( \int x dx = \frac{x^2}{2} + C \\)，你需要写成如下形式：
```
\\( \int x dx = \frac{x^2}{2} + C \\)
```

### 块级公式
块级公式由 `\\[` 和 `\\]` 分隔。要渲染以下公式

\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]


你需要写成：

```bash
\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]
```
