# The watch command

`watch`命令在你希望你的书在每次文件更改时都进行渲染时非常有用。你可以在每次文件更改后重复执行`mdbook build`。但使用`mdbook watch`一次就可以监视你的文件，并在你修改文件时自动触发构建；这包括重新创建仍被提及在`SUMMARY.md`中的已删除文件！

#### Specify a directory

`watch` 命令可以接受一个目录作为参数，用作书籍的根目录，而不是当前工作目录。

```bash
mdbook watch path/to/book
```

#### `--open`

当您使用 `--open` (`-o`) 选项时，mdbook 会在您的默认网络浏览器中打开渲染后的书籍。

#### `--dest-dir`

`--dest-dir`（`-d`）选项允许你更改书籍的输出目录。相对路径会被解释为相对于当前目录。如果未指定，则默认使用`book.toml`中`build.build-dir`键的值，或`./book`。

{{#include arg-watcher.md}}

#### Specify exclude patterns

`watch`命令不会自动触发书根目录下`.gitignore`文件中列出的文件的构建。`.gitignore`文件可能包含在[gitignore文档](https://git-scm.com/docs/gitignore)中描述的文件模式。这可以用于忽略某些编辑器生成的临时文件。

注意：仅使用书根目录中的 `.gitignore`。父目录中的全局 `$HOME/.gitignore` 或 `.gitignore` 文件不会被使用。