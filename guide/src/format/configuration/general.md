# 通用配置

您可以在***book.toml***文件中配置书籍的参数。

以下是一个 ***book.toml*** 文件的示例：

```toml
[book]
title = "示例书籍"
authors = ["John Doe"]
description = "示例书籍涵盖了各种示例。"
```

[rust]
edition = "2018"

[构建]
构建目录 = "my-example-book"
创建缺失的 = false

[预处理器索引]

[预处理器链接]

[output.html]
additional-css = ["custom.css"]

[output.html.search]
limit-results = 15
```

## 支持的配置选项

需要注意的是，配置中指定的**任何**相对路径都将始终相对于配置文件所在的书籍根目录进行解析。

### 通用元数据

这是关于你的书的一般信息。

- **title:** 书的标题
- **authors:** 书的作者
- **description:** 书的描述，这会作为元信息添加到每个页面的 html `<head>` 部分
- **src:** 默认情况下，源目录位于根目录下的 `src` 目录中。但是可以通过配置文件中的 `src` 键进行配置。
- **language:** 书的主要语言，这会被用作 `<html lang="en">` 这样的语言属性。这也是用于确定书中文本方向（RTL, LTR）的依据。
- **text-direction**: 书中文本的方向：从左到右（LTR）或从右到左（RTL）。可能的值：`ltr`，`rtl`。
  当未指定时，文本方向将根据书的 `language` 属性来确定。
- **logo:** 导航栏顶部显示的徽标路径，相对于 `<book_root>/<src>/`。

**book.toml**

```toml
[book]
title = "示例书籍"
authors = ["John Doe", "Jane Doe"]
description = "示例书籍涵盖了示例内容。"
src = "my-src"  # 源文件位于 `root/my-src` 目录下
language = "zh"
text-direction = "ltr"
logo = "static/logo.svg"  # logo 位于 `root/my-src/static/logo.svg`
```

### Rust选项

与运行测试和播放器集成相关的 Rust 语言选项。

```toml
[rust]
edition = "2015"   # 默认的代码块版本
```

- **edition**: 默认使用的 Rust 版本，默认值为 `"2015"`。可以通过 `edition2015`、`edition2018`、`edition2021` 或 `edition2024` 注解来单独控制每个代码块，例如：

~~~text
  ```rust,edition2015
  // 这只在2015版中有效。
  let try = true;
  ```
  ~~~

### 构建选项

这控制了你的书的构建过程。

```toml
[build]
build-dir = "book"                # 输出放置的目录
create-missing = true             # 是否创建缺失的页面
use-default-preprocessors = true  # 使用默认的预处理器
extra-watch-dirs = []             # 触发构建时需要监视的目录
ignore = []                       # 构建时忽略的通配符
```

- **build-dir:** 渲染书籍的目标目录。默认情况下，这是书籍根目录下的 `book/` 目录。
  可以通过 `--dest-dir` 命令行选项来覆盖此设置。
- **create-missing:** 默认情况下，如果 `SUMMARY.md` 中指定了任何缺失的文件，则在构建书籍时会创建这些文件（即 `create-missing = true`）。如果设置为 `false`，则构建过程在任何文件不存在时将退出并返回错误。
- **use-default-preprocessors:** 通过将此选项设置为 `false` 来禁用默认的预处理器（即 `links` 和 `index`）。

如果你有相同或其他预处理器通过它们的配置表声明，它们将被执行。

- 为了清晰，如果没有预处理器配置，默认的 `links` 和
    `index` 将会运行。
  - 设置 `use-default-preprocessors = false` 将会禁用这些
    默认预处理器的运行。
  - 添加 `[preprocessor.links]`，例如，将会确保，无论
    `use-default-preprocessors` 的值如何，`links` 将会运行。
- **extra-watch-dirs**: 一个路径列表，这些路径下的目录将在
  `watch` 和 `serve` 命令中被监视。这些目录下的文件更改将会触发重新构建。如果你的书籍依赖于 `src` 目录之外的文件，这会很有用。
- **ignore**: 一个 glob 列表，在从源目录复制文件到书籍输出目录时会被忽略。所有的 glob 在解释时都会在 `[book]` 配置中指定的源目录路径（默认为 `src/`）之前进行前缀处理。
  `mdbook` 在遇到无效的 glob 时会触发错误。