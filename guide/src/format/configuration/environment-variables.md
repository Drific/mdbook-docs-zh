# 环境变量

所有配置值都可以通过设置相应的环境变量在命令行中覆盖。因为许多操作系统限制环境变量只能包含字母数字字符或 `_`，所以配置键需要以稍微不同的形式来格式化，不同于正常的 `foo.bar.baz` 格式。

以 `MDBOOK_` 开头的变量用于配置。通过移除 `MDBOOK_` 前缀并将结果字符串转换为 `kebab-case` 来创建键。双下划线 (`__`) 用于分隔嵌套键，而单个下划线 (`_`) 会被替换为短横线 (`-`)。

例如：

- `MDBOOK_book` -> `book`
- `MDBOOK_BOOK` -> `book`
- `MDBOOK_BOOK__TITLE` -> `book.title`
- `MDBOOK_BOOK__TEXT_DIRECTION` -> `book.text-direction`

因此，通过设置 `MDBOOK_BOOK__TITLE` 环境变量，您可以在不修改 `book.toml` 的情况下覆盖书籍的标题。

> **注意：** 为了便于设置更复杂的配置项，环境变量的值首先被解析为 JSON，如果解析失败，则回退为字符串。
>
> 这意味着，如果您愿意，您可以用类似以下方式在构建书籍时覆盖所有书籍元数据：
>
> ```shell
> $ export MDBOOK_BOOK='{"title": "我的超赞书籍", "authors": ["Michael-F-Bryan"]}'
> $ mdbook build
> ```

在 `mdbook` 从脚本或 CI 调用时，您可能无法在构建前更新 `book.toml`，在这种情况下后者可能会很有用。
