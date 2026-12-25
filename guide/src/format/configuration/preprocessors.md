# 配置预处理器

预处理器是可以在渲染器接收原始 Markdown 源之前对其进行修改的扩展。

以下预处理器是内置的，并且默认包含：

- `links`: 扩展 `{{ #playground }}`、`{{ #include }}` 和 `{{ #rustdoc_include }}` 模板助手，
  在章节中包含文件的内容。
  详见 [包含文件]。
- `index`: 将所有名为 `README.md` 的章节文件转换为 `index.md`。也就是说，
  所有的 `README.md` 文件将被渲染为渲染后的书中对应目录下的 `index.html` 文件。

内置的预处理器可以通过配置选项[`build.use-default-preprocessors`]禁用。

社区开发了多个预处理器。
请参阅[Third Party Plugins] wiki页面以获取可用预处理器的列表。

有关如何创建新预处理器的信息，请参阅[Preprocessors for Developers]章节。

[包含文件]: ../mdbook.md#包含文件
[`build.use-default-preprocessors`]: general.md#build选项
[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[开发者预处理器]: ../../for_developers/preprocessors.md

## 自定义预处理器配置

预处理器可以通过在 `book.toml` 中包含一个 `preprocessor` 表来添加，其中包含预处理器的名称。
例如，如果你有一个名为 `mdbook-example` 的预处理器，那么你可以这样包含它：

```toml
[预处理器示例]
```

使用此表，mdBook将执行`mdbook-example`预处理器。

此表可以包含特定于预处理器的额外键值对。
例如，如果我们的示例预处理器需要一些额外的配置选项：

```toml
[预处理器示例]
some-extra-feature = true
```

## 将预处理器依赖锁定到渲染器

您可以明确指定预处理器应该为某个渲染器运行，通过将两者绑定在一起。

```toml
[preprocessor.example]
renderers = ["html"]  # example preprocessor only runs with the HTML renderer
```

## 提供您自己的命令

默认情况下，当你在 `book.toml` 文件中添加一个 `[preprocessor.foo]` 表时，
`mdbook` 会尝试调用 `mdbook-foo` 可执行文件。如果你想使用不同的程序名称或传递命令行参数，可以通过添加 `command` 字段来覆盖此行为。

```toml
[preprocessor.random]
command = "python random.py"
```

### 可选预处理器

如果您启用了一个未安装的预处理器，默认行为是抛出错误。
可以通过将预处理器标记为可选来更改此行为：

```toml
[preprocessor.example]
可选 = true
```

这将错误级别降至警告。

## 要求一定的顺序

预处理器的运行顺序可以通过 `before` 和 `after` 字段来控制。
例如，假设你希望你的 `linenos` 预处理器处理可能已被 `{{#include}}` 包含的行；那么你希望它在内置的 `links` 预处理器之后运行，你可以使用 `before` 或 `after` 字段来要求这一点：

```toml
[preprocessor.linenos]
after = [ "links" ]
```

或

```toml
[预处理器链接]
before = [ "linenos" ]
```

同样，虽然冗余，也可以在同一配置文件中指定上述两项。

通过 `before` 和 `after` 指定具有相同优先级的预处理器将按名称排序。
任何无限循环都将被检测并产生错误。

## 只在链接错误时警告

默认情况下，如果 `links` 预处理器无法解析包含的文件（例如，目标文件缺失或包含层次太深，如递归包含），构建将会失败。
这可能会发生在像 `{{#include}}`、`{{#rustdoc_include}}` 或 `{{#playground}}` 这样的包含中，但不会发生在普通的 Markdown 链接中。

要仅记录这些错误并继续构建，忽略未解析的链接，请设置：

```toml
[预处理器链接]
链接错误警告 = true
```

参见[Including files]以获取更多详细信息。