# serve 命令

`serve` 命令用于通过 HTTP 在 `localhost:3000` 预览书籍，默认情况下：

```bash
mdbook serve
```

`serve` 命令会监视书籍的 `src` 目录中的更改，每次更改时重建书籍并刷新客户端；这包括重新创建在 `SUMMARY.md` 中仍被提及的已删除文件！ 使用 websocket 连接触发客户端刷新。

***注意：*** `serve` 命令用于测试书籍的 HTML 输出，而不是作为网站的完整 HTTP 服务器。

#### 指定目录

`serve` 命令可以接受一个目录作为参数，用作书籍的根目录，而不是当前工作目录：

```bash
mdbook serve path/to/book
```

### 服务器选项

`serve` 命令的默认主机名为 `localhost`，端口默认为 `3000`。这两个选项都可以在命令行中指定：

```bash
mdbook serve path/to/book -p 8000 -n 127.0.0.1
```

#### `--open`

使用 `--open` (`-o`) 标志时，mdbook 将在启动服务器后使用默认的网络浏览器打开书籍。

#### `--dest-dir`

使用 `--dest-dir` (`-d`) 选项可以更改书籍的输出目录。相对路径相对于当前目录进行解释。如果没有指定，默认为 `book.toml` 文件中的 `build.build-dir` 键的值，或者为 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`serve` 命令不会自动触发构建在书籍根目录的 `.gitignore` 文件中列出的文件。`.gitignore` 文件可以包含文件模式，描述参见 [gitignore 文档](https://git-scm.com/docs/gitignore)。这可以用于忽略某些编辑器创建的临时文件。

***注意：*** 只使用书籍根目录中的 `.gitignore` 文件。不使用全局 `$HOME/.gitignore` 或父目录中的 `.gitignore` 文件。
