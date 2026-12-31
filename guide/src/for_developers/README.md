# 面向开发者

虽然 `mdbook` 主要作为命令行工具使用，但你也可以直接导入底层库并使用它们来管理一本书。它还拥有相当灵活的插件机制，允许你创建自己的自定义工具和消费者（通常称为*后端*），以便对书籍进行分析或以不同的格式渲染。

*面向开发者* 章节旨在向你展示 `mdbook` 的更高级用法。

开发者可以介入书籍构建流程的两种主要方式是：

- [预处理器](preprocessors.md)
- [替代后端](backends.md)

## 构建流程

渲染一个书籍项目会经过几个步骤。

1. 加载书籍
    - 解析 `book.toml`，如果它不存在，则回退到默认的 `Config`
    - 将书籍章节加载到内存中
    - 发现应该使用哪些预处理器/后端
2. 对于每个后端：
   1. 运行所有预处理器。
   2. 调用后端以渲染处理后的结果。

## 将 `mdbook` 作为库使用

`mdbook` 二进制文件只是对底层 mdBook 库的封装，将它们的功能作为命令行程序暴露出来。如果你想以编程方式驱动 mdBook，可以使用 [`mdbook-driver`](https://crates.io/crates/mdbook-driver) 库。这可用于添加你自己的功能或调整构建流程。

了解如何使用 `mdbook-driver` 库的最简单方法是查看 [API 文档]。顶层文档解释了如何使用 [`MDBook`] 类型来加载和构建一本书，而 [配置] 模块则对配置系统给出了很好的说明。

[`MDBook`]: https://docs.rs/mdbook-driver/latest/mdbook_driver/struct.MDBook.html
[API 文档]: https://docs.rs/mdbook-driver/latest/mdbook_driver/
[配置]: https://docs.rs/mdbook-driver/latest/mdbook_driver/config/index.html
