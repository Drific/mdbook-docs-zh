# Creating a book

一旦你安装了 `mdbook` CLI 工具，就可以用它来创建和渲染一本书。

## Initializing a book

`mdbook init`命令将为您创建一个包含空书的新目录，以便开始。  
请输入您要创建的目录名称：

```sh
mdbook init my-first-book
```

在生成书籍之前，它会询问几个问题。
回答完问题后，您可以将当前目录更改为新生成的书籍目录：

```sh
cd my-first-book
```

渲染一本书有几种方法，但其中最容易的方法之一是使用 `serve` 命令，它将构建你的书并启动一个本地 web 服务器：

```sh
mdbook serve --open
```

`--open`选项将会打开您的默认网页浏览器以查看您的新书。您可以在编辑书籍内容的同时继续运行服务器，`mdbook`将会自动重新构建输出*并*自动刷新您的网页浏览器。

查看 [CLI 指南](../cli/index.html) 以获取有关其他 `mdbook` 命令和 CLI 选项的更多信息。

## Anatomy of a book

一本书由多个文件组成，这些文件定义了书的设置和布局。

### `book.toml`

在你的书的根目录中，有一个 `book.toml` 文件，其中包含用于描述如何构建你的书的设置。
这是用 [TOML 标记语言](https://toml.io/) 编写的。
默认设置通常足以让你开始。
当你想了解更多 mdBook 提供的功能和选项时，请查看 [配置章节](../format/configuration/index.html) 以获取更多详细信息。

一个非常基础的`book.toml`可以简单到如下这样：

```toml
[book]
title = "My First Book"
```

### `SUMMARY.md`

书籍的下一部分是位于 `src/SUMMARY.md` 的摘要文件。
此文件包含书籍中所有章节的列表。
在章节可以被查看之前，必须将其添加到此列表中。

这里是一个包含几个章节的基本摘要文件：

```md
# Summary

[Introduction](README.md)

- [我的第一章](my-first-chapter.md)
- [嵌套示例](nested/README.md)
    - [子章节](nested/sub-chapter.md)

尝试在你的编辑器中打开 `src/SUMMARY.md`，并添加几个章节。
如果任何章节文件不存在，`mdbook` 会自动为你创建它们。

如需了解摘要文件的其他格式化选项的详细信息，请查看[摘要章节](../format/summary.md)。

### Source files

你书籍的内容全部包含在 `src` 目录中。
每一章都是一个独立的 Markdown 文件。
通常，每一章以一个一级标题开始，标题是该章的标题。

```md
# My First Chapter

在此填写您的内容。

文件的精确布局由你决定。
文件的组织方式将对应生成的 HTML 文件，因此请记住文件布局是每个章节 URL 的一部分。

在`mdbook serve`命令运行期间，您可以打开任意一章的文件并开始编辑。
每次保存文件后，`mdbook`将重新构建书籍并刷新您的网页浏览器。

查看 [Markdown 章节](../format/markdown.md) 以获取有关格式化您章节内容的更多信息。

`src`目录中的所有其他文件都将包含在输出中。  
因此，如果您有图片或其他静态文件，只需将它们包含在`src`目录中的某个位置即可。

## Publishing a book

一旦你写完了你的书，你可能希望将它托管在某个地方，让其他人可以查看。
第一步是构建书籍的输出。
这可以通过在包含 `book.toml` 文件的同一目录中运行 `mdbook build` 命令来完成：

```sh
mdbook build
```

这将生成一个名为 `book` 的目录，其中包含您书籍的 HTML 内容。
然后您可以将此目录放置在任何网络服务器上以托管它。

如需了解有关发布和部署的更多信息，请查看[持续集成章节](../continuous-integration.md)。