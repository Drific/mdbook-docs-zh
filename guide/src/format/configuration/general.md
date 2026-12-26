# 通用配置

您可以在***book.toml***文件中配置您的书的参数。

这是一个***book.toml***文件的示例：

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

请注意，配置文件中指定的任何相对路径都将始终相对于包含配置文件的书籍根目录来解析。

### 通用元数据

这是关于您的书的基本信息。

- **title:** 书的标题
- **authors:** 书的作者
- **description:** 书的描述，作为元信息添加到html `<head>` 中的每个页面。
- **src:** 默认情况下，源目录位于根文件夹下的 `src` 目录中。但您可以通过配置文件中的 `src` 键来更改它。
- **language:** 书的主要语言，用于 `<html lang="en">` 作为语言属性，例如。这也用于确定书中的文本方向（RTL，LTR）。
- **text-direction:** 书中的文本方向：从左到右（LTR）或从右到左（RTL）。可能的值：`ltr`，`rtl`。未指定时，文本方向将根据书的 `language` 属性推断。
- **logo:** 导航栏顶部显示的徽标路径，相对于 `<book_root>/<src>/`。

**book.toml**

```toml
[book]
title = "示例书籍"
authors = ["John Doe", "Jane Doe"]
description = "示例书籍涵盖了示例内容。"
src = "my-src"  # 源文件将位于 `root/my-src` 而不是 `root/src`
language = "en"
text-direction = "ltr"
logo = "static/logo.svg"  # 徽标位于 `root/my-src/static/logo.svg`
```

### Rust 选项

与运行测试和游乐场集成相关的 Rust 语言选项。

```toml
[rust]
edition = "2015"   # 默认的代码块版本
```

- **edition**: 默认用于代码片段的 Rust 版本。默认是 `"2015"`。可以通过 `edition2015`，`edition2018`，`edition2021` 或 `edition2024` 注释来控制单独的代码块，例如：

  ~~~text
  ```rust,edition2015
  // 这仅在 2015 中有效。
  let try = true;
  ```
  ~~~

### 构建选项

这控制您的书的构建过程。

```toml
[build]
build-dir = "book"                # 输出放置的目录
create-missing = true             # 是否创建缺失的页面
use-default-preprocessors = true  # 使用默认的预处理器
extra-watch-dirs = []             # 用于触发构建的目录列表
ignore = []                       # 构建时忽略的模式
```

- **build-dir:** 放置渲染后的书的目录。默认情况下，这是书的根目录下的 `book/` 目录。  
  可以通过 `--dest-dir` CLI 选项来覆盖它。
- **create-missing:** 默认情况下，`SUMMARY.md` 中指定的任何缺失文件将在构建书时创建（即 `create-missing = true`）。如果这是 `false`，则构建过程将在任何文件不存在时退出错误。
- **use-default-preprocessors:** 通过将此选项设置为 `false` 禁用默认的预处理器（`links` 和 `index`）。

  如果您在配置表中声明了相同的预处理器或其他预处理器，则它们将运行。

  - 为了清晰起见，没有预处理器配置时，默认的 `links` 和 `index` 将运行。
  - 设置 `use-default-preprocessors = false` 将禁用这些默认的预处理器。
  - 添加 `[preprocessor.links]`，例如，将确保，无论 `use-default-preprocessors` 如何，`links` 将运行。
- **extra-watch-dirs**: 在 `watch` 和 `serve` 命令中监视的路径列表。这些目录下的文件变化将触发重新构建。如果您的书依赖于 `src` 目录之外的文件，这很有用。
- **ignore**: 构建时忽略从源目录复制到书籍输出目录的文件的模式列表。所有模式都将解释为在 `[book]` 配置中指定的源目录（默认为 `src/`）之后的模式。`mdbook` 将在模式无效时恐慌。
