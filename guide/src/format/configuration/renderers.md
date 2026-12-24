# Configuring Renderers

渲染器（也称为“后端”）负责生成书籍的输出内容。

以下后端为内置：

* [`html`](#html-renderer-options) --- 将书籍渲染为 HTML。
  如果在 `book.toml` 中没有定义其他 `[output]` 表，则默认启用此功能。
* [`markdown`](#markdown-renderer) --- 在运行预处理器后，将书籍输出为 Markdown。
  这对于调试预处理器很有用。

社区已经开发了多个后端。
参见 [第三方插件] wiki 页面以获取可用后端的列表。

关于如何创建一个新的后端的信息，请参阅 [开发者后端] 章节。

[第三方插件]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins#backends
[开发者后端]: ../../for_developers/backends.md

## Output tables

后端可以通过在 `book.toml` 中包含一个名为后端的 `output` 表来添加。例如，如果你有一个名为 `mdbook-wordcount` 的后端，那么你可以通过以下方式包含它：

```toml
[output.wordcount]
```

通过此表，mdBook 将执行 `mdbook-wordcount` 后端。

这个表格可以包含额外的键值对，这些键值对是特定于后端的。
例如，如果我们的示例后端需要一些额外的配置选项：

```toml
[output.wordcount]
ignores = ["Example Chapter"]
```

如果你定义了任何 `[output]` 表，则 `html` 后端默认不会启用。
如果你想保持 `html` 后端运行，请将其包含在 `book.toml` 文件中。
例如：

```toml
[book]
title = "我的精彩书籍"

[output.wordcount]

[output.html]
```

如果包含多个`output`表，这会改变输出目录布局的行为。
如果只有一个后端，那么它会直接将输出放在`book`目录中（参见[build.build-dir]以覆盖此位置）。
如果有多个后端，那么每个后端都会放置在`book`下的单独目录中。
例如，上面的示例将生成目录`book/html`和`book/wordcount`。

[build.build-dir]: general.md#build-options

### Custom backend commands

默认情况下，当你在 `book.toml` 文件中添加一个 `[output.foo]` 表格时，
`mdbook` 会尝试调用 `mdbook-foo` 可执行文件。
如果你想使用不同的程序名称或传递命令行参数，
可以通过添加 `command` 字段来覆盖此行为。

```toml
[output.random]
command = "python random.py"
```

### Optional backends

如果启用了未安装的后端，默认行为是抛出错误。
可以通过将后端标记为可选来更改此行为：/no_think

```toml
[output.wordcount]
optional = true
```

这将错误降级为警告。


## HTML renderer options

HTML 渲染器有许多选项，详情如下。  
它们应在 `[output.html]` 表中指定，位于 `book.toml` 文件中。

```toml
# 示例 book.toml 文件，包含所有输出选项。
[book]
title = "示例书籍"
authors = ["John Doe", "Jane Doe"]
description = "示例书籍涵盖了示例。"

[output.html]
主题 = "my-theme"
默认主题 = "light"
首选深色主题 = "navy"
智能标点 = true
定义列表 = true
提示 = true
MathJax支持 = false
附加CSS = ["custom.css", "custom2.css"]
附加JS = ["custom.js"]
预加载JS = ["custom-preload.js"]
不显示章节标签 = false
Git仓库URL = "https://github.com/rust-lang/mdBook"
Git仓库图标 = "fab-github"
编辑URL模板 = "https://github.com/rust-lang/mdBook/edit/main/guide/{path}"
网站URL = "/example-book/"
CNAME = "myproject.rs"
输入404 = "not-found.md"
侧边栏头部导航 = true
可缩放图片 = true

以下配置选项可用：

- **主题:** mdBook 默认自带一个主题和所有必要的资源文件。但如果设置了此选项，mdBook 会根据指定文件夹中的文件选择性地覆盖主题文件。
- **默认主题:** 在“更改主题”下拉菜单中默认选择的内置主题。接受的值为 `light`, `rust`, `coal`, `navy` 和 `ayu`。默认值为 `light`。
- **首选暗色主题:** 当浏览器通过 [`prefers-color-scheme`](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme) CSS 媒体查询请求网站暗色版本时使用的内置主题。接受的值为 `light`, `rust`, `coal`, `navy` 和 `ayu`。默认值为 `navy`。
- **智能标点:** 将引号转换为花体引号，`...` 转换为 `…`，`--` 转换为 en-dash，`---` 转换为 em-dash。详见 [Smart Punctuation](../markdown.md#smart-punctuation)。默认值为 `true`。
- **定义列表:** 启用 [定义列表](../markdown.md#definition-lists)。默认值为 `true`。
- **提示:** 启用 [提示](../markdown.md#admonitions)。默认值为 `true`。
- **MathJax 支持:** 添加对 [MathJax](../mathjax.md) 的支持。默认值为 `false`。
- **附加 CSS:** 如果你希望在不覆盖整个样式的情况下略微更改书籍的外观，可以指定一组样式表，这些样式表会在默认样式表之后加载，从而可以精确地更改样式。
- **附加 JS:** 如果你需要在不移除当前行为的情况下向书籍添加一些行为，可以指定一组 JavaScript 文件，这些文件会与默认文件一起加载。
- **预加载 JS:** 如果你需要在 mdBook 前端脚本之前加载一些 JavaScript 文件，可以指定一组 JavaScript 文件。这可以用于注册额外的 highlight.js 语言或 ACE 模式。
- **不显示章节标签:** mdBook 默认在目录列中添加数字章节标签，例如 "1.", "2.1"。将此选项设为 true 可以禁用这些标签。默认值为 `false`。
- **Git 仓库 URL:** 书籍的 Git 仓库 URL。如果提供，会在书籍的菜单栏中输出一个图标链接。
- **Git 仓库图标:** 用于 Git 仓库链接的 Font Awesome 图标类。默认值为 `fab-github`，看起来像 <i class="fab fa-github"></i>。如果你不使用 GitHub，另一个可考虑的选项是 `fas-code-fork`，看起来像 <i class="fas fa-code-fork"></i>。字符串的开头应为 `fa-` 用于常规图标，`fas-` 用于实心图标，或 `fab-` 用于品牌图标。详见 [免费图标集](https://fontawesome.com/v6/search) 中的可用图标。
- **编辑 URL 模板:** 提供编辑 URL 模板时，会显示一个“建议编辑”按钮（看起来像 <i class="fas fa-pencil"></i>），可直接跳转到当前查看页面的编辑界面。例如 GitHub 项目可设置为 `https://github.com/<owner>/<repo>/edit/<branch>/{path}`，Bitbucket 项目可设置为 `https://bitbucket.org/<owner>/<repo>/src/<branch>/{path}?mode=edit`，其中 {path} 会被替换为文件在仓库中的完整路径。
- **输入 404:** 用于缺失文件的 markdown 文件名。对应的输出文件名将与该名称相同，但扩展名替换为 `html`。默认值为 `404.md`。
- **网站 URL:** 书籍将被托管的网址。这是必需的，以确保导航链接和 404 文件中的脚本/css 引用在访问子目录中的网址时也能正常工作。默认值为 `/`。如果 `site-url` 被设置，请确保使用文档相对链接来引用你的资源，即链接不应以 `/` 开头。
- **规范网站 URL:** 设置书籍的规范 URL，用于搜索引擎确定内容的主网址。当你网站部署在多个网址时使用此选项。例如，当你有多个版本的网站部署时，可以将所有部署指向最新版本的网址。如果没有设置，你的内容可能会因重复而被处罚，访客也可能被引导至书籍的过时版本。
- **CNAME:** 你的书籍将被托管的 DNS 子域或顶级域名。此字符串会写入网站根目录下的 CNAME 文件，如 GitHub Pages 所要求的（详见 [*管理 GitHub Pages 站点的自定义域名*][自定义域名]）。
- **文件哈希:** 在静态资源文件名中包含文件内容的加密“指纹”，这样当文件内容更改时，文件名也会更改。例如，`css/chrome.css` 可能变成 `css/chrome-9b8f428e.css`。章节 HTML 文件不会重命名。静态 CSS 和 JS 文件可以使用 `{{ resource "filename" }}` 指令互相引用。默认值为 `true`。
- **侧边栏头部导航:** 如果 `true`，侧边栏将包含当前页面上的标题导航。默认值为 `true`。
- **可缩放图片:** 如果 `true`，点击图片时会打开一个模态框，显示图片的扩展视图。默认值为 `true`。

[自定义域名]: https://docs.github.com/en/github/working-with-github-pages/managing-a-custom-domain-for-your-github-pages-site

### `[output.html.print]`

`[output.html.print]` 表提供了控制可打印输出的选项。
默认情况下，mdBook 会在书籍的右上角显示一个图标（看起来像 <i class="fas fa-print"></i>），该图标可以将书籍作为单页打印。

```toml
[output.html.print]
enable = true    # include support for printable output
page-break = true # insert page-break after each chapter
```

- **启用:** 启用打印支持。当 `false` 时，所有打印支持都不会被渲染。默认为 `true`。
- **分页:** 在章节之间插入分页符。默认为 `true`。

### `[output.html.fold]`

`[output.html.fold]` 表格提供了控制导航侧边栏中章节列表折叠选项。

```toml
[output.html.fold]
enable = false    # whether or not to enable section folding
level = 0         # the depth to start folding
```

- **启用:** 启用章节折叠功能。关闭时，所有折叠区域都展开。
  默认值为 `false`。
- **级别:** 级别越高，展开的区域越多。当级别为 0 时，所有折叠区域都关闭。默认值为 `0`。

### `[output.html.playground]`

`[output.html.playground]`表提供了控制Rust示例代码块的选项，以及它们与[Rust Playground]的集成方式。

[Rust Playground]: https://play.rust-lang.org/

```toml
[output.html.playground]
editable = false         # allows editing the source code
copyable = true          # include the copy button for copying code snippets
copy-js = true           # includes the JavaScript for the code editor
line-numbers = false     # displays line numbers for editable code
runnable = true          # displays a run button for rust code
```

- **可编辑:** 允许编辑源代码。默认为 `false`。
- **可复制:** 在代码片段上显示复制按钮。默认为 `true`。
- **复制JS:** 将编辑器所需的 JavaScript 文件复制到输出目录。默认为 `true`。
- **显示行号:** 在可编辑的代码部分显示行号。需要同时将 `editable` 和 `copy-js` 设置为 `true`。默认为 `false`。
- **可运行:** 显示 Rust 代码片段的运行按钮。将此设置为 `false` 会全局禁用 playground 中的运行功能。默认为 `true`。

[Ace]: https://ace.c9.io/

### `[output.html.code]`

`[output.html.code]` 表提供了控制代码块的选项。

```toml
[output.html.code]
# A prefix string per language (one or more chars).
# Any line starting with whitespace+prefix is hidden.
hidelines = { python = "~" }
```

- **hidelines:** 一个表格，定义了每种语言中[隐藏代码行](../mdbook.md#hiding-code-lines)的工作方式。  
  键是语言，值是一个字符串，会导致以该前缀开头的代码行被隐藏。

### `[output.html.search]`

`[output.html.search]` 表提供了控制内置文本 [搜索] 的选项。  
mdBook 必须使用启用 `search` 特性进行编译（默认启用）。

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
- **limit-results:** 搜索结果的最大数量。默认为 `30`。
- **teaser-word-count:** 用于搜索结果摘要的单词数量。默认为 `30`。
- **use-boolean-and:** 定义多个搜索词之间的逻辑关系。如果为 true，则每个结果必须包含所有搜索词。默认为 `false`。
- **boost-title:** 如果搜索词出现在标题中，搜索结果得分的提升系数。默认为 `2`。
- **boost-hierarchy:** 如果搜索词出现在层级结构中，搜索结果得分的提升系数。层级结构包含所有父文档标题和所有父级标题。默认为 `1`。
- **boost-paragraph:** 如果搜索词出现在正文中，搜索结果得分的提升系数。默认为 `1`。
- **expand:** 如果搜索应匹配更长的结果，例如搜索 `micro` 应匹配 `microwave`。默认为 `true`。
- **heading-split-level:** 搜索结果将链接到包含结果的文档部分。文档按此级别或更低级别的标题进行分割。默认为 `3`。(`### This is a level 3 heading`)
- **copy-js:** 将搜索实现所需的 JavaScript 文件复制到输出目录。默认为 `true`。

#### `[output.html.search.chapter]`

`[output.html.search.chapter]` 表提供了按章节或目录修改搜索设置的能力。每个键是章节源文件或目录的路径，值是应用于该路径的设置表。这会递归合并，更具体的路径会优先。

```toml
[output.html.search.chapter]
# Disables search indexing for all chapters in the `appendix` directory.
"appendix" = { enable = false }
# Enables search indexing for just this one appendix chapter.
"appendix/glossary.md" = { enable = true }
```

- **启用:** 启用或禁用指定章节的搜索索引功能。默认值为 `true`。这不会覆盖整体的 `output.html.search.enable` 设置；要启用任何搜索功能，必须将 `true` 设置为启用。在禁用章节的索引时要谨慎，因为这可能导致用户在搜索某些术语时产生困惑，期望找到相关内容却未找到。只有在保留章节在索引中会导致搜索结果质量下降的特殊情况下才应使用此功能。

### `[output.html.redirect]`

`[output.html.redirect]` 表提供了一种添加重定向的方式。  
当您移动、重命名或删除页面时，这非常有用，可以确保链接到旧 URL 的链接指向新的位置。

```toml
[output.html.redirect]
"/appendices/bibliography.html" = "https://rustc-dev-guide.rust-lang.org/appendix/bibliography.html"
"/other-installation-methods.html" = "../infra/other-installation-methods.html"
```

# 片段重定向同样有效。
"/some-existing-page.html#old-fragment" = "some-existing-page.html#new-fragment"

# 片段重定向也适用于已删除的页面。
"/old-page.html" = "new-page.html"
"/old-page.html#old-fragment" = "new-page.html#new-fragment"

表中包含键值对，其中键是需要创建重定向文件的位置，以构建目录中的绝对路径表示（例如 `/appendices/bibliography.html`）。值可以是浏览器应该跳转到的任何有效URI（例如 `https://rust-lang.org/`、`/overview.html` 或 `../bibliography.html`）。

这将生成一个 HTML 页面，该页面会自动重定向到指定的位置。

当指定了片段重定向时，页面必须使用 JavaScript 来重定向到正确的位置。这在您重命名或移动了章节标题时非常有用。片段重定向适用于现有页面和已删除的页面。

## Markdown renderer

Markdown 渲染器将运行预处理器，然后输出最终的 Markdown。这在调试预处理器时非常有用，尤其是结合 `mdbook test` 使用，以查看 `mdbook` 正在传递给 `rustdoc` 的 Markdown 内容。

Markdown 渲染器已包含在 `mdbook` 中，但默认禁用。通过在您的 `book.toml` 中添加一个空表即可启用它，如下所示：

```toml
[output.markdown]
```

目前，Markdown 渲染器没有配置选项；只有是否启用或禁用。

参见 [预处理器文档](preprocessors.md)，了解如何指定应在 Markdown 渲染器运行前执行的预处理器。