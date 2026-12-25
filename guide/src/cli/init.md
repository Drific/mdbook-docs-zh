# init命令

有一些基本的样板代码对于每本新书都是相同的。为此，mdBook 包括一个 `init` 命令。

`init` 命令的使用方法如下：

```bash
mdbook init
```

当第一次使用 `init` 命令时，会为你设置几个文件：
```bash
book-test/
├── book
└── src
    ├── chapter_1.md
    └── SUMMARY.md
```

- `src` 目录是你用 Markdown 编写书籍的地方。它包含所有源文件、配置文件等。

- `book` 目录是你的书被渲染的地方。所有的输出都已经准备好上传到服务器，以便你的读者查看。

- `SUMMARY.md` 是你的书的骨架，更多细节请参见[另一章](../format/summary.md)。

#### 提示：从SUMMARY.md生成章节

当 `SUMMARY.md` 文件已经存在时，`init` 命令将首先解析它
并根据 `SUMMARY.md` 中使用的路径生成缺失的文件。
这允许您先构思和创建整个书籍的结构，然后让 mdBook 为您生成它。

#### 指定一个目录

`init` 命令可以接受一个目录作为参数，用作书籍的根目录，而不是当前工作目录。

```bash
mdbook init path/to/book
```

#### `--主题`

当您使用 `--theme` 标志时，默认主题将被复制到您的源目录中的一个名为 `theme` 的目录中，以便您可以对其进行修改。

主题是选择性覆盖的，这意味着如果你不想覆盖特定文件，只需删除它，系统将使用默认文件。

#### `--标题`

指定书籍的标题。如果没有提供，默认会弹出一个交互式提示来获取标题。

```bash
mdbook init --title="我的神奇书籍"
```

#### `--ignore`

创建一个 `.gitignore` 文件，配置为忽略构建书籍时创建的 `book` 目录。
如果未提供，则会通过交互式提示询问是否应创建该文件。

```bash
mdbook init --ignore=none
```

```bash
mdbook init --ignore=git
```

[构建]: build.md

#### `--force`

跳过创建 `.gitignore` 的提示以及书籍标题的提示。