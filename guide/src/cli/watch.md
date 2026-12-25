# watch命令

`watch` 命令在您希望每次文件更改时都能重新渲染书籍时非常有用。您可以反复执行 `mdbook build` 来手动构建每次更改的文件。但是，使用 `mdbook watch` 一次即可监视您的文件，并在您修改文件时自动触发构建；这包括重新创建 `SUMMARY.md` 中仍然提到的已删除文件！

#### 指定一个目录

`watch` 命令可以将一个目录作为参数传递，用作书籍的根目录，而不是当前工作目录。

```bash
mdbook watch path/to/book
```

#### `--open`

当您使用 `--open` (`-o`) 选项时，mdbook 会在默认的网络浏览器中打开生成的书籍。

#### `--dest-dir`

`--dest-dir` (`-d`) 选项允许您更改书籍的输出目录。相对路径会被解释为相对于当前目录。如果没有指定，默认值为 `book.toml` 文件中 `build.build-dir` 键的值，或者为 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`watch` 命令不会自动触发对书的根目录中的 `.gitignore` 文件中列出的文件的构建。`.gitignore` 文件可能包含在 [gitignore 文档](https://git-scm.com/docs/gitignore) 中描述的文件模式。这可以用于忽略某些编辑器创建的临时文件。

_注意：仅使用书的根目录下的 `.gitignore` 文件。不会使用全局 `$HOME/.gitignore` 或父目录下的 `.gitignore` 文件。_