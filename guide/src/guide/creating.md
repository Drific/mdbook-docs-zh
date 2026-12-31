# 创建书籍

安装 `mdbook` 命令行工具后，你就可以使用它来创建和渲染书籍。

## 初始化书籍

`mdbook init` 命令会创建一个新目录，其中包含一本空书，供你开始使用。
提供你想要创建的目录名称：

```sh
mdbook init my-first-book
```

在生成书籍之前，它会询问几个问题。
回答问题后，你可以将当前目录切换到新书籍目录：

```sh
cd my-first-book
```

渲染书籍有多种方式，但最简单的方法之一是使用 `serve` 命令，它会构建你的书籍并启动一个本地 Web 服务器：

```sh
mdbook serve --open
```

`--open` 选项会打开你的默认网页浏览器来查看你的新书籍。
即使你在编辑书籍内容时，也可以让服务器保持运行，`mdbook` 会自动重新构建输出*并*自动刷新你的网页浏览器。

如需了解更多关于其他 `mdbook` 命令和命令行选项的信息，请查看 [命令行指南](../cli/index.html)。

## 书籍的结构

书籍由若干文件构建，这些文件定义书籍的设置和布局。

### `book.toml`

在书籍的根目录中，有一个 `book.toml` 文件，其中包含用于描述如何构建你的书籍的设置。
它使用 [TOML 标记语言](https://toml.io/) 编写。
默认设置通常足以让你开始使用。
如果你有兴趣探索 mdBook 提供的更多功能和选项，请查看 [配置章节](../format/configuration/index.html) 以了解更多详情。

一个非常基本的 `book.toml` 可以简单如下：

```toml
[book]
title = "My First Book"
```

### `SUMMARY.md`

书籍的下一个主要部分是位于 `src/SUMMARY.md` 的摘要文件。
该文件包含书籍中所有章节的列表。
在某个章节可以查看之前，必须将其添加到此列表中。

下面是一个包含几个章节的基本摘要文件：

```md
# Summary

[Introduction](README.md)

- [My First Chapter](my-first-chapter.md)
- [Nested example](nested/README.md)
    - [Sub-chapter](nested/sub-chapter.md)
```

尝试在你的编辑器中打开 `src/SUMMARY.md`，并添加一些章节。
如果任何章节文件不存在，`mdbook` 会为你自动创建它们。

有关摘要文件其他格式选项的更多详情，请查看 [摘要章节](../format/summary.md)。

### 源文件

你的书籍的所有内容都包含在 `src` 目录中。
每个章节都是一个单独的 Markdown 文件。
通常，每个章节都以包含章节标题的一级标题开头。

```md
# My First Chapter

Fill out your content here.
```

文件的确切布局由你决定。
文件的组织方式将与生成的 HTML 文件相对应，因此请记住，文件布局是每个章节 URL 的一部分。

在 `mdbook serve` 命令运行时，你可以打开任意章节文件并开始编辑。
每次你保存文件时，`mdbook` 都会重新构建书籍并刷新你的网页浏览器。

请查看 [Markdown 章节](../format/markdown.md) 以了解有关格式化章节内容的更多信息。

`src` 目录中的所有其他文件都将包含在输出中。
因此，如果你有图片或其他静态文件，只需将它们放在 `src` 目录中的某个位置即可。

## 发布书籍

写完书籍后，你可能希望将它托管在某个地方供他人查看。
第一步是构建书籍的输出。
可以在包含 `book.toml` 文件的同一目录中使用 `mdbook build` 命令来完成：

```sh
mdbook build
```

这将生成一个名为 `book` 的目录，其中包含你的书籍的 HTML 内容。
然后，你可以将此目录放在任何 Web 服务器上进行托管。

有关发布和部署的更多信息，请查看 [持续集成章节](../continuous-integration.md) 以获取更多详情。
