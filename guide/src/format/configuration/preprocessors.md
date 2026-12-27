# 配置预处理器

预处理器是扩展，可以在渲染器接收之前修改原始 Markdown 源代码。

以下预处理器是内建的，并默认包含：

- `links`: 扩展章节中的 `{{ #playground }}`、`{{ #include }}` 和 `{{ #rustdoc_include }}` 模板助手，以包含文件的内容。
  有关更多内容，请参见[包含文件]。
- `index`: 将所有命名为 `README.md` 的章节文件转换为 `index.md`。也就是说，所有 `README.md` 将被渲染为渲染书籍中的 `index.html` 文件。

可以通过设置配置选项 `build.use-default-preprocessors` 禁用内建预处理器。

社区开发了几个预处理器。
请参阅[第三方插件] wiki 页面以获取可用预处理器列表。

有关如何创建新预处理器的信息，请参见[开发人员的预处理器]章节。

[包含文件]: ../mdbook.md#including-files
[`build.use-default-preprocessors`]: general.md#build-options
[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[开发人员的预处理器]: ../../for_developers/preprocessors.md

## 自定义预处理器配置

预处理器可以通过在 `book.toml` 中添加一个 `preprocessor` 表，并指定预处理器的名称来添加。
例如，如果您有一个名为 `mdbook-example` 的预处理器，则可以使用以下方法包含它：

```toml
[preprocessor.example]
```

通过此表，mdBook 将执行 `mdbook-example` 预处理器。

该表可以包括预处理器特有的键值对。
例如，如果我们的示例预处理器需要一些额外的配置选项：

```toml
[preprocessor.example]
some-extra-feature = true
```

## 锁定预处理器依赖于渲染器

您可以明确指定预处理器应该与特定渲染器一起运行。

```toml
[preprocessor.example]
renderers = ["html"]  # 示例预处理器仅在 HTML 渲染器下运行
```

## 提供您自己的命令

默认情况下，当您在 `book.toml` 文件中添加 `[preprocessor.foo]` 表时，`mdbook` 将尝试调用 `mdbook-foo` 可执行文件。如果您想使用不同的程序名称或传递命令行参数，可以通过添加 `command` 字段来覆盖此行为。

```toml
[preprocessor.random]
command = "python random.py"
```

### 可选预处理器

如果您启用了一个未安装的预处理器，默认行为是抛出错误。
可以通过将预处理器标记为可选来更改此行为：

```toml
[preprocessor.example]
optional = true
```

这将把错误降级为警告。

## 要求特定顺序

可以使用 `before` 和 `after` 字段控制预处理器运行的顺序。
例如，假设您希望您的 `linenos` 预处理器处理可能已被 `{{#include}}` 包含的行；然后您希望它在内建的 `links` 预处理器之后运行，您可以使用 `before` 或 `after` 字段来强制执行：

```toml
[preprocessor.linenos]
after = [ "links" ]
```

或

```toml
[preprocessor.links]
before = [ "linenos" ]
```

也可以同时在同一配置文件中指定以上两者，但这会导致重复。
具有相同优先级的预处理器（通过 `before` 和 `after` 指定）将按名称排序。
任何无限循环将被检测并引发错误。

## 只在链接错误时发出警告

默认情况下，如果 `links` 预处理器无法解析包含的文件（例如，目标文件丢失或包含层次过深），构建将失败。
这可能发生在 `{{#include}}`、`{{#rustdoc_include}}` 或 `{{#playground}}` 包含中，但不会发生在普通的 Markdown 链接中。

要仅记录这些错误并继续构建未解析的链接，设置：

```toml
[preprocessor.links]
warn-on-link-error = true
```

更多详情，请参见[包含文件]。
