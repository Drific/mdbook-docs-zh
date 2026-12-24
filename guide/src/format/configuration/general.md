# General configuration

你可以在 ***book.toml*** 文件中配置书籍的参数。

以下是一个 ***book.toml*** 文件的示例：

```toml
[book]
title = "示例书籍"
authors = ["John Doe"]
description = "这本示例书籍涵盖了示例。"

[rust]
edition = "2018"

[构建]
构建目录 = "my-example-book"
创建缺失目录 = false

[preprocessor.index]

[preprocessor.links]

[output.html]
additional-css = ["custom.css"]

[output.html.search]
limit-results = 15
```

## 支持的配置选项

需要注意的是，**任何**在配置中指定的相对路径都会相对于书籍根目录（即配置文件所在的位置）进行解析。

### General metadata

这是关于您书籍的一般信息。

- **title:** 书籍的标题
- **authors:** 书籍的作者
- **description:** 书籍的描述，作为每页 html `<head>` 中的元信息
- **src:** 默认情况下，源目录位于根文件夹下直接命名的 `src` 文件夹中。但可以通过配置文件中的 `src` 键进行配置。
- **language:** 书籍的主要语言，用作语言属性 `<html lang="en">`，例如。这也用于在书籍中推导文本的方向（RTL，LTR）。
- **text-direction:** 书籍中文本的方向：从左到右（LTR）或从右到左（RTL）。可能的值：`ltr`, `rtl`。
  如果未指定，文本方向将根据书籍的 `language` 属性推导。
- **logo:** 显示在导航栏顶部的徽标路径，相对于 `<book_root>/<src>/`。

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

### Rust options

Rust语言与运行测试和playground集成相关的选项

```toml
[rust]
edition = "2015"   # the default edition for code blocks
```

- **版本**：代码片段默认使用的 Rust 版本。默认值为 `"2015"`。单个代码块可以通过 `edition2015`、`edition2018`、`edition2021` 或 `edition2024` 注解进行控制，例如：/no_think

  ~~~text
  ```rust,edition2015
  // This only works in 2015.
  let try = true;
  ```
  ~~~

### Build options

这控制着你书的构建过程。

```toml
[build]
build-dir = "book"                # the directory where the output is placed
create-missing = true             # whether or not to create missing pages
use-default-preprocessors = true  # use the default preprocessors
extra-watch-dirs = []             # directories to watch for triggering builds
ignore = []                       # globs to ignore when building
```

- **build-dir:** 生成的书籍将放置的目录。默认情况下，这是书籍根目录下的 `book/`。
  可以通过 `--dest-dir` CLI 选项覆盖此设置。
- **create-missing:** 默认情况下，如果 `SUMMARY.md` 中指定了缺失的文件，构建书籍时（即 `create-missing = true`）会自动创建这些文件。如果设置为 `false`，则构建过程会在遇到任何缺失文件时退出并报错。
- **use-default-preprocessors:** 通过将此选项设置为 `false` 来禁用默认预处理器（`links` 和 `index`）。

如果你有相同的，和/或通过配置表声明的其他预处理器，它们将运行代替。

- 为了清晰起见，不进行预处理器配置时，默认的 `links` 和
    `index` 将会运行。
  - 设置 `use-default-preprocessors = false` 将会禁用这些
    默认预处理器的运行。
  - 添加 `[preprocessor.links]`，例如，将确保无论
    `use-default-preprocessors` 是否启用，`links` 都会运行。
- **extra-watch-dirs**：一个路径列表，用于指定在
  `watch` 和 `serve` 命令中要监视的目录。这些目录下的文件更改将触发重新构建。如果你的书依赖于其 `src` 目录之外的文件，这会很有用。
- **ignore**：一个忽略模式列表，用于在从源目录复制文件到书的输出目录时忽略这些模式。所有模式将在预处理前加上
  `[book]` 配置中指定的源目录（默认为 `src/`）。如果模式无效，`mdbook` 将会 panic。