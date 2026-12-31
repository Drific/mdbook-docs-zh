# 环境变量

所有配置值都可以通过命令行设置对应的环境变量来覆盖。由于许多操作系统限制环境变量只能包含字母、数字或 `_`，配置键的格式需要与常见的 `foo.bar.baz` 形式略有不同。

以 `MDBOOK_` 开头的变量用于配置。键通过将移除 `MDBOOK_` 前缀后得到的字符串转换为 `kebab-case` 来创建。双下划线（`__`）分隔嵌套键，而单个下划线（`_`）会被替换为短横线（`-`）。

例如：

- `MDBOOK_book` -> `book`
- `MDBOOK_BOOK` -> `book`
- `MDBOOK_BOOK__TITLE` -> `book.title`
- `MDBOOK_BOOK__TEXT_DIRECTION` -> `book.text-direction`

因此，通过设置 `MDBOOK_BOOK__TITLE` 环境变量，您可以覆盖书的标题，而无需修改您的 `book.toml`。

> **注意：** 为了方便设置更复杂的配置项，环境变量的值会先解析为 JSON，如果解析失败，则回退为字符串。
>
> 这意味着，如果您愿意，可以在构建书时使用如下内容覆盖所有书籍元数据
>
> ```shell
> $ export MDBOOK_BOOK='{"title": "My Awesome Book", "authors": ["Michael-F-Bryan"]}'
> $ mdbook build
> ```

后者在 `mdbook` 从脚本或 CI 中调用、有时无法在构建前更新 `book.toml` 的情况下可能很有用。
