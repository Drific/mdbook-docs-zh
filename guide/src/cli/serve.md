# serve 命令

serve 命令用于通过 HTTP 在 `localhost:3000` 预览书籍，默认情况下会执行以下操作：

```bash
mdbook serve
```

`serve` 命令会监视书籍的 `src` 目录中的更改，每次更改都会重建书籍并刷新客户端；这包括重新创建在 `SUMMARY.md` 中提到但已被删除的文件！使用 websocket 连接触发客户端刷新。

***注意：*** `serve` 命令用于测试书籍的 HTML 输出，不是完整的网站 HTTP 服务器。

#### 指定目录

`serve` 命令可以将目录作为参数传入，作为书籍的根目录，而不是当前工作目录。

```bash
mdbook serve path/to/book
```

### 服务器选项

`serve` 的主机名默认为 `localhost`，端口默认为 `3000`。可以通过命令行指定这些选项：

```bash
mdbook serve path/to/book -p 8000 -n 127.0.0.1 
```

#### `--open`

使用 `--open` (`-o`) 标志时，mdbook 会在启动服务器后使用默认的网络浏览器打开书籍。

#### `--dest-dir`

`--dest-dir` (`-d`) 选项允许更改书籍的输出目录。相对路径以当前目录为基准。如果没有指定，默认为 `book.toml` 中的 `build.build-dir` 键的值，或者默认为 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`serve` 命令不会自动触发已列出在书籍根目录的 `.gitignore` 文件中的文件的构建。`.gitignore` 文件中可以包含在 [gitignore 文档](https://git-scm.com/docs/gitignore) 中描述的文件模式。这可以用于忽略某些编辑器创建的临时文件。

***注意：*** 只使用书籍根目录中的 `.gitignore` 文件，不会使用全局 `$HOME/.gitignore` 或父目录中的 `.gitignore` 文件。
