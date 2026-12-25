# 环境变量

所有配置值都可以通过设置相应的环境变量从命令行覆盖。由于许多操作系统限制环境变量只能包含字母数字字符或 `_`，配置键需要以与正常 `foo.bar.baz` 形式稍有不同的格式进行设置。

以 `MDBOOK_` 开头的变量用于配置。键名通过去掉 `MDBOOK_` 前缀并将剩余字符串转换为 `kebab-case` 来创建。双下划线 (`__`) 用于分隔嵌套键，而单下划线 (`_`) 则被替换为破折号 (`-`)。

例如：

- `MDBOOK_book` -> `书`
- `MDBOOK_BOOK` -> `书`
- `MDBOOK_BOOK__TITLE` -> `书.title`
- `MDBOOK_BOOK__TEXT_DIRECTION` -> `书.text-direction`

通过设置 `MDBOOK_BOOK__TITLE` 环境变量，您可以覆盖书籍的标题而无需修改您的 `book.toml` 文件。

> **注意:** 为了方便设置更复杂的配置项，环境变量的值首先被解析为 JSON，如果解析失败则退回到字符串。

> 这意味着，如果您希望这样做，您可以在构建书籍时用类似以下方式覆盖所有书籍元数据：

> ```shell
> $ export MDBOOK_BOOK='{"title": "我的超棒书籍", "authors": ["Michael-F-Bryan"]}'
> $ mdbook build
> ```

在从脚本或 CI 调用 `mdbook` 的情况下，后一种情况可能很有用，因为在构建之前有时无法更新 `book.toml`。