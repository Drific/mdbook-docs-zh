# 为开发者

虽然 `mdbook` 主要作为命令行工具使用，您也可以直接导入其底层库并使用这些库来管理一本书。它还具有相当灵活的插件机制，允许您创建自己的自定义工具和消费者（通常称为 *后端*），如果您需要对书籍进行一些分析或以不同的格式进行渲染。

《为开发者》章节在这里展示 `mdbook` 更高级的用法。

开发人员可以介入书籍构建过程的两种主要方式是：

- [预处理器](preprocessors.md)
- [替代后端](backends.md)

## 构建过程

渲染一本书项目的流程会经历几个步骤。

1. 加载书籍
    - 解析 `book.toml`，如果不存在则使用默认的 `Config`
    - 将书籍章节加载到内存中
    - 发现应该使用的预处理器/后端
2. 对于每个后端：
   1. 运行所有预处理器。
   2. 调用后端来渲染处理后的结果。

## 使用 `mdbook` 作为库

`mdbook` 可执行文件只是一个围绕底层 mdBook crate 构建的封装，将其功能以命令行程序的形式暴露出来。如果你想通过编程方式来驱动 mdBook，可以使用 [`mdbook-driver`](https://crates.io/crates/mdbook-driver) crate。这可以用于添加你自己的功能或调整构建过程。

查找如何使用 `mdbook-driver` crate的最简单方式是查看[API 文档]。顶级文档解释了如何使用[`MDBook`]类型来加载和构建一本书，而[配置]模块则很好地解释了配置系统。

[`MDBook`]: https://docs.rs/mdbook-driver/latest/mdbook_driver/struct.MDBook.html
[API 文档]: https://docs.rs/mdbook-driver/latest/mdbook_driver/
[配置]: https://docs.rs/mdbook-driver/latest/mdbook_driver/config/index.html