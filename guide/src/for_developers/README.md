# For developers

虽然 `mdbook` 主要用作命令行工具，但你也可以直接导入其底层库并使用它们来管理一本书。它还具有相当灵活的插件机制，允许你创建自己的自定义工具和消费者（通常称为 *后端*），如果你需要对书进行一些分析或以不同的格式呈现书的内容的话。

*开发者指南*章节在这里展示了如何更高级地使用`mdbook`。

开发者可以参与书籍构建过程的两种主要方式是：

- [预处理器](preprocessors.md)
- [替代后端](backends.md)

## The build process

渲染一个书项目的过程要经过几个步骤。

1. 加载书籍
    - 解析 `book.toml`，如果不存在则回退到默认的 `Config`
    - 将书籍章节加载到内存中
    - 发现应该使用哪些预处理器/后端
2. 对每个后端：
   1. 运行所有预处理器。
   2. 调用后端来渲染处理后的结果。

## Using `mdbook` as a library

`mdbook`二进制文件只是一个围绕底层 mdBook crate 的包装器，
将它们的功能作为命令行程序暴露出来。如果你想
以编程方式驱动 mdBook，可以使用 [`mdbook-driver`](https://crates.io/crates/mdbook-driver) crate。
这可以用来添加自己的功能或调整构建过程。

了解如何使用 `mdbook-driver` crate 的最简单方法是查看 [API 文档]。顶层文档解释了如何使用 [MDBook] 类型来加载和构建书籍，而 [配置] 模块则对配置系统进行了良好的解释。

[MDBook]: https://docs.rs/mdbook-driver/latest/mdbook_driver/struct.MDBook.html
[API 文档]: https://docs.rs/mdbook-driver/latest/mdbook_driver/
[配置]: https://docs.rs/mdbook-driver/latest/mdbook_driver/config/index.html
