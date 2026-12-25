# clean 命令

clean 命令用于删除生成的书籍和任何其他构建 artifact。

```bash
mdbook clean
```

#### 指定一个目录

`clean` 命令可以接受一个目录作为参数，用作书籍的根目录，而不是当前工作目录。

```bash
mdbook clean path/to/book
```

#### `--dest-dir`

`--dest-dir` (`-d`) 选项允许您覆盖书籍的输出目录，此命令会删除该目录。相对路径会被解释为相对于当前目录。如果没有指定，默认值为 `book.toml` 文件中 `build.build-dir` 键的值，或者为 `./book`。

```bash
mdbook clean --dest-dir=path/to/book
```

`path/to/book` 可以是绝对路径或相对路径。