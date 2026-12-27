# 配置预处理器

预处理器是可以在渲染器处理之前修改原始 Markdown 源代码的扩展。

以下内置预处理器默认启用：

- `links`: 在章节中扩展 `{{ #playground }}`、`{{ #include }}` 和 `{{ #rustdoc_include }}` 模板助手，以包含文件的内容。
  详见[包含文件]。
- `index`: 将所有名为 `README.md` 的章节文件转换为 `index.md`。也就是说，所有 `README.md` 文件会被渲染为书中的索引文件 `index.html`。

内置预处理器可以通过 `build.use-default-preprocessors` 配置选项禁用。

社区开发了多个预处理器。
查看[第三方插件] wiki 页面了解可用的预处理器列表。

有关如何创建新预处理器的信息，请参阅[开发人员预处理器]章节。

[包含文件]: ../mdbook.md#including-files
[`build.use-default-preprocessors`]: general.md#build-options
[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins
[开发人员预处理器]: ../../for_developers/preprocessors.md

## 自定义预处理器配置

可以通过在 `book.toml` 中包含 `preprocessor` 表来添加预处理器，表中包含预处理器的名称。
例如，如果你有一个名为 `mdbook-example` 的预处理器，可以这样包含它：

```toml
[preprocessor.example]
```

有了这个表，mdBook 将执行 `mdbook-example` 预处理器。

此表可以包含特定于预处理器的键值对。
例如，假设我们的示例预处理器需要一些额外的配置选项：

```toml
[preprocessor.example]
some-extra-feature = true
```

## 锁定预处理器依赖于渲染器

可以通过绑定预处理器和渲染器来明确指定预处理器应在哪个渲染器运行。

```toml
[preprocessor.example]
renderers = ["html"]  # 示例预处理器仅与 HTML 渲染器一起运行
```

## 提供自己的命令

默认情况下，当你在 `book.toml` 文件中添加 `[preprocessor.foo]` 表时，mdBook 将尝试调用 `mdbook-foo` 可执行文件。如果你希望使用不同的程序名称或传递命令行参数，可以通过添加 `command` 字段来覆盖此行为。

```toml
[preprocessor.random]
command = "python random.py"
```

### 可选预处理器

如果启用未安装的预处理器，默认行为是抛出错误。
可以通过将预处理器标记为可选来更改此行为：

```toml
[preprocessor.example]
optional = true
```

这将把错误降级为警告。

## 要求特定顺序

预处理器的运行顺序可以通过 `before` 和 `after` 字段来控制。
例如，如果你想让你的 `linenos` 预处理器处理 `{{#include}}` 可能包含的行，然后希望它在内置的 `links` 预处理器之后运行，可以使用 `before` 或 `after` 字段进行指定：

```toml
[preprocessor.linenos]
after = [ "links" ]
```

或

```toml
[preprocessor.links]
before = [ "linenos" ]
```

也可以在同一个配置文件中同时指定以上两者，但这是多余的。
具有相同优先级指定的预处理器按名称排序。
任何无限循环都会被检测并引发错误。

## 只在链接错误时警告

默认情况下，如果 `links` 预处理器无法解析包含的文件（例如目标文件丢失或包含层次过深），构建将失败。
这可能发生在如 `{{#include}}`、`{{#rustdoc_include}}` 或 `{{#playground}}` 的包含中，但不会发生在普通的 Markdown 链接中。

要只记录这些错误并继续构建而忽略未解析的链接，请设置：

```toml
[preprocessor.links]
warn-on-link-error = true
```

详情请参阅[包含文件]。
