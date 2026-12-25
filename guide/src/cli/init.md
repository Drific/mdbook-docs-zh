# The init command

有一些最小的模板代码是每本新书都相同的。为此，mdBook 提供了 `init` 命令。

`init` 命令的使用方式如下：

```bash
mdbook init
```

当第一次使用 `init` 命令时，会为您设置几个文件：
```bash
book-test/
├── book
└── src
    ├── chapter_1.md
    └── SUMMARY.md
``` /no_think

- `src`目录是你用markdown编写书的地方。它包含所有源文件、配置文件等。

- `book`目录是你的书被渲染的地方。所有输出都已准备就绪，可以上传到服务器供你的观众查看。

- `SUMMARY.md` 是你书籍的骨架，并在 [另一章](../format/summary.md) 中有更详细的讨论。

#### 提示：从 SUMMARY.md 生成章节

当一个 `SUMMARY.md` 文件已经存在时，`init` 命令会首先解析它，并根据 `SUMMARY.md` 中使用的路径生成缺失的文件。这允许你先思考并创建书籍的整个结构，然后让 mdBook 为你生成这些文件。

#### Specify a directory

`init`命令可以接受一个目录作为参数，用作书籍的根目录，而不是当前工作目录。

```bash
mdbook init path/to/book
```

#### `--theme`

当你使用 `--theme` 标志时，默认主题将被复制到你的源目录中的一个名为 `theme` 的目录中，以便你可以对其进行修改。

主题是选择性覆盖的，这意味着如果您不想覆盖某个特定文件，只需删除它，就会使用默认文件。

#### `--title`

指定书籍的标题。如果未提供，将出现一个交互式提示以询问标题。

```bash
mdbook init --title="my amazing book"
```

#### `--ignore`

创建一个`.gitignore`文件，用于忽略在[构建]书籍时创建的`book`目录。  
如果未提供，将出现一个交互式提示，询问是否需要创建。

```bash
mdbook init --ignore=none
```

```bash
mdbook init --ignore=git
```

[构建]: build.md

#### `--force`

跳过创建 `.gitignore` 的提示以及为书籍设置标题的提示。