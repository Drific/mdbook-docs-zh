# 为开发者

虽然 `mdbook` 主要作为命令行工具使用，但您也可以直接导入其底层库，并使用这些库来管理书籍。它还具有一种相当灵活的插件机制，允许您创建自己的自定义工具和消费者（通常称为 *后端*），如果您需要对书籍进行一些分析或以不同的格式呈现它。

“为开发者”章节旨在展示 `mdbook` 的高级用法。

开发人员可以通过以下两种主要方式与书籍的构建过程进行交互：

- [预处理器](preprocessors.md)
- [替代后端](backends.md)

## 构建过程

渲染书籍项目的过程会经历几个步骤。

1. 加载书籍
    - 解析 `book.toml`，如果不存在则回退到默认的 `Config`
    - 将书籍章节加载到内存中
    - 发现应该使用的预处理器/后端
2. 对每个后端：
   1. 运行所有预处理器。
   2. 调用后端以呈现处理结果。

## 作为库使用 `mdbook`

`mdbook` 二进制文件只是围绕底层的 mdBook crate 构建的一个包装器，将其功能暴露为命令行程序。如果您希望以编程方式驱动 mdBook，可以使用 [`mdbook-driver`](https://crates.io/crates/mdbook-driver) crate。这可以用于添加您自己的功能或调整构建过程。

查找如何使用 `mdbook-driver` crate 的最简单方法是查看 [API 文档]。顶级文档解释了如何使用 [`MDBook`] 类型加载和构建书籍，而 [配置] 模块则很好地解释了配置系统。

[`MDBook`]: https://docs.rs/mdbook-driver/latest/mdbook_driver/struct.MDBook.html
[API 文档]: https://docs.rs/mdbook-driver/latest/mdbook_driver/
[配置]: https://docs.rs/mdbook-driver/latest/mdbook_driver/config/index.html
