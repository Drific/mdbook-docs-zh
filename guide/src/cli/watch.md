# watch 命令

当你希望书籍在每次文件更改时都进行渲染时，`watch` 命令非常有用。每次文件更改后，你都可以反复运行 `mdbook build`。但只需使用一次 `mdbook watch`，它便会监视你的文件，并在每次修改文件时自动触发构建；这也包括重新创建 `SUMMARY.md` 中仍被提及的已删除文件！

#### 指定目录

`watch` 命令可以接受一个目录作为参数，以用作书籍的根目录，而不是当前工作目录。

```bash
mdbook watch path/to/book
```

#### `--open`

使用 `--open` (`-o`) 选项时，mdbook 会在默认 Web 浏览器中打开已渲染的书籍。

#### `--dest-dir`

`--dest-dir` (`-d`) 选项允许你更改书籍的输出目录。相对路径会相对于当前目录进行解释。如果未指定，则默认使用 `book.toml` 中 `build.build-dir` 键的值，或 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`watch` 命令不会为书籍根目录下 `.gitignore` 文件中列出的文件自动触发构建。`.gitignore` 文件可以包含 [gitignore 文档](https://git-scm.com/docs/gitignore)中描述的文件模式。这有助于忽略某些编辑器创建的临时文件。

_注意：仅使用书籍根目录中的 `.gitignore`。不会使用全局 `$HOME/.gitignore` 或父目录中的 `.gitignore` 文件。_
