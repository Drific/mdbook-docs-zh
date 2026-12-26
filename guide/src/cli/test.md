# 测试命令

在编写一本书时，有时需要自动化一些测试。例如，[《Rust 编程书》](https://doc.rust-lang.org/stable/book/) 使用了很多代码示例，这些示例可能会过时。因此，能够自动测试这些代码示例非常重要。

mdBook 支持一个 `test` 命令，该命令将运行书中的所有测试。目前，仅支持 Rust 测试。

#### 禁用代码块测试

rustdoc 不会对包含 `ignore` 属性的代码块进行测试：

    ```rust,ignore
    fn main() {}
    ```

rustdoc 也不会对指定语言为非 Rust 的代码块进行测试：

    ```markdown
    **Foo**: _bar_
    ```

rustdoc 会对没有指定语言的代码块进行测试：

    ```
    这会引发一个错误！
    ```

#### 指定目录

`test` 命令可以接受一个目录作为参数，作为书的根目录，而不是当前工作目录。

```bash
mdbook test path/to/book
```

#### `--library-path`

`--library-path` (`-L`) 选项允许您将目录添加到 `rustdoc` 在构建和测试示例时使用的库搜索路径中。可以使用多个选项（`-L foo -L bar`）或逗号分隔的列表（`-L foo,bar`）指定多个目录。路径应该指向 Cargo 的 [构建缓存](https://doc.rust-lang.org/cargo/guide/build-cache.html) `deps` 目录，其中包含项目的构建输出。例如，如果您的 Rust 项目的书在一个名为 `my-book` 的目录中，以下命令会在运行 `test` 时包含 crate 的依赖项：

```shell
mdbook test my-book -L target/debug/deps/
```

有关更多详细信息，请参阅 `rustdoc` 命令行 [文档](https://doc.rust-lang.org/rustdoc/command-line-arguments.html#-l--library-path-where-to-look-for-dependencies)。

#### `--chapter`

`--chapter` (`-c`) 选项允许您使用章节名称或相对路径对特定章节进行测试。
