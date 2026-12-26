# watch 命令

`watch` 命令在你希望每次文件更改时都能重新渲染书籍时非常有用。你可以反复执行 `mdbook build` 命令，或者使用一次 `mdbook watch` 命令来监视文件并在文件修改时自动触发构建，包括重新创建在 `SUMMARY.md` 中仍然提到的已删除文件！

#### 指定目录

`watch` 命令可以接受一个目录作为参数，作为书籍的根目录，而不是当前工作目录。

```bash
mdbook watch path/to/book
```

#### `--open`

使用 `--open` (`-o`) 选项时，mdbook 会使用默认的网页浏览器打开渲染后的书籍。

#### `--dest-dir`

使用 `--dest-dir` (`-d`) 选项可以更改书籍的输出目录。相对路径会相对于当前目录进行解释。如果不指定，默认为 `book.toml` 中的 `build.build-dir` 键的值，或者为 `./book`。

{{#include arg-watcher.md}}

#### 指定排除模式

`watch` 命令不会自动为 `book` 根目录中的 `.gitignore` 文件中列出的文件触发构建。`.gitignore` 文件可以包含在 [gitignore 文档](https://git-scm.com/docs/gitignore) 中描述的文件模式。这可以用于忽略某些编辑器创建的临时文件。

_注意：仅使用书籍根目录中的 `.gitignore` 文件。全局 `$HOME/.gitignore` 或父目录中的 `.gitignore` 文件不被使用。_
