# The test command

在编写书籍时，有时需要自动化一些测试。例如，
[Rust 编程书](https://doc.rust-lang.org/stable/book/) 使用了很多代码示例，这些示例可能会过时。因此，能够自动测试这些代码示例非常重要。

mdBook 支持一个 `test` 命令，该命令会在书中运行所有可用的测试。目前，仅支持 Rust 测试。

#### 在代码块中禁用测试

rustdoc 不会测试包含 `ignore` 属性的代码块：

    ```rust,ignore
    fn main() {}
    ```

rustdoc 也不测试指定语言不是 Rust 的代码块：

    ```markdown
    **Foo**: _bar_
    ```

rustdoc *会* 测试未指定语言的代码块：

    ```
    This is going to cause an error!
    ```

#### Specify a directory

`test` 命令可以接受一个目录作为参数，用作书的根目录，而不是当前工作目录。

```bash
mdbook test path/to/book
```

#### `--library-path`

`--library-path` (`-L`)选项允许你将目录添加到`rustdoc`在构建和测试示例时使用的库搜索路径中。可以使用多个选项(`-L foo -L bar`)或使用逗号分隔的列表(`-L foo,bar`)来指定多个目录。路径应指向Cargo的[构建缓存](https://doc.rust-lang.org/cargo/guide/build-cache.html) `deps`目录，该目录包含你项目的构建输出。例如，如果你的Rust项目的书在名为`my-book`的目录中，那么以下命令将在运行`test`时包含crate的依赖项：

```shell
mdbook test my-book -L target/debug/deps/
```

查看 `rustdoc` 命令行 [文档](https://doc.rust-lang.org/rustdoc/command-line-arguments.html#-l--library-path-where-to-look-for-dependencies) 获取更多信息。

#### `--chapter`

`--chapter` (`-c`) 选项允许您通过章节名称或相对于本书的路径来测试书中的特定章节。