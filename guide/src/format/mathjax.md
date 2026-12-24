# MathJax support

mdBook 通过 [MathJax](https://www.mathjax.org/) 提供对数学公式的可选支持。

要启用 MathJax，你需要在 `book.toml` 的 `output.html` 部分添加 `mathjax-support` 键。

```toml
[output.html]
mathjax-support = true
```

>**注意：** MathJax 通常使用的分隔符目前尚未支持。您目前不能使用 `$$ ... $$` 作为分隔符，`\[ ... \]` 分隔符需要一个额外的反斜杠才能正常工作。希望这项限制能尽快解除。

>**注意：** 当你在 MathJax 块中使用双反斜杠（例如在 `\begin{cases} \frac 1 2 \\ \frac 3 4 \end{cases}` 这样的命令中），你需要
> 添加 _两个额外_ 的反斜杠（例如：`\begin{cases} \frac 1 2 \\\\ \frac 3 4
> \end{cases}`）。

### 行内公式
行内公式由 `\\(` 和 `\\)` 包围。例如，要呈现以下行内公式 \\( \int x dx = \frac{x^2}`\\)` + C \\)，您需要编写如下内容：
```
\\( \int x dx = \frac{x^2}{2} + C \\)
```

### 块方程
块方程由 `\\[` 和 `\\]` 包围。要渲染以下
方程

$$ \mu = \frac{1}{N} \sum_{i=0} x_i $$


you would write:

```bash
\\[ \mu = \frac{1}{N} \sum_{i=0} x_i \\]
```
