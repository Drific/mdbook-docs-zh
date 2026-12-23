# 引言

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
版本： {{ mdbook-version }}
</div>

* *mdBook** 是一个命令行工具，用于使用 Markdown 格式创建电子书。  
它非常适合用于编写产品文档、API 文档、教程、课程资料等，适用于需要结构清晰、易于导航且可定制的文档格式。

* 轻量级（Lightweight） [Markdown] **规则说明：**  
- 输入内容中包含以 `@@P_` 开头、后接数字、并以 `@@` 结尾的占位符。请确保这些占位符保持原样，不得进行任何删除、修改或重新排序。  
- 占位符在输出内容中的数量必须与输入内容中的数量完全一致。  
- 请勿重新编写或调整文档的结构，包括列表符号（`*`, `-`, `+`, `1.`）、标题层级（`#`, `##`, `###`）、表格以及块引用（`>`）等。  
- 请勿将 `<style>` 或 `<div>` 等 HTML 标签包裹在代码片段中；直接保留它们的原始形式。  
- 请勿添加或删除空白行、列表项或段落。  
- 仅输出翻译后的 Markdown 内容，无需添加任何解释或注释。  

* *说明：**  
“Syntax helps you focus more on your content.” 表明：**“正确的标记格式（Markdown 语法）能帮助你更专注于文本内容本身。”**
* 整合的（Integrated） [search] 支持（Support）
* 颜色 [syntax highlighting] 对于多种语言的代码块，处理方式如下：
* [Theme] 这些文件允许自定义输出内容的格式。
* [Preprocessors] **可以提供用于扩展自定义语法以及修改内容的工具/功能。**
* [Backends] **规则：**  
- 输入内容包含以 `@@P_` 开头、后跟数字、并以 `@@` 结尾的占位符。请保持这些占位符的原始形式，不得删除、翻译、修改或重新排序。  
- 占位符的数量必须与输入内容中的数量完全一致。  
- 不要重写或调整文档的结构，保持列表符号（`*`, `-`, `+`, `1.`）、标题层级（`#`, `##`, `###`）、表格以及块引用（`>`）的格式不变。  
- 不要将 `<style>` 或 `<div>` 等 HTML 标签放入代码括号中；请直接保留它们的原始形式。  
- 不要添加或删除任何空白行、列表项或段落。  
- 仅输出转换后的 Markdown 内容，无需添加解释或注释。  

* *注：**  
由于您未提供具体的 Markdown 内容，我无法直接为您生成转换结果。如果您能提供需要翻译的 Markdown 代码，我将按照上述规则为您完成翻译。
* ```markdown
撰写于：
``` [Rust] 为了提高效率、确保安全性并简化操作流程……
* 自动化测试 [Rust code samples]

本指南展示了 `mdBook` 所能生成的文档效果。`mdBook` 被 Rust 编程语言项目所采用，用于生成格式化良好的技术文档。 [The Rust Programming Language][trpl] `book` 是另一个展示 `mdBook` 功能的绝佳例子。

[Markdown]: format/markdown.md
[search]: guide/reading.md#search
[syntax highlighting]: format/theme/syntax-highlighting.md
[theme]: format/theme/index.html
[preprocessors]: format/configuration/preprocessors.md
[backends]: format/configuration/renderers.md
[Rust]: https://www.rust-lang.org/
[trpl]: https://doc.rust-lang.org/book/
[Rust code samples]: cli/test.md

## **贡献**

mdBook 是一个免费且开源的项目。您可以在 [GitHub](…) 上找到其源代码。https://github.com/rust-lang/mdBook问题、反馈以及功能请求都可以发布在 [GitHub 问题跟踪器](…) 上。https://github.com/rust-lang/mdBook/issuesmdBook依赖于社区来修复漏洞和添加新功能：如果您愿意贡献自己的力量，请阅读 [CONTRIBUTING](…) 文档以了解如何参与开发。https://github.com/rust-lang/mdBook/blob/main/CONTRIBUTING.md请参考以下指南，并考虑提交一个[拉取请求](pull request)。https://github.com/rust-lang/mdBook/pulls).

## **许可协议**  
mdBook的源代码及相关文档遵循[Mozilla公共许可证v2.0](https://Mozilla.org/L licences/MPL-2.0)进行发布。https://www.mozilla.org/MPL/2.0/).