# 配置渲染器

渲染器（也称为"后端"）负责创建书的输出。

以下后端是内置的：

* [`html`](#html-renderer-options) --- 将书籍渲染为 HTML。
  如果 `book.toml` 中没有定义其他 `[output]` 表，则默认启用。
* [`markdown`](#markdown-renderer) --- 运行预处理器后以 Markdown 格式输出书籍。
  这对调试预处理器很有用。

社区已经开发了多个后端。
参见 [Third Party Plugins] wiki 页面了解可用后端列表。

关于如何创建新后端的信息，请参见 [Backends for Developers] 章节。

[Third Party Plugins]: https://github.com/rust-lang/mdBook/wiki/Third-party-plugins#backends
[Backends for Developers]: ../../for_developers/backends.md

## 输出表

可以通过在 `book.toml` 中包含一个以该后端命名的 `output` 表来添加后端。
例如，如果你有一个名为 `mdbook-wordcount` 的后端，可以这样包含它：

```toml
[output.wordcount]
```

有了这个表，mdBook 将执行 `mdbook-wordcount` 后端。

这个表可以包含特定于该后端的额外键值对。
例如，如果我们的示例后端需要一些额外的配置选项：

```toml
[output.wordcount]
ignores = ["Example Chapter"]
```

如果你定义了任何 `[output]` 表，则 `html` 后端默认不会启用。
如果你想继续使用 `html` 后端，只需将其包含在 `book.toml` 文件中。
例如：

```toml
[book]
title = "My Awesome Book"

[output.wordcount]

[output.html]
```

如果包含多个 `output` 表，这会改变输出目录布局的行为。
如果只有一个后端，它会将其输出直接放在 `book` 目录中（参见 [`build.build-dir`] 覆盖此位置）。
如果有多个后端，则每个后端放置在 `book` 下的单独目录中。
例如，上面的示例会有 `book/html` 和 `book/wordcount` 两个目录。

[`build.build-dir`]: general.md#build-options

### 自定义后端命令

默认情况下，当你在 `book.toml` 文件中添加 `[output.foo]` 表时，
`mdbook` 会尝试调用 `mdbook-foo` 可执行文件。
如果你想使用不同的程序名或传入命令行参数，
可以通过添加 `command` 字段来覆盖此行为。

```toml
[output.random]
command = "python random.py"
```

### 可选后端

如果你启用的后端未安装，默认行为是抛出错误。
可以通过将后端标记为可选来更改此行为：

```toml
[output.wordcount]
optional = true
```

这会将错误降级为警告。


## HTML 渲染器选项

HTML 渲染器有多种选项，详述如下。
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

- **theme:** mdBook 自带默认主题及其所需的全部资源文件。
  但如果设置了此选项，mdBook 会选择性地用指定文件夹中的文件覆盖主题文件。
- **default-theme:** 在"更改主题"下拉菜单中默认选择的内置主题。
  可接受的值为 `light`、`rust`、`coal`、`navy` 和 `ayu`。默认为 `light`。
- **preferred-dark-theme:** 当浏览器通过
  [`prefers-color-scheme`](https://developer.mozilla.org/en-US/docs/Web/CSS/@media/prefers-color-scheme)
  CSS 媒体查询请求网站的深色版本时使用的内置主题。可接受的值为
  `light`、`rust`、`coal`、`navy` 和 `ayu`。默认为 `navy`。
- **smart-punctuation:** 将引号转换为弯引号，`...` 转换为 `…`，`--` 转换为 en-dash，`---` 转换为 em-dash。
  参见 [智能标点](../markdown.md#smart-punctuation)。
  默认为 `true`。
- **definition-lists:** 启用[定义列表](../markdown.md#definition-lists)。默认为 `true`。
- **admonitions:** 启用[提示块](../markdown.md#admonitions)。默认为 `true`。
- **mathjax-support:** 添加对 [MathJax](../mathjax.md) 的支持。默认为
  `false`。
- **additional-css:** 如果你需要稍作更改书籍外观而无需覆盖整个样式，
  可以指定一组样式表，它们会在默认样式表之后加载，
  你可以精确地更改样式。
- **additional-js:** 如果你需要为书籍添加某些行为而不移除现有行为，
  可以指定一组 JavaScript 文件，它们会与默认文件一起加载。
- **preload-js:** 如果你需要在 mdBook 前端脚本之前加载某些 JavaScript 文件，
  可以指定一组 JavaScript 文件。这可用于注册额外的
  highlight.js 语言或 ACE 模式。
- **no-section-label:** mdBook 默认在目录列中添加数字章节标签。
  例如，"1."、"2.1"。将此选项设为 true 可禁用
  这些标签。默认为 `false`。
- **git-repository-url:** 书籍的 git 仓库 URL。如果提供，
  会在书籍的菜单栏中输出一个图标链接。
- **git-repository-icon:** 用于 git 仓库链接的 Font Awesome 图标类。
  默认为 `fab-github`，显示为 <i class="fab fa-github"></i>。如果你不使用 GitHub，
  另一个可以考虑的选项是 `fas-code-fork`，显示为 <i class="fas fa-code-fork"></i>。
  字符串开头应为 `fa-`（常规图标）、`fas-`（实心图标）或 `fab-`（品牌图标）。
  参见[免费图标集](https://fontawesome.com/v6/search)了解可用图标。
- **edit-url-template:** 编辑 URL 模板。提供时会显示
  "建议编辑"按钮（显示为 <i class="fas fa-pencil"></i>），直接跳转到编辑当前查看的页面。
  例如 GitHub 项目设置为
  `https://github.com/<owner>/<repo>/edit/<branch>/{path}`，或
  Bitbucket 项目设置为
  `https://bitbucket.org/<owner>/<repo>/src/<branch>/{path}?mode=edit`，
  其中 {path} 会被替换为仓库中文件的完整路径。
- **input-404:** 用于缺失文件的 Markdown 文件名。
  对应的输出文件将同名，扩展名替换为 `html`。
  默认为 `404.md`。
- **site-url:** 书籍托管的 URL。这是必需的，以确保
  404 文件中的导航链接和 script/css 导入正常工作，即使访问
  子目录中的 URL 也是如此。默认为 `/`。如果设置了 `site-url`，
  请确保对资源使用文档相对链接，即不应以 `/` 开头。
- **canonical-site-url:** 设置书籍的规范 URL，搜索引擎用它
  确定内容的主要 URL。当你的站点部署在多个 URL 时使用此选项。
  例如，当你为一系列版本进行站点部署时，可以将它们全部指向
  最新版本的 URL。若不设置此项，你的内容可能因重复而受到惩罚，
  访客也可能被引导至过时的书籍版本。
- **cname:** 书籍将托管所在的 DNS 子域或顶级域。
  此字符串会被写入站点根目录下的 CNAME 文件，这是
  GitHub Pages 的要求（参见 [*管理 GitHub Pages 站点的自定义域*][custom domain]）。
- **hash-files:** 在静态资源文件名中包含文件内容的加密"指纹"，
  这样如果文件内容发生变化，文件名也会变化。
  例如 `css/chrome.css` 可能变成 `css/chrome-9b8f428e.css`。
  章节 HTML 文件不会被重命名。
  静态 CSS 和 JS 文件可以通过 `{{ resource "filename" }}` 指令相互引用。
  默认为 `true`。
- **sidebar-header-nav:** 如果为 `true`，侧边栏将包含当前页面标题的导航。默认为 `true`。
- **zoomable-images:** 如果为 `true`，点击图片时会打开一个模态框放大查看图片。默认为 `true`。

[custom domain]: https://docs.github.com/en/github/working-with-github-pages/managing-a-custom-domain-for-your-github-pages-site

### `[output.html.print]`

`[output.html.print]` 表提供用于控制可打印输出的选项。
默认情况下，mdBook 会在书籍右上角包含一个图标（显示为 <i class="fas fa-print"></i>），
用于将书打印为单页。

```toml
[output.html.print]
enable = true    # include support for printable output
page-break = true # insert page-break after each chapter
```

- **enable:** 启用打印支持。当为 `false` 时，不会渲染任何
  打印支持。默认为 `true`。
- **page-break:** 在章节之间插入分页符。默认为 `true`。

### `[output.html.fold]`

`[output.html.fold]` 表提供用于控制导航侧边栏中章节列表折叠的选项。

```toml
[output.html.fold]
enable = false    # whether or not to enable section folding
level = 0         # the depth to start folding
```

- **enable:** 启用章节折叠。关闭时，所有折叠均展开。
  默认为 `false`。
- **level:** 数值越高，展开的折叠区域越多。当 level 为 0 时，
  所有折叠均关闭。默认为 `0`。

### `[output.html.playground]`

`[output.html.playground]` 表提供用于控制 Rust 示例代码块及其与 [Rust Playground] 集成的选项。

[Rust Playground]: https://play.rust-lang.org/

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
- **copy-js:** 将编辑器的 JavaScript 文件复制到输出目录。
  默认为 `true`。
- **line-numbers:** 在可编辑代码段上显示行号。需要 `editable` 和 `copy-js` 均为 `true`。默认为 `false`。
- **runnable:** 为 Rust 代码片段显示运行按钮。将此选项设为 `false` 将全局禁用 playground 运行功能。默认为 `true`。

[Ace]: https://ace.c9.io/

### `[output.html.code]`

`[output.html.code]` 表提供用于控制代码块的选项。

```toml
[output.html.code]
# A prefix string per language (one or more chars).
# Any line starting with whitespace+prefix is hidden.
hidelines = { python = "~" }
```

- **hidelines:** 定义各语言[隐藏代码行](../mdbook.md#hiding-code-lines)工作方式的表。
  键是语言，值是一个字符串，以该前缀开头的代码行会被隐藏。

### `[output.html.search]`

`[output.html.search]` 表提供用于控制内置文本[搜索]的选项。
mdBook 必须使用启用的 `search` 特性编译（默认启用）。

[search]: ../../guide/reading.md#search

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
- **teaser-word-count:** 用于搜索结果摘要的字数。
  默认为 `30`。
- **use-boolean-and:** 定义多个搜索词之间的逻辑连接。如果为
  true，所有搜索词必须出现在每个结果中。默认为 `false`。
- **boost-title:** 如果搜索词出现在标题中，搜索结果分数的提升因子。
  默认为 `2`。
- **boost-hierarchy:** 如果搜索词出现在层级中，搜索结果分数的提升因子。
  层级包含所有父文档的标题和所有父标题。默认为 `1`。
- **boost-paragraph:** 如果搜索词出现在正文中，搜索结果分数的提升因子。
  默认为 `1`。
- **expand:** 为 true 时搜索应匹配更长的结果，例如搜索 `micro`
  应匹配 `microwave`。默认为 `true`。
- **heading-split-level:** 搜索结果将链接到包含该结果的文档章节。
  文档按此级别或更小的标题拆分为章节。默认为 `3`。
  （`### This is a level 3 heading`）
- **copy-js:** 将搜索实现的 JavaScript 文件复制到输出目录。
  默认为 `true`。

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
  这不会覆盖整体 `output.html.search.enable` 设置；任何搜索功能都要求它为 `true`。
  禁用章节的索引时需谨慎，因为这可能导致用户搜索术语时期望找到却找不到的困惑。
  只应在将该章节保留在索引中会损害搜索结果质量的特殊情况下才使用此选项。

### `[output.html.redirect]`

`[output.html.redirect]` 表提供添加重定向的方式。
当你移动、重命名或删除页面时，这很有用，可确保指向旧 URL 的链接转到新位置。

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

该表包含键值对，键是需要创建重定向文件的位置，相对于构建目录的绝对路径
（例如 `/appendices/bibliography.html`）。
值可以是浏览器应导航到的任何有效 URI
（例如 `https://rust-lang.org/`、`/overview.html` 或 `../bibliography.html`）。

这将生成一个 HTML 页面，自动重定向到给定位置。

指定片段重定向时，页面必须使用 JavaScript 重定向到正确位置。
这在重命名或移动节标题时很有用。片段重定向可用于现有页面和已删除的页面。

## Markdown 渲染器

Markdown 渲染器会运行预处理器，然后输出结果的 Markdown。
这主要用于调试预处理器，尤其是与 `mdbook test` 结合使用，
可查看 `mdbook` 传递给 `rustdoc` 的 Markdown。

Markdown 渲染器包含在 `mdbook` 中，但默认禁用。
通过在 `book.toml` 中添加一个空表来启用它，如下所示：

```toml
[output.markdown]
```

目前 Markdown 渲染器没有配置选项；
只有启用或禁用。

参见[预处理器文档](preprocessors.md)了解如何指定在
Markdown 渲染器之前运行哪些预处理器。