# init 命令

对于每一个新书，有一些最基本的样板文件是通用的。为此，mdBook 包含了一个 `init` 命令。

使用 `init` 命令如下：

```bash
mdbook init
```

首次使用 `init` 命令时，会为你创建一些文件：
```bash
book-test/
├── book
└── src
    ├── chapter_1.md
    └── SUMMARY.md
```

- `src` 目录是您用 Markdown 编写书籍的地方。它包含所有源文件、配置文件等。

- `book` 目录是书籍渲染的地方。所有的输出都准备好可以上传到服务器供读者查看。

- `SUMMARY.md` 是书籍的骨架，并且在 [另一章](../format/summary.md) 中会详细讨论。

#### 小贴士：从 SUMMARY.md 生成章节

当 `SUMMARY.md` 文件已经存在时，`init` 命令会首先解析它，并根据 `SUMMARY.md` 中使用的路径生成缺失的文件。这允许你先构思整个书籍的结构，然后让 mdBook 为你生成。

#### 指定一个目录

`init` 命令可以接受一个目录作为参数，作为书籍的根目录，而不是当前工作目录。

```bash
mdbook init path/to/book
```

#### `--theme`

当使用 `--theme` 标志时，默认的主题会被复制到一个名为 `theme` 的目录中，这样你可以对其进行修改。

主题是选择性覆盖的，这意味着如果你不想覆盖特定文件，只需删除该文件，系统会使用默认文件。

#### `--title`

为书籍指定一个标题。如果未提供，则会弹出一个交互式提示询问标题。

```bash
mdbook init --title="我的超棒书籍"
```

#### `--ignore`

创建一个配置为忽略在 [构建](build.md) 书籍时创建的 `book` 目录的 `.gitignore` 文件。如果不提供，则会弹出一个交互式提示询问是否创建。

```bash
mdbook init --ignore=none
```

```bash
mdbook init --ignore=git
```

#### `--force`

跳过创建 `.gitignore` 文件和书籍标题的提示。

```bash
mdbook init --force
```
