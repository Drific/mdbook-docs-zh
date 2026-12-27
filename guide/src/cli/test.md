# 测试命令

在编写书籍时，您有时需要自动化一些测试。例如，《The Rust 编程书》中包含大量可能会过时的代码示例，因此能够自动测试这些代码示例非常重要。

mdBook 支持一个 `test` 命令，该命令将运行书中的所有测试。目前，仅支持 Rust 测试。

#### 禁用代码块中的测试

rustdoc 不会测试包含 `ignore` 属性的代码块：

```rust,ignore
fn main() {}
```

rustdoc 也不会测试指定语言不是 Rust 的代码块：

```markdown
**Foo**: _bar_
```

rustdoc 会测试没有指定语言的代码块：

```
这将导致一个错误！
```

#### 指定目录

`test` 命令可以接受一个目录作为参数，将其用作书籍的根目录，而不是当前工作目录。

```bash
mdbook test path/to/book
```

#### `--library-path`

`--library-path` (`-L`) 选项允许您将目录添加到 rustdoc 在构建和测试示例时使用的库搜索路径中。可以使用多个选项（`-L foo -L bar`）或逗号分隔的列表（`-L foo,bar`）指定多个目录。路径应指向 Cargo [构建缓存](https://doc.rust-lang.org/cargo/guide/build-cache.html) `deps` 目录，该目录包含项目的构建输出。例如，如果您的 Rust 项目的书籍位于一个名为 `my-book` 的目录中，以下命令将在运行 `test` 时包含库的依赖项：

```shell
mdbook test my-book -L target/debug/deps/
```

有关 `rustdoc` 命令行 [文档](https://doc.rust-lang.org/rustdoc/command-line-arguments.html#-l--library-path-where-to-look-for-dependencies) 的更多信息，请参阅。

#### `--chapter`

`--chapter` (`-c`) 选项允许您使用章节名称或章节的相对路径测试特定章节的内容。
