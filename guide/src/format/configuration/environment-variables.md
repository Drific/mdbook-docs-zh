# Environment variables

所有配置值都可以通过设置相应的环境变量从命令行覆盖。由于许多操作系统限制环境变量只能包含字母数字字符或`_`，因此配置键需要以与正常`foo.bar.baz`形式略有不同的方式格式化。

以 `MDBOOK_` 开头的变量用于配置。键是通过去除 `MDBOOK_` 前缀并将结果字符串转换为 `kebab-case` 来创建的。双下划线 (`__`) 用于分隔嵌套键，而单个下划线 (`_`) 会被替换为连字符 (`-`)。

For example:

- `MDBOOK_book` -> `book`
- `MDBOOK_BOOK` -> `book`
- `MDBOOK_BOOK__TITLE` -> `book.title`
- `MDBOOK_BOOK__TEXT_DIRECTION` -> `book.text-direction`

因此，通过设置 `MDBOOK_BOOK__TITLE` 环境变量，您可以覆盖书籍的标题，而无需修改您的 `book.toml`。

> **注意：** 为了便于设置更复杂的配置项，环境变量的值首先会被解析为 JSON，如果解析失败则回退为字符串。
>
> 这意味着，如果你愿意，可以在构建书籍时用类似以下的方式覆盖所有书籍元数据：
>
> ```shell
> $ export MDBOOK_BOOK='{"title": "My Awesome Book", "authors": ["Michael-F-Bryan"]}'
> $ mdbook build
> ```

后一种情况可能在 `mdbook` 从脚本或 CI 调用时很有用，此时在构建之前有时无法更新 `book.toml`。