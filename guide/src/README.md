# 介绍

```css
<style>
    .mdbook-version {
        position: absolute;
        right: 20px;
        top: 60px;
        background-color: var(--theme-popup-bg);
        border-radius: 8px;
        padding: 2px 5px 2px 5px;
        border: 1px solid var(--theme-popup-border);
        font-size: 0.9em;
    }
</style>

<div class="mdbook-version">
    版本: {{ mdbook-version }}
</div>
```

**mdBook** 是一个命令行工具，用于使用 Markdown 格式生成书籍。它非常适合制作产品文档、API 文档、教程、课程材料等需要清晰、易于导航且可定制的文档内容。

- **轻量级的 Markdown 语法**：让你能够更专注于内容本身。
- **内置搜索功能**：方便用户快速查找所需信息。
- **代码高亮显示**：支持多种编程语言的代码块高亮显示。
- **主题定制**：用户可以自定义文档的格式。
- **预处理器**：允许扩展 Markdown 语法并修改内容。
- **多种输出格式**：支持将文档渲染为多种格式。
- **使用 Rust 语言开发**：具有高性能、安全性和简洁性。
- **自动测试**：对 Rust 代码示例进行自动化测试。

本指南展示了 mdBook 的实际使用效果。Rust 编程语言项目就使用了 mdBook，而《The Rust Programming Language》这本书也是 mdBook 功能的绝佳示例。

- [Markdown 文档示例](format/markdown.md)
- [搜索功能](guide/reading.md#search)
- [代码高亮显示设置](format/theme/syntax-highlighting.md)
- [主题文件](format/theme/index.html)
- [预处理器配置](format/configuration/preprocessors.md)
- [输出格式选项](format/configuration/renderers.md)
- [Rust 官网](https://www.rust-lang.org/)
- [Rust 文档示例](cli/test.md)

## 贡献方式

mdBook 是免费且开源的。你可以从 [GitHub](https://github.com/rust-lang/mdBook) 获取源代码，也可以在 [GitHub 问题跟踪系统](https://github.com/rust-lang/mdBook/issues) 上提交问题或功能请求。mdBook 的成功离不开社区的支持——如果你愿意贡献代码或功能，请阅读 [贡献指南](https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md) 并考虑提交一个 [Pull Request](https://github.com/rust-lang/mdBook/pulls)。

## 许可协议

mdBook 的源代码和文档遵循 [Mozilla 公共许可证 2.0](https://www.mozilla.org/MPL/2.0/) 的规定进行发布。