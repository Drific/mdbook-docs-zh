# 通用配置

您可以在 ***book.toml*** 文件中配置您的书的参数。

以下是一个 ***book.toml*** 文件的示例：

```toml
[book]
title = "示例书籍"
authors = ["John Doe"]
description = "示例书籍涵盖了示例内容。"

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

需要注意的是，配置文件中指定的任何相对路径始终相对于配置文件所在的书籍根目录。

### 通用元数据

这些是关于您书籍的一般信息。

- **title:** 书籍的标题
- **authors:** 书籍的作者
- **description:** 书籍的描述，该描述将作为元信息添加到每个页面的 html `<head>` 中
- **src:** 默认情况下，源目录位于根文件夹下的 `src` 目录中。但可以通过配置文件中的 `src` 键进行配置。
- **language:** 书籍的主要语言，用于作为 `<html lang="en">` 语言属性。这还用于确定书籍中的文本方向（RTL，LTR）。
- **text-direction:** 书籍中的文本方向：左对齐（LTR）或右对齐（RTL）。可能值：`ltr`，`rtl`。未指定时，文本方向将根据书籍的 `language` 属性确定。
- **logo:** 导航栏顶部显示的徽标的路径，相对于 `<book_root>/<src>/`。

**book.toml**

```toml
[book]
title = "示例书籍"
authors = ["John Doe", "Jane Doe"]
description = "示例书籍涵盖了示例内容。"
src = "my-src"  # 源文件位于 `root/my-src` 目录中
language = "en"
text-direction = "ltr"
logo = "static/logo.svg"  # 徽标位于 `root/my-src/static/logo.svg`
```

### Rust 选项

与运行测试和代码片段集成相关的 Rust 语言选项。

```toml
[rust]
edition = "2015"   # 代码片段的默认版本
```

- **edition**: 代码片段的默认 Rust 版本。默认值为 `"2015"`。可以通过 `edition2015`，`edition2018`，`edition2021` 或 `edition2024` 注解来控制个别代码块，例如：

  ~~~text
  ```rust,edition2015
  // 仅在 2015 版本中工作。
  let try = true;
  ```
  ~~~

### 构建选项

这控制书籍的构建过程。

```toml
[build]
build-dir = "book"                # 输出文件所在的目录
create-missing = true             # 是否创建缺失的页面
use-default-preprocessors = true  # 使用默认预处理器
extra-watch-dirs = []             # 监视触发构建的目录
ignore = []                       # 构建时忽略的模式
```

- **build-dir:** 构建完成后放置渲染书籍的目录。默认情况下，这是书籍根目录中的 `book/` 目录。
  可以通过 `--dest-dir` 命令行选项覆盖此设置。
- **create-missing:** 默认情况下，如果在 `SUMMARY.md` 中指定的任何缺失文件在构建书籍时将被创建（即 `create-missing = true`）。如果设置为 `false`，则构建过程将在任何文件不存在时退出。
- **use-default-preprocessors:** 通过将此选项设置为 `false` 禁用默认预处理器（如 `links` 和 `index`）。

  如果您在配置表中声明了相同的预处理器，它们将运行。

  - 为了清晰起见，没有预处理器配置时，将运行默认的 `links` 和 `index`。
  - 设置 `use-default-preprocessors = false` 将禁用默认预处理器的运行。
  - 添加 `[preprocessor.links]` 等，将确保无论 `use-default-preprocessors` 如何，`links` 都将运行。
- **extra-watch-dirs**: 在 `watch` 和 `serve` 命令中监视的路径列表。这些目录下的文件更改将触发重新构建。如果书籍依赖于 `src` 目录之外的文件，则很有用。
- **ignore**: 在从源目录复制文件到书籍输出目录时忽略的模式列表。所有模式都将根据 `[book]` 配置中的源目录（默认为 `src/`）进行前缀处理。`mdbook` 将在模式无效时引发错误。
