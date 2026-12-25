# 测试命令

编写书籍时，你有时需要自动化一些测试。例如，
[《Rust 编程书》](https://doc.rust-lang.org/stable/book/) 使用了很多可能会过时的代码示例。因此，能够自动测试这些代码示例非常重要。

mdBook 支持一个 `test` 命令，该命令将运行书中的所有可用测试。目前，仅支持 Rust 测试。

#### 禁用代码块中的测试

rustdoc 不会测试包含 `ignore` 属性的代码块：

```rust,ignore
    fn main() {}
    ```

rustdoc 也不会测试指定语言不是 Rust 的代码块：

```markdown
    **Foo**: _bar_
    ```

rustdoc *确实* 会测试没有指定语言的代码块：

```
    This is going to cause an error!
    ```

#### 指定一个目录

`test` 命令可以将一个目录作为参数传递，用作书籍的根目录，而不是当前工作目录。

```bash
mdbook test path/to/book
```

#### `--library-path`

`--library-path` (`-L`) 选项允许你添加目录到 `rustdoc` 在构建和测试示例时使用的库搜索路径中。可以使用多个选项（`-L foo -L bar`）或逗号分隔的列表（`-L foo,bar`）指定多个目录。路径应该指向 Cargo [构建缓存](https://doc.rust-lang.org/cargo/guide/build-cache.html) `deps` 目录，该目录包含你的项目的构建输出。例如，如果 Rust 项目的文档位于名为 `my-book` 的目录中，以下命令将在运行 `test` 时包含 crate 的依赖项：

```shell
mdbook test my-book -L target/debug/deps/
```

参见 `rustdoc` 命令行 [文档](https://doc.rust-lang.org/rustdoc/command-line-arguments.html#-l--library-path-where-to-look-for-dependencies)
以获取更多信息。

#### `--章`

`--chapter` (`-c`) 选项允许你通过章节名称或相对路径来测试书中的特定章节。