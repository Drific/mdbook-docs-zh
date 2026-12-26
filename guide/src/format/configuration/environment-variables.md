# 环境变量

所有配置值都可以通过设置相应的环境变量在命令行中覆盖。由于许多操作系统限制环境变量只能包含字母数字字符或下划线 (`_`)，因此配置键需要以稍微不同的格式呈现，而不是正常的 `foo.bar.baz` 形式。

以 `MDBOOK_` 开头的变量用于配置。通过移除 `MDBOOK_` 前缀并将结果字符串转换为 `kebab-case` 来创建键。双下划线 (`__`) 分隔嵌套键，而单下划线 (`_`) 会被替换为破折号 (`-`)。

例如：

- `MDBOOK_book` -> `book`
- `MDBOOK_BOOK` -> `book`
- `MDBOOK_BOOK__TITLE` -> `book.title`
- `MDBOOK_BOOK__TEXT_DIRECTION` -> `book.text-direction`

因此，通过设置 `MDBOOK_BOOK__TITLE` 环境变量，您可以在不修改 `book.toml` 的情况下覆盖书籍的标题。

> **注意：** 为了方便设置更复杂的配置项，环境变量的值首先会被解析为 JSON，如果解析失败则会回退到字符串。

这意味着，如果您希望覆盖所有书籍元数据，您可以在构建书籍时使用类似以下方法：

```shell
$ export MDBOOK_BOOK='{"title": "My Awesome Book", "authors": ["Michael-F-Bryan"]}'
$ mdbook build
```

在 `mdbook` 从脚本或 CI 调用的情况下，这可能在构建之前更新 `book.toml` 时非常有用。
