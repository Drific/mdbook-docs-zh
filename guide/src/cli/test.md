# test 命令

在编写书籍时，你有时需要自动化某些测试。例如，
[Rust 程序设计书](https://doc.rust-lang.org/stable/book/) 使用了许多代码示例，这些示例可能会过时。因此，能够自动测试这些代码示例对他们来说非常重要。

mdBook 支持 `test` 命令，该命令会在书籍中运行所有可用的测试。
目前，仅支持 Rust 测试。

#### 在代码块中禁用测试

rustdoc 不会测试包含 `ignore` 属性的代码块：

    ```rust,ignore
    fn main() {}
    ```

rustdoc 也不会测试指定除 Rust 之外其他语言的代码块：

    ```markdown
    **Foo**: _bar_
    ```

rustdoc *确实*会测试未指定语言的代码块：

    ```
    This is going to cause an error!
    ```

#### 指定目录

`test` 命令可以接受一个目录作为参数，用来替代当前工作目录，作为书籍的根目录。

```bash
mdbook test path/to/book
```

#### `--library-path`

`--library-path` (`-L`) 选项允许你将目录添加到 `rustdoc` 在构建和测试示例时使用的库搜索路径。
可以通过多个选项（`-L foo -L bar`）或以逗号分隔的列表（`-L foo,bar`）指定多个目录。
路径应指向 Cargo 的[构建缓存](https://doc.rust-lang.org/cargo/guide/build-cache.html) `deps` 目录，该目录包含项目的构建输出。例如，如果你的 Rust 项目的书籍位于名为 `my-book` 的目录中，以下命令会在运行 `test` 时包含 crate 的依赖项：

```shell
mdbook test my-book -L target/debug/deps/
```

有关更多信息，请参阅 `rustdoc` 命令行的[文档](https://doc.rust-lang.org/rustdoc/command-line-arguments.html#-l--library-path-where-to-look-for-dependencies)。

#### `--chapter`

`--chapter` (`-c`) 选项允许你使用章节名称或相对路径来测试书籍的特定章节。
