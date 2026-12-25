# The serve command

serve 命令用于通过 HTTP 在默认地址 `localhost:3000` 预览书籍：

```bash
mdbook serve
```

`serve`命令监视书籍的`src`目录中的更改，每次更改都会重新构建书籍并刷新客户端；这包括重新创建仍被提及在`SUMMARY.md`中的已删除文件！使用WebSocket连接来触发客户端刷新。

***注意:*** *`serve` 命令用于测试书籍的 HTML 输出，不打算作为网站的完整 HTTP 服务器。*

#### Specify a directory

`serve` 命令可以接受一个目录作为参数，用作书籍的根目录，而不是当前工作目录。

```bash
mdbook serve path/to/book
```

### Server options

主机名`serve`默认为`localhost`，端口默认为`3000`。可以在命令行中指定任一选项：

```bash
mdbook serve path/to/book -p 8000 -n 127.0.0.1 
```

#### `--open`

当您使用 `--open` (`-o`) 标志时，mdbook 会在启动服务器后使用您的默认网络浏览器打开书籍。

#### `--dest-dir`

`--dest-dir`（`-d`）选项允许你更改书籍的输出目录。相对路径将相对于当前目录进行解析。如果未指定，则默认使用 `book.toml` 中 `build.build-dir` 键的值，或使用 `./book`。

{{#include arg-watcher.md}}

#### Specify exclude patterns

`serve`命令不会自动触发书籍根目录下`.gitignore`文件中列出的文件的构建。`.gitignore`文件可能包含在[gitignore文档](https://git-scm.com/docs/gitignore)中描述的文件模式。这可以用于忽略某些编辑器生成的临时文件。

***注意：*** *仅使用书根目录中的 `.gitignore`。父目录中的全局 `$HOME/.gitignore` 或 `.gitignore` 文件不会被使用。*