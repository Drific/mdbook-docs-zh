# 配置预处理器

预处理器是扩展，可在原始 Markdown 源代码发送到渲染器之前对其进行修改。

以下预处理器为内置预处理器，并默认包含：

- `links`：展开章节中的 `{{ #playground }}`、`{{ #include }}` 和 `{{ #rustdoc_include }}` handlebars 辅助程序，以包含文件内容。
  有关更多，请参阅 [包含文件]。
- `index`：将所有名为 `README.md` 的章节文件转换为 `index.md`。也就是说，在已渲染的书中，所有 `README.md` 都会渲染为索引文件 `index.html`。

可以使用 [`build.use-default-preprocessors`] 配置选项禁用内置预处理器。

社区已经开发了多个预处理器。
有关可用预处理器的列表，请参阅 [第三方插件] wiki 页面。

有关如何创建新预处理器的信息，请参阅 [面向开发者的预处理器] 章节。

[包含文件]: ../mdbook.md#including-files
[`build.use-default-preprocessors`]: general.md#build-options
[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[面向开发者的预处理器]: ../../for_developers/preprocessors.md

## 自定义预处理器配置

可以通过在 `book.toml` 中添加带有预处理器名称的 `preprocessor` 表来添加预处理器。
例如，如果你有一个名为 `mdbook-example` 的预处理器，则可以这样包含它：

```toml
[preprocessor.example]
```

有了此表，mdBook 将执行 `mdbook-example` 预处理器。

此表可以包含该预处理器特有的其他键值对。
例如，如果我们的示例预处理器需要一些额外的配置选项：

```toml
[preprocessor.example]
some-extra-feature = true
```

## 将预处理器依赖项锁定到渲染器

你可以通过将两者绑定在一起，显式指定预处理器应为哪个渲染器运行。

```toml
[preprocessor.example]
renderers = ["html"]  # example preprocessor only runs with the HTML renderer
```

## 提供你自己的命令

默认情况下，当你在 `book.toml` 文件中添加 `[preprocessor.foo]` 表时，
`mdbook` 会尝试调用 `mdbook-foo` 可执行文件。如果你想使用不同的程序名称或传入命令行参数，
可以通过添加 `command` 字段来覆盖此行为。

```toml
[preprocessor.random]
command = "python random.py"
```

### 可选预处理器

如果你启用了未安装的预处理器，默认行为是抛出错误。
可以通过将预处理器标记为可选来更改此行为：

```toml
[preprocessor.example]
optional = true
```

这会将错误降级为警告。

## 要求特定顺序

预处理器的运行顺序可以通过 `before` 和 `after` 字段控制。
例如，假设你希望你的 `linenos` 预处理器处理可能已被 `{{#include}}` 包含的行；那么你希望它在内置 `links` 预处理器之后运行，你可以使用 `before` 或 `after` 字段来要求这一点：

```toml
[preprocessor.linenos]
after = [ "links" ]
```

或

```toml
[preprocessor.links]
before = [ "linenos" ]
```

在同一配置文件中同时指定以上两者也是可行的，尽管是冗余的。

通过 `before` 和 `after` 指定了相同优先级的预处理器将按名称排序。
任何无限循环都会被检测到并产生错误。

## 仅对链接错误发出警告

默认情况下，如果 `links` 预处理器无法解析被包含的文件，构建就会失败，例如目标文件缺失或包含嵌套过深（例如递归包含）。
这可能发生在 `{{#include}}`、`{{#rustdoc_include}}` 或 `{{#playground}}` 这样的包含中，但不会发生在普通的 Markdown 链接中。

要仅记录这些错误并继续构建，同时保留未解析的链接，请设置：

```toml
[preprocessor.links]
warn-on-link-error = true
```

有关更多详细信息，请参阅 [包含文件]。
