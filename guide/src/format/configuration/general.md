# 通用配置

您可以在 ***book.toml*** 文件中配置书籍的参数。

这是一个 ***book.toml*** 文件的示例：

```toml
[book]
title = "示例书籍"
authors = ["John Doe"]
description = "示例书籍涵盖了各种示例。"

[rust]
edition = "2018"

[build]
build-dir = "my-example-book"
create-missing = false

[preprocessor.index]

[preprocessor.links]

[output.html]
additional-css = ["custom.css"]

[output.html.search]
limit-results = 15
```

## 支持的配置选项

请注意，配置文件中指定的任何相对路径都将始终相对于配置文件所在的书籍根目录。

### 通用元数据

这是关于您的书籍的一般信息。

- **title:** 书籍的标题
- **authors:** 书籍的作者
- **description:** 书籍的描述，作为 HTML `<head>` 中的元信息添加到每一页
- **src:** 默认情况下，源目录位于根文件夹下的 `src` 目录中。但您可以通过配置文件中的 `src` 键进行配置。
- **language:** 书籍的主要语言，用于作为 HTML `<html lang="en">` 的语言属性（例如）。这还用于确定书籍中的文本方向（RTL、LTR）。
- **text-direction:** 书籍中的文本方向：从左到右（LTR）或从右到左（RTL）。可能的值：`ltr`，`rtl`。如果不指定，则根据书籍的 `language` 属性推导文本方向。
- **logo:** 导航栏顶部显示的徽标的路径，相对于 `<book_root>/<src>/`。

**book.toml**

```toml
[book]
title = "示例书籍"
authors = ["John Doe", "Jane Doe"]
description = "示例书籍涵盖了各种示例。"
src = "my-src"  # 源文件位于 `root/my-src` 而不是 `root/src`
language = "en"
text-direction = "ltr"
logo = "static/logo.svg"  # 徽标位于 `root/my-src/static/logo.svg`
```

### Rust 选项

用于 Rust 语言的选项，与运行测试和在线编辑器集成相关。

```toml
[rust]
edition = "2015"   # 代码块的默认版本
```

- **edition:** 代码片段的默认 Rust 版本。默认值是 `"2015"`。可以通过 `edition2015`、`edition2018`、`edition2021` 或 `edition2024` 标注单独控制每个代码块，例如：

  ~~~text
  ```rust,edition2015
  // 这仅在 2015 版本中有效。
  let try = true;
  ```
  ~~~

### 构建选项

此选项控制书籍的构建过程。

```toml
[build]
build-dir = "book"                # 输出文件所在的目录，默认为 `book/`，在书籍的根目录下
create-missing = true             # 是否创建 `SUMMARY.md` 中指定的缺失文件
use-default-preprocessors = true  # 使用默认的预处理器
extra-watch-dirs = []             # 目录列表，用于触发构建的命令
ignore = []                       # 构建时忽略的模式
```

- **build-dir:** 输出书籍的目录。默认情况下，这位于书籍根目录下的 `book/` 目录中。可以通过 `--dest-dir` 命令行选项覆盖此设置。
- **create-missing:** 默认情况下，如果在 `SUMMARY.md` 中指定的文件缺失，构建过程会创建这些文件（即 `create-missing = true`）。如果设置为 `false`，则构建过程将在缺失文件时退出并报错。
- **use-default-preprocessors:** 将此选项设置为 `false` 可以禁用默认的预处理器（例如 `links` 和 `index`）。

  - 如果您有相同或其它预处理器通过配置表声明，它们将运行。
  - 无配置的情况下，默认的 `links` 和 `index` 预处理器将运行。
  - 设置 `use-default-preprocessors = false` 将禁用这些默认预处理器。
  - 添加 `[preprocessor.links]`，例如，将确保无论 `use-default-preprocessors` 如何，`links` 预处理器将运行。
- **extra-watch-dirs**: 在 `watch` 和 `serve` 命令中监视的路径列表。这些目录下的文件更改将触发重新构建。如果您书籍依赖于 `src` 目录之外的文件，这很有用。
- **ignore**: 在从源目录复制文件到书籍输出目录时忽略的模式列表。所有模式将在添加源目录（默认为 `src/`）后解释。如果模式无效，`mdbook` 将引发错误。
