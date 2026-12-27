# watch 命令

`watch` 命令在你希望每次文件更改时都重新渲染书籍时非常有用。你可以反复执行 `mdbook build` 操作，但使用 `mdbook watch` 一次后，该命令会监视你的文件并在你修改文件时自动触发构建；这包括重新创建 `SUMMARY.md` 中仍然提到的已删除文件！

#### 指定目录

`watch` 命令可以将目录作为参数，用以替代当前工作目录作为书籍的根目录。

```bash
mdbook watch path/to/book
```

#### `--open`

使用 `--open` (`-o`) 选项时，mdbook 会在默认的网络浏览器中打开渲染后的书籍。

#### `--dest-dir`

使用 `--dest-dir` (`-d`) 选项可以更改书籍的输出目录。相对路径相对于当前目录进行解析。如果没有指定，则默认为 `book.toml` 中 `build.build-dir` 键的值，或者为 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`watch` 命令不会为书籍根目录中的 `.gitignore` 文件列出的文件自动触发构建。`.gitignore` 文件可以包含在 [gitignore 文档](https://git-scm.com/docs/gitignore) 中描述的文件模式。这可以用于忽略某些编辑器创建的临时文件。

_注意：只使用书籍根目录中的 `.gitignore` 文件。不会使用全局 `$HOME/.gitignore` 或父目录中的 `.gitignore` 文件。_
