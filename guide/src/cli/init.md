# init 命令

对于每个新书有一些基础的样板代码是相同的。为此，mdBook 包含了一个 `init` 命令。

`init` 命令的使用方式如下：

```bash
mdbook init
```

当第一次使用 `init` 命令时，会为你创建一些文件：

```bash
book-test/
├── book
└── src
    ├── chapter_1.md
    └── SUMMARY.md
```

- `src` 目录是编写书籍的地方，所有的源文件、配置文件等都存放在该目录下。

- `book` 目录是书籍渲染后的输出目录，所有输出文件都准备好了，可以上传到服务器让读者访问。

- `SUMMARY.md` 是书籍的目录文件，更详细的内容请参见[其他章节](../format/summary.md)。

#### 小贴士：从 SUMMARY.md 生成章节

当 `SUMMARY.md` 文件已存在时，`init` 命令会先解析该文件，并根据 `SUMMARY.md` 中的路径生成缺失的文件。这允许你先构思整个书籍的结构，然后让 mdBook 为你生成。

#### 指定目录

`init` 命令可以接受一个目录作为参数，用来作为书籍的根目录，而不是当前工作目录。

```bash
mdbook init path/to/book
```

#### `--theme`

使用 `--theme` 标志时，默认主题将被复制到名为 `theme` 的目录中，以便你可以进行修改。

主题是选择性覆盖的，这意味着如果你不想覆盖某个特定文件，只需删除它，就会使用默认文件。

#### `--title`

为书籍指定一个标题。如果没有提供，将显示一个交互式提示要求输入标题。

```bash
mdbook init --title="我的神奇书籍"
```

#### `--ignore`

创建一个 `.gitignore` 文件，用于忽略在[构建](build.md)书籍时生成的 `book` 目录。如果没有提供，将显示一个交互式提示询问是否创建。

```bash
mdbook init --ignore=none
```

```bash
mdbook init --ignore=git
```

#### `--force`

跳过创建 `.gitignore` 和输入书籍标题的提示。
