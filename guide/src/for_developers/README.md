# 对开发人员

虽然 `mdbook` 主要作为命令行工具使用，您也可以直接导入其底层库并使用这些库来管理书籍。它还具有相当灵活的插件机制，允许您创建自己的自定义工具和消费者（通常称为 *后端*），如果您需要对书籍进行一些分析或以不同格式呈现书籍的话。

*对开发人员* 章节展示了 `mdbook` 更高级的用法。

开发人员可以通过以下两种主要方式挂钩到书籍的构建过程：

- [预处理器](preprocessors.md)
- [替代后端](backends.md)

## 构建过程

渲染书籍项目的过程需要经历几个步骤。

1. 加载书籍
   - 解析 `book.toml`，如果不存在则回退到默认的 `Config`
   - 将书籍章节加载到内存中
   - 发现应该使用的预处理器和后端
2. 对于每个后端：
   1. 运行所有预处理器。
   2. 调用后端以渲染处理后的结果。

## 作为库使用 `mdbook`

`mdbook` 二进制文件只是围绕底层 mdBook crate 的一个包装器，将这些 crate 的功能暴露为命令行程序。如果您想通过编程方式驱动 mdBook，可以使用 [`mdbook-driver`](https://crates.io/crates/mdbook-driver) crate。这可以用于添加您自己的功能或调整构建过程。

了解如何使用 `mdbook-driver` crate 的最简单方法是查看 [API 文档]。顶级文档说明了如何使用 [`MDBook`] 类型加载和构建书籍，而 [配置] 模块则很好地解释了配置系统。

[`MDBook`]: https://docs.rs/mdbook-driver/latest/mdbook_driver/struct.MDBook.html
[API 文档]: https://docs.rs/mdbook-driver/latest/mdbook_driver/
[配置]: https://docs.rs/mdbook-driver/latest/mdbook_driver/config/index.html
