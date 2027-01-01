# 配置渲染器

渲染器（也称为“后端”）负责生成书籍的输出内容。

以下后端是内置的：

* [`html`](#html-renderer-options) --- 此渲染器将书籍渲染为 HTML。
  如果 `book.toml` 中未定义其他 `[output]` 表，则默认启用此渲染器。
* [`markdown`](#markdown-renderer) --- 此渲染器在运行预处理程序后，将书籍输出为 markdown。
  此功能有助于调试预处理程序。

社区已经开发了几种后端。
参见[第三方插件] wiki 页面以获取可用后端列表。

有关如何创建新后端的信息，请参见[面向开发者的后端]章节。

[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins#backends
[面向开发者的后端]: ../../for_developers/backends.md

## 输出表

可以通过在 `book.toml` 中包含一个带有后端名称的 `output` 表来添加后端。
例如，如果你有一个名为 `mdbook-wordcount` 的后端，则可以这样包含它：

```toml
[output.wordcount]
```

有了此表，mdBook 将执行 `mdbook-wordcount` 后端。

此表可以包含特定于该后端的额外键值对。
例如，如果我们的示例后端需要一些额外的配置选项：

```toml
[output.wordcount]
ignores = ["Example Chapter"]
```

如果定义任何 `[output]` 表，则不会默认启用 `html` 后端。
如果想要继续运行 `html` 后端，则只需将其包含在 `book.toml` 文件中。
例如：

```toml
[book]
title = "My Awesome Book"

[output.wordcount]

[output.html]
```

如果包含多个 `output` 表，这将改变输出目录布局的行为。
如果只有一个后端，则它会直接将输出放在 `book` 目录中（参见 [`build.build-dir`] 以覆盖此位置）。
如果有多个后端，则每个后端会被放在 `book` 下面的单独目录中。
例如，上面的示例会具有 `book/html` 和 `book/wordcount` 目录。

[`build.build-dir`]: general.md#build-options

### 自定义后端命令

默认情况下，当你在 `book.toml` 文件中添加 `[output.foo]` 表时，
`mdbook` 会尝试调用 `mdbook-foo` 可执行文件。
如果你想使用不同的程序名称或传入命令行参数，
可以通过添加 `command` 字段来覆盖此行为。

```toml
[output.random]
command = "python random.py"
```

### 可选后端

如果启用了尚未安装的后端，默认行为是抛出错误。
可以通过将后端标记为可选来更改此行为：

```toml
[output.wordcount]
optional = true
```

这会将错误降级为警告。


## HTML 渲染器选项

HTML 渲染器具有许多选项，详见下文。
它们应在 `book.toml` 文件的 `[output.html]` 表中指定。

```toml
# Example book.toml file with all output options.
[book]
title = "Example book"
authors = ["John Doe", "Jane Doe"]
description = "The example book covers examples."

[output.html]
theme = "my-theme"
default-theme = "light"
preferred-dark-theme = "navy"
smart-punctuation = true
definition-lists = true
admonitions = true
mathjax-support = false
additional-css = ["custom.css", "custom2.css"]
additional-js = ["custom.js"]
preload-js = ["custom-preload.js"]
no-section-label = false
git-repository-url = "https://github.com/rust-lang/mdBook"
git-repository-icon = "fab-github"
edit-url-template = "https://github.com/rust-lang/mdBook/edit/main/guide/{path}"
site-url = "/example-book/"
cname = "myproject.rs"
input-404 = "not-found.md"
sidebar-header-nav = true
zoomable-images = true
```

以下配置选项可用：

- **theme:** mdBook 自带默认主题及所需的所有资源文件。
  但如果设置了此选项，mdBook 会使用指定文件夹中找到的文件有选择地覆盖主题文件。
- **default-theme:** 在“更改主题”下拉菜单中默认选择的内置主题。
  接受值为 `light`、`rust`、`coal`、`navy` 和 `ayu`。默认为 `light`。
- **preferred-dark-theme:** 当浏览器通过
  [`prefers-color-scheme`](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme)
  CSS 媒体查询请求网站的深色版本时使用的内置主题。接受值为 `light`、`rust`、`coal`、`navy` 和
  `ayu`。默认为 `navy`。
- **smart-punctuation:** 将引号转换为弯引号，`...` 转换为 `…`，`--` 转换为短破折号，`---` 转换为长破折号。
  参见[智能标点](../markdown.md#smart-punctuation)。
  默认为 `true`。
- **definition-lists:** 启用[定义列表](../markdown.md#definition-lists)。默认为 `true`。
- **admonitions:** 启用[提示块](../markdown.md#admonitions)。默认为 `true`。
- **mathjax-support:** 添加对 [MathJax](../mathjax.md) 的支持。默认为
  `false`。
- **additional-css:** 如果你需要在不覆盖整个样式的情况下略微更改书籍外观，
  可以指定一组将在默认样式表之后加载的样式表，以便精确地更改样式。
- **additional-js:** 如果你需要在不删除当前行为的情况下为书籍添加一些行为，
  可以指定一组将与默认 JavaScript 文件一起加载的 JavaScript 文件。
- **preload-js:** 如果你需要在 mdBook 的前端脚本之前加载一些 JavaScript 文件，
  可以指定一组 JavaScript 文件。这可用于注册额外的
  highlight.js 语言或 ACE 模式。
- **no-section-label:** mdBook 默认会在目录列中添加数字章节标签。
  例如，“1.”、“2.1”。将此选项设置为 true 会禁用
  这些标签。默认为 `false`。
- **git-repository-url:** 书籍的 Git 仓库 URL。如果提供，
  则会在书籍菜单栏中输出图标链接。
- **git-repository-icon:** Git 仓库链接使用的 Font Awesome 图标类。默认为 `fab-github`，显示为 <i class="fab fa-github"></i>。如果你未使用 GitHub，另一个可考虑的选项是 `fas-code-fork`，显示为 <i class="fas fa-code-fork"></i>。字符串开头应为 `fa-` 表示常规图标，`fas-` 表示实体图标，或 `fab-` 表示品牌图标。可用图标请参见[免费图标集](https://fontawesome.com/v6/search)。
- **edit-url-template:** 编辑 URL 模板。提供后会显示一个
  “建议编辑”按钮（显示为 <i class="fas fa-pencil"></i>），用于直接跳转到当前查看
  页面的编辑。例如，对于 GitHub 项目，将其设置为
  `https://github.com/<owner>/<repo>/edit/<branch>/{path}`；对于
  Bitbucket 项目，将其设置为
  `https://bitbucket.org/<owner>/<repo>/src/<branch>/{path}?mode=edit`，
  其中 `{path}` 会被替换为仓库中文件的完整路径。
- **input-404:** 用于缺失文件的 markdown 文件名。
  对应的输出文件名称相同，但扩展名会替换为 `html`。
  默认为 `404.md`。
- **site-url:** 书籍将要托管的 URL。为确保 404 文件中的导航链接以及脚本/CSS 导入能正确工作，需要设置此选项，即使访问子目录中的 URL 也是如此。默认为 `/`。如果设置了 `site-url`，
  请确保对资源使用文档相对链接，也就是说它们不应以 `/` 开头。
- **canonical-site-url:** 为书籍设置规范 URL，搜索引擎使用它来确定内容的主要 URL。
  当你的站点部署在多个 URL 上时，请使用此选项。例如，当你有一系列版本的站点部署时，
  可以将它们全部指向最新版本的 URL。若缺少此选项，你的内容可能因重复而被惩罚，
  并且访客可能会被引导到旧版本的书籍。
- **cname:** 书籍将要托管的 DNS 子域名或顶级域名。
  此字符串会写入站点根目录中名为 CNAME 的文件，正如 GitHub Pages 所要求
  （参见[*为你的 GitHub Pages 站点管理自定义域名*][自定义域名]）。
- **hash-files:** 在静态资源文件名中包含文件内容的加密“指纹”，
  以便在文件内容更改时，文件名也会随之更改。
  例如，`css/chrome.css` 可能变为 `css/chrome-9b8f428e.css`。
  章节 HTML 文件不会被重命名。
  静态 CSS 和 JS 文件可以使用 `{{ resource "filename" }}` 指令相互引用。
  默认为 `true`。
- **sidebar-header-nav:** 如果为 `true`，侧边栏将包含当前页面标题的导航。默认值为 `true`。
- **zoomable-images:** 如果为 `true`，点击图像时会打开一个显示放大图像的模态框。默认值为 `true`。

[自定义域名]: https://docs.github.com/en/github/working-with-github-pages/managing-a-custom-domain-for-your-github-pages-site

### `[output.html.print]`

`[output.html.print]` 表提供用于控制可打印输出的选项。
默认情况下，mdBook 会在书籍右上角包含一个图标（显示为 <i class="fas fa-print"></i>），该图标会将书籍作为单个页面打印。

```toml
[output.html.print]
enable = true    # include support for printable output
page-break = true # insert page-break after each chapter
```

- **enable:** 启用打印支持。当为 `false` 时，将不会渲染任何打印支持。
  默认为 `true`。
- **page-break:** 在章节之间插入分页符。默认为 `true`。

### `[output.html.fold]`

`[output.html.fold]` 表提供用于控制导航侧边栏中章节列表折叠的选项。

```toml
[output.html.fold]
enable = false    # whether or not to enable section folding
level = 0         # the depth to start folding
```

- **enable:** 启用章节折叠。关闭时，所有折叠都是打开的。
  默认为 `false`。
- **level:** 值越高，展开的折叠区域越多。当 level 为 0 时，所有
  折叠均关闭。默认为 `0`。

### `[output.html.playground]`

`[output.html.playground]` 表提供用于控制 Rust 示例代码块及其与 [Rust playground] 集成的选项。

[Rust playground]: https://play.rust-lang.org/

```toml
[output.html.playground]
editable = false         # allows editing the source code
copyable = true          # include the copy button for copying code snippets
copy-js = true           # includes the JavaScript for the code editor
line-numbers = false     # displays line numbers for editable code
runnable = true          # displays a run button for rust code
```

- **editable:** 允许编辑源代码。默认为 `false`。
- **copyable:** 在代码片段上显示复制按钮。默认为 `true`。
- **copy-js:** 将用于编辑器的 JavaScript 文件复制到输出目录。
  默认为 `true`。
- **line-numbers:** 在可编辑代码部分显示行号。需要同时启用 `editable` 和 `copy-js` 为 `true`。默认为 `false`。
- **runnable:** 为 rust 代码片段显示运行按钮。将其更改为 `false` 会全局禁用“在 playground 中运行”功能。默认为 `true`。

[Ace]: https://ace.c9.io/

### `[output.html.code]`

`[output.html.code]` 表提供用于控制代码块的选项。

```toml
[output.html.code]
# A prefix string per language (one or more chars).
# Any line starting with whitespace+prefix is hidden.
hidelines = { python = "~" }
```

- **hidelines:** 一个表，定义每种语言的[隐藏代码行](../mdbook.md#hiding-code-lines)如何工作。
  键是语言，值是字符串，使以该前缀开头的代码行被隐藏。

### `[output.html.search]`

`[output.html.search]` 表提供用于控制内置文本[搜索]的选项。
mdBook 必须使用启用了 `search` 功能（默认开启）编译。

[搜索]: ../../guide/reading.md#search

```toml
[output.html.search]
enable = true            # enables the search feature
limit-results = 30       # maximum number of search results
teaser-word-count = 30   # number of words used for a search result teaser
use-boolean-and = true   # multiple search terms must all match
boost-title = 2          # ranking boost factor for matches in headers
boost-hierarchy = 1      # ranking boost factor for matches in page names
boost-paragraph = 1      # ranking boost factor for matches in text
expand = true            # partial words will match longer terms
heading-split-level = 3  # link results to heading levels
copy-js = true           # include Javascript code for search
```

- **enable:** 启用搜索功能。默认为 `true`。
- **limit-results:** 最大搜索结果数量。默认为 `30`。
- **teaser-word-count:** 用于搜索结果摘要的词数。
  默认为 `30`。
- **use-boolean-and:** 定义多个搜索词之间的逻辑关系。如果
  为 true，每个结果必须包含所有搜索词。默认为 `false`。
- **boost-title:** 如果搜索词出现在标题中，则提升搜索结果的评分
  系数。默认为 `2`。
- **boost-hierarchy:** 如果搜索词出现在层级结构中，则提升搜索结果的评分
  系数。层级结构包含所有父文档的标题和所有父级标题。默认为 `1`。
- **boost-paragraph:** 如果搜索词出现在正文文本中，则提升搜索结果的评分
  系数。默认为 `1`。
- **expand:** 如果为 true，搜索应匹配更长的结果。例如，搜索 `micro`
  应匹配 `microwave`。默认为 `true`。
- **heading-split-level:** 搜索结果会链接到包含结果的文档部分。文档按级别小于或等于此级别的标题分割为部分。
  默认为 `3`。（`### This is a level 3 heading`）
- **copy-js:** 将用于搜索实现的 JavaScript 文件复制到输出
  目录。默认为 `true`。

#### `[output.html.search.chapter]`

`[output.html.search.chapter]` 表提供按章节或目录修改搜索设置的能力。
每个键是章节源文件或目录的路径，值是应用于该路径的设置表。
这会递归合并，更具体的路径优先。

```toml
[output.html.search.chapter]
# Disables search indexing for all chapters in the `appendix` directory.
"appendix" = { enable = false }
# Enables search indexing for just this one appendix chapter.
"appendix/glossary.md" = { enable = true }
```

- **enable:** 为给定章节启用或禁用搜索索引。默认为 `true`。
  这不会覆盖总体 `output.html.search.enable` 设置；任何搜索功能都必须将总体设置设为 `true`。
  禁用章节索引时需谨慎，因为这可能导致用户搜索术语时期望找到结果却找不到，从而产生困惑。
  只有在将章节保留在索引中会导致搜索结果质量下降的极少数情况下才应使用此选项。

### `[output.html.redirect]`

`[output.html.redirect]` 表提供了一种添加重定向的方法。
当移动、重命名或删除页面时，这很有用，可确保旧 URL 的链接会指向新位置。

```toml
[output.html.redirect]
"/appendices/bibliography.html" = "https://rustc-dev-guide.rust-lang.org/appendix/bibliography.html"
"/other-installation-methods.html" = "../infra/other-installation-methods.html"

# Fragment redirects also work.
"/some-existing-page.html#old-fragment" = "some-existing-page.html#new-fragment"

# Fragment redirects also work for deleted pages.
"/old-page.html" = "new-page.html"
"/old-page.html#old-fragment" = "new-page.html#new-fragment"
```

该表包含键值对，其中键是需要创建重定向文件的位置，
为从构建目录开始的绝对路径（例如 `/appendices/bibliography.html`）。
值可以是浏览器应导航到的任何有效 URI（例如 `https://rust-lang.org/`、`/overview.html` 或 `../bibliography.html`）。

这将生成一个 HTML 页面，该页面会自动重定向到给定位置。

指定片段重定向时，页面必须使用 JavaScript 重定向到正确位置。
如果你在重命名或移动节标题时，这很有用。片段重定向可与现有页面和已删除页面配合使用。

## Markdown 渲染器

Markdown 渲染器会运行预处理程序，然后输出所得的 Markdown。
这主要用于调试预处理程序，尤其是与 `mdbook test` 结合使用以查看 `mdbook`
传递给 `rustdoc` 的 Markdown。

Markdown 渲染器随 `mdbook` 包含，但默认禁用。
通过向 `book.toml` 添加空表来启用它，如下所示：

```toml
[output.markdown]
```

目前 Markdown 渲染器没有配置选项；
只有启用或禁用。

参见[预处理程序文档](preprocessors.md)，了解如何
指定在 Markdown 渲染器之前运行哪些预处理程序。
