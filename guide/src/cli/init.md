# init 命令

有一些对于每本新书都相同的最小样板内容。mdBook 正是为此提供了 `init` 命令。

`init` 命令的使用方式如下：

```bash
mdbook init
```

首次使用 `init` 命令时，会为你设置一些文件：
```bash
book-test/
├── book
└── src
    ├── chapter_1.md
    └── SUMMARY.md
```

- `src` 目录是你以 Markdown 编写本书的地方。它包含所有源文件、配置文件等。

- `book` 目录是本书渲染输出的位置。所有输出都已准备好，可以上传到服务器供你的读者查看。

- `SUMMARY.md` 是本书的框架，并在 [另一章](../format/summary.md) 中有更详细的讨论。

#### 提示：从 SUMMARY.md 生成章节

当 `SUMMARY.md` 文件已经存在时，`init` 命令会先解析它，并根据 `SUMMARY.md` 中使用路径生成缺失文件。这样你可以思考并创建整本书结构，然后让 mdBook 为你生成文件。

#### 指定目录

`init` 命令可以接受一个目录作为参数，用作本书根目录，而不是当前工作目录。

```bash
mdbook init path/to/book
```

#### `--theme`

当你使用 `--theme` 标志时，默认主题会复制到源目录中名为 `theme` 的目录，以便你可以修改它。

主题会被选择性覆盖，这意味着如果你不想覆盖某个特定文件，只需删除它，就会使用默认文件。

#### `--title`

为本书指定标题。如果未提供，交互式提示会询问标题。

```bash
mdbook init --title="my amazing book"
```

#### `--ignore`

创建一个已配置为在[构建]本书时忽略生成的 `book` 目录的 `.gitignore` 文件。如果未提供，交互式提示会询问是否应创建该文件。

```bash
mdbook init --ignore=none
```

```bash
mdbook init --ignore=git
```

[构建]: build.md

#### `--force`

跳过创建 `.gitignore` 和设置本书标题的提示。
