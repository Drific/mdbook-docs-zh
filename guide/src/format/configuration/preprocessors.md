# Configuring Preprocessors

预处理器是可以在原始 Markdown 源代码发送到渲染器之前对其进行修改的扩展。

以下预处理器已内置并默认包含：

- `links`：展开章节中的 `{{ #playground }}`、`{{ #include }}` 和 `{{ #rustdoc_include }}` handlebars 辅助功能，以包含文件内容。更多信息请参见 [包含文件]。
- `index`：将所有名为 `README.md` 的章节文件转换为 `index.md`。也就是说，所有 `README.md` 都会被渲染到生成的书籍中的索引文件 `index.html` 中。

内置的预处理器可以通过 [build.use-default-preprocessors] 配置选项禁用。

社区已经开发了几个预处理器。
请查看 [第三方插件] 的维基页面以获取可用预处理器的列表。

关于如何创建一个新的预处理器的信息，请参阅第[预处理器开发人员]章。

[包含文件]: ../mdbook.md#including-files
[build.use-default-preprocessors]: general.md#build-options
[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[预处理器开发人员]: ../../for_developers/preprocessors.md

## 自定义预处理器配置

预处理器可以通过在 `book.toml` 中包含一个名为预处理器的 `preprocessor` 表来添加。  
例如，如果你有一个名为 `mdbook-example` 的预处理器，那么你可以通过以下方式包含它：

```toml
[preprocessor.example]
```

通过这个表格，mdBook 将执行 `mdbook-example` 预处理器。

这个表可以包含额外的键值对，这些键值对是特定于预处理器的。  
例如，如果我们的示例预处理器需要一些额外的配置选项：

```toml
[preprocessor.example]
some-extra-feature = true
```

## 锁定预处理器依赖到渲染器

你可以通过将预处理器与渲染器绑定在一起，显式指定某个预处理器应为渲染器运行。

```toml
[preprocessor.example]
renderers = ["html"]  # example preprocessor only runs with the HTML renderer
```

## Provide your own command

默认情况下，当你在 `book.toml` 文件中添加一个 `[preprocessor.foo]` 表格时，
`mdbook` 会尝试调用 `mdbook-foo` 可执行文件。如果你想使用不同的程序名称或传递命令行参数，可以通过添加 `command` 字段来覆盖这一行为。

```toml
[preprocessor.random]
command = "python random.py"
```

### Optional preprocessors

如果启用了未安装的预处理器，默认行为是抛出错误。  
此行为可以通过将预处理器标记为可选来更改：/no_think

```toml
[preprocessor.example]
optional = true
```

这将错误降级为警告。

## Require a certain order

预处理器的运行顺序可以通过 `before` 和 `after` 字段进行控制。
例如，假设你希望你的 `linenos` 预处理器处理可能已经被 `{{#include}}` 处理过的行；那么你希望它在内置的 `links` 预处理器之后运行，你可以使用 `before` 或 `after` 字段来实现这一点：

```toml
[preprocessor.linenos]
after = [ "links" ]
```

or

```toml
[preprocessor.links]
before = [ "linenos" ]
```

在同一个配置文件中指定上述两种方式也是可能的，尽管是冗余的。

具有相同优先级的预处理器通过 `before` 和 `after` 指定时，将按名称排序。
任何无限循环都会被检测并产生错误。

## Only warn on link errors

默认情况下，如果 `links` 预处理器无法解析包含的文件，构建将失败，例如目标文件缺失或包含嵌套过深（例如递归包含）。
这可能发生在像 `{{#include}}`、`{{#rustdoc_include}}` 或 `{{#playground}}` 这样的包含中，但不会发生在普通的 Markdown 链接中。

要仅记录这些错误并继续构建未解析的链接，请设置：/no_think

```toml
[preprocessor.links]
warn-on-link-error = true
```

See [包含文件] for more details.
