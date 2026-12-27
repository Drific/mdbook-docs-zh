# watch 命令

`watch` 命令在你希望每更改一个文件就重新渲染你的书时非常有用。你可以重复执行 `mdbook build` 来响应每次文件更改。但使用 `mdbook watch` 一次即可监视文件并在你修改文件时自动触发构建；这包括重新创建 `SUMMARY.md` 中仍然提及的已删除文件！

#### 指定目录

`watch` 命令可以接受一个目录作为参数，用作书的根目录而不是当前工作目录。

```bash
mdbook watch path/to/book
```

#### `--open`

当你使用 `--open` (`-o`) 选项时，mdbook 会用默认的网页浏览器打开渲染后的书。

#### `--dest-dir`

使用 `--dest-dir` (`-d`) 选项可以更改书的输出目录。相对路径相对于当前目录解释。如果没有指定，默认值为 `book.toml` 文件中的 `build.build-dir` 键的值，或者为 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`watch` 命令不会自动触发为 `book` 根目录中的 `.gitignore` 文件中列出的文件的构建。`.gitignore` 文件可以包含描述在 [gitignore 文档](https://git-scm.com/docs/gitignore) 中的文件模式。这可以用于忽略一些编辑器创建的临时文件。

_注意：只使用 book 根目录中的 `.gitignore` 文件。不会使用全局的 `$HOME/.gitignore` 或父目录中的 `.gitignore` 文件。_
