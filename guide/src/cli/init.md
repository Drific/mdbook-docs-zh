# `init` 命令

对于每个新书来说，有一些最基本的样板文件是相同的。为此，mdBook 包含了一个 `init` 命令。

`init` 命令的使用方式如下：

```bash
mdbook init
```

首次使用 `init` 命令时，会为您创建一些文件：
```bash
book-test/
├── book
└── src
    ├── chapter_1.md
    └── SUMMARY.md
```

- `src` 目录是您编写书籍的地方，包含所有 Markdown 文件、配置文件等。

- `book` 目录是书籍的渲染输出目录，所有输出文件都准备好了，可以上传到服务器供读者查看。

- `SUMMARY.md` 是书籍的纲要，更详细的介绍见 [另一个章节](../format/summary.md)。

#### 小贴士：从 SUMMARY.md 生成章节

当 `SUMMARY.md` 文件已经存在时，`init` 命令会先解析该文件，并根据 `SUMMARY.md` 中的路径生成缺失的文件。这允许您先构思整个书籍结构，然后让 mdBook 为您生成文件。

#### 指定目录

`init` 命令可以接受一个目录作为参数，用作书籍的根目录而不是当前工作目录。

```bash
mdbook init path/to/book
```

#### `--theme`

使用 `--theme` 标志时，默认主题将被复制到源目录中的 `theme` 目录下，您可以在此目录下进行修改。

主题是选择性覆盖的，这意味着如果您不想覆盖某个特定文件，只需删除它，然后使用默认文件。

#### `--title`

为书籍指定一个标题。如果没有提供，将会弹出一个交互式提示来询问标题。

```bash
mdbook init --title="我的精彩书籍"
```

#### `--ignore`

创建一个 `.gitignore` 文件，配置为忽略在 [构建](build.md) 书籍时创建的 `book` 目录。如果不提供，将会弹出一个交互式提示来询问是否创建。

```bash
mdbook init --ignore=none
```

```bash
mdbook init --ignore=git
```

#### `--force`

跳过创建 `.gitignore` 和询问书籍标题的提示。
