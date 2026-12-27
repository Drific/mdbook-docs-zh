# 为开发者准备

虽然 `mdbook` 主要作为命令行工具使用，您也可以直接导入其底层库，并使用这些库来管理书籍。它还具有相当灵活的插件机制，允许您创建自定义工具和消费者（通常称为 *后端*），如果您需要对书籍进行分析或以不同格式呈现的话。

*为开发者* 章节展示了 `mdbook` 的更高级用法。

开发者可以通过两种主要方式与书籍的构建过程挂钩：

- [预处理器](preprocessors.md)
- [替代后端](backends.md)

## 构建过程

渲染书籍项目的流程会经历多个步骤。

1. 加载书籍
    - 解析 `book.toml`，如果不存在则使用默认 `Config`
    - 加载书籍章节到内存中
    - 发现需要使用的预处理器/后端
2. 对于每个后端：
   1. 运行所有预处理器。
   2. 调用后端来渲染处理后的结果。

## 作为库使用 `mdbook`

`mdbook` 二进制文件只是围绕底层 mdBook crate 的一个包装，将它们的功能暴露为命令行程序。如果您想编程地驱动 mdBook，可以使用 [`mdbook-driver`](https://crates.io/crates/mdbook-driver) crate。这可以用来添加您自己的功能或调整构建过程。

了解如何使用 `mdbook-driver` crate 的最简单方式是查看 [API 文档]。顶级文档解释了如何使用 [`MDBook`] 类型来加载和构建书籍，而 [配置] 模块则提供了对配置系统的良好解释。

[`MDBook`]: https://docs.rs/mdbook-driver/latest/mdbook_driver/struct.MDBook.html
[API 文档]: https://docs.rs/mdbook-driver/latest/mdbook_driver/
[配置]: https://docs.rs/mdbook-driver/latest/mdbook_driver/config/index.html
