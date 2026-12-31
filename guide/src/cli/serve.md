# serve 命令

serve 命令用于通过 HTTP 预览图书，默认地址为 `localhost:3000`： 

```bash
mdbook serve
```

`serve` 命令会监视图书的 `src` 目录中的更改，并在每次更改时重新构建图书并刷新客户端；这包括重新创建仍在 `SUMMARY.md` 中提到的已删除文件！使用 websocket 连接触发客户端刷新。

***注意：*** *`serve` 命令用于测试图书的 HTML 输出，并非作为网站的完整 HTTP 服务器使用。*

#### 指定目录

`serve` 命令可以将目录作为参数，以将其用作图书的根目录，而不是当前工作目录。

```bash
mdbook serve path/to/book
```

### 服务器选项

`serve` 的主机名默认值为 `localhost`，端口默认值为 `3000`。这两个选项均可在命令行中指定：

```bash
mdbook serve path/to/book -p 8000 -n 127.0.0.1 
```

#### `--open`

使用 `--open` (`-o`) 标志时，mdbook 会在启动服务器后在默认 Web 浏览器中打开图书。

#### `--dest-dir`

`--dest-dir` (`-d`) 选项允许你更改图书的输出目录。相对路径会相对于当前目录进行解析。如果未指定，则默认为 `book.toml` 中 `build.build-dir` 键的值，或者默认为 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`serve` 命令不会为图书根目录中的 `.gitignore` 文件列出的文件自动触发构建。`.gitignore` 文件可能包含 [gitignore 文档](https://git-scm.com/docs/gitignore)中描述的文件模式。这对于忽略某些编辑器创建的临时文件可能很有用。

***注意：*** *仅使用图书根目录中的 `.gitignore`。不会使用全局 `$HOME/.gitignore` 或父目录中的 `.gitignore` 文件。*
