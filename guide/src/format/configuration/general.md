# 通用配置

你可以在 ***book.toml*** 文件中配置你的书籍参数。

以下是一个 ***book.toml*** 文件可能的样子：

```toml
[book]
title = "Example book"
authors = ["John Doe"]
description = "The example book covers examples."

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

需要注意的是，配置文件中指定的**任何**相对路径都将始终相对于配置文件所在的书籍根目录进行解析。

### 通用元数据

这是关于你的书籍的一般信息。

- **title:** 书籍标题
- **authors:** 书籍的作者
- **description:** 书籍描述，会作为元信息添加到每个页面的 HTML `<head>` 中
- **src:** 默认情况下，源目录位于根目录下的名为 `src` 的目录中。但你可以通过配置文件中的 `src` 键进行配置。
- **language:** 书籍的主要语言，例如用于 `<html lang="en">` 这样的语言属性。该值还用于推导书籍内的文本方向（RTL、LTR）。
- **text-direction**: 书籍中的文本方向：从左到右（LTR）或从右到左（RTL）。可能值：`ltr`、`rtl`。如果未指定，则根据书籍的 `language` 属性推导文本方向。
- **logo:** 在导航栏顶部显示的图片的路径，相对于 `<book_root>/<src>/`。

**book.toml**

```toml
[book]
title = "Example book"
authors = ["John Doe", "Jane Doe"]
description = "The example book covers examples."
src = "my-src"  # the source files will be found in `root/my-src` instead of `root/src`
language = "en"
text-direction = "ltr"
logo = "static/logo.svg"  # logo lives at `root/my-src/static/logo.svg`
```

### Rust 选项

与运行测试和代码实验场集成相关的 Rust 语言选项。

```toml
[rust]
edition = "2015"   # the default edition for code blocks
```

- **edition**: 代码片段默认使用的 Rust 版次。默认为 `"2015"`。可以通过 `edition2015`、`edition2018`、`edition2021` 或 `edition2024` 标注来控制单个代码块，例如：

  ~~~text
  ```rust,edition2015
  // This only works in 2015.
  let try = true;
  ```
  ~~~

### 构建选项

用于控制你的书籍的构建过程。

```toml
[build]
build-dir = "book"                # the directory where the output is placed
create-missing = true             # whether or not to create missing pages
use-default-preprocessors = true  # use the default preprocessors
extra-watch-dirs = []             # directories to watch for triggering builds
ignore = []                       # globs to ignore when building
```

- **build-dir:** 用于放置渲染后的书籍的目录。默认情况下，这是书籍根目录中的 `book/`。可以使用 `--dest-dir` 命令行选项覆盖。
- **create-missing:** 默认情况下，`SUMMARY.md` 中指定的任何缺失文件都会在构建书籍时创建（即 `create-missing = true`）。如果设置为 `false`，则当有文件不存在时，构建过程会退出并报错。
- **use-default-preprocessors:** 将该选项设置为 `false`，即可禁用默认预处理器（`links` 和 `index`）。

  如果你通过各自的配置表声明了相同和/或其他预处理器，则会改为运行这些预处理器。

  - 为了便于理解，在没有预处理器配置的情况下，默认会运行 `links` 和 `index`。
  - 设置 `use-default-preprocessors = false` 会禁用这些默认预处理器的运行。
  - 例如，添加 `[preprocessor.links]` 会确保，无论 `use-default-preprocessors` 如何设置，`links` 都会运行。
- **extra-watch-dirs**: 一组路径，在 `watch` 和 `serve` 命令中会监视这些目录。这些目录下的文件发生变化时将触发重新构建。如果你的书籍依赖于其 `src` 目录之外的文件，这会很有用。
- **ignore**: 一组通配符模式，在将文件从源目录复制到书籍输出目录时会被忽略。所有通配符模式都会在拼接上 `[book]` 配置中指定的源目录（默认 `src/`）之后，再被解释。如果某个通配符模式无效，`mdbook` 会引发致命错误。
