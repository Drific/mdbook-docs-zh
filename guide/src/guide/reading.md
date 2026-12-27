# 阅读书籍

本章介绍如何与由 mdBook 生成的书籍进行交互。这里假设您正在阅读 HTML 格式的书籍。其他输出格式（例如 PDF）的选项和格式可能会有所不同。

书籍按 *章节* 组织。每个章节都是单独的一页。章节可以嵌套成子章节的层级结构。通常，每个章节会按照一系列 *标题* 来划分。

## 导航

有几种方法可以在书籍的章节之间进行导航。

左边的 **侧边栏** 提供了所有章节的列表。点击任何章节标题即可加载该页面。

如果窗口太窄，特别是移动设备上，侧边栏可能不会自动显示。在这种情况下，页面左上角的菜单图标（三条横线）可以用来打开和关闭侧边栏。

页面底部的 **箭头按钮** 可用于导航到上一章或下一章。

键盘上的 **左箭头键和右箭头键** 可用于导航到上一章或下一章。

## 顶部菜单栏

页面顶部的菜单栏提供了一些与书籍交互的图标。显示的图标取决于书籍生成时的设置。

| 图标 | 描述 |
|------|------|
| <i class="fas fa-bars"></i> | 打开和关闭章节列表侧边栏。 |
| <i class="fas fa-paintbrush"></i> | 打开一个颜色主题选择器。 |
| <i class="fas fa-magnifying-glass"></i> | 打开搜索栏以在书籍内搜索。 |
| <i class="fas fa-print"></i> | 启动网页浏览器打印整本书。 |
| <i class="fab fa-github"></i> | 打开托管书籍源代码的网站链接。 |
| <i class="fas fa-pencil"></i> | 打开直接编辑您正在阅读的页面源代码的页面。 |

点击菜单栏将页面滚动到顶部。

## 搜索

每本书都有内置的搜索系统。点击菜单栏中的搜索图标 <i class="fas fa-magnifying-glass"></i>，或按键盘上的 <kbd>/</kbd> 或 <kbd>S</kbd> 键，将打开一个输入框以输入搜索词。输入一些词后，将实时显示匹配的章节和部分。

点击任何结果将跳转到该部分。使用上箭头和下箭头键可以在结果中导航，按回车键将打开高亮的部分。

加载搜索结果后，匹配的搜索词将在文本中高亮显示。点击高亮的单词或按 <kbd>Escape</kbd> 键将移除高亮显示。

## 代码块

mdBook 书籍常用于编程项目，因此支持高亮显示代码块和示例。代码块可能包含几个不同的图标用于与其交互：

<style>
.light .table-wrapper .clip-button, .rust .table-wrapper .clip-button {
    --copy-button-filter: initial;
}
.coal .table-wrapper .clip-button {
    --copy-button-filter: brightness(0) saturate(100%) invert(72%) sepia(9%) saturate(401%) hue-rotate(167deg) brightness(90%) contrast(84%);
}
.navy .table-wrapper .clip-button {
    --copy-button-filter: brightness(0) saturate(100%) invert(88%) sepia(6%) saturate(563%) hue-rotate(200deg) brightness(89%) contrast(84%);
}
.ayu .table-wrapper .clip-button {
    --copy-button-filter: brightness(0) saturate(100%) invert(88%) sepia(2%) saturate(2%) hue-rotate(16deg) brightness(89%) contrast(94%);
}
</style>

| 图标 | 描述 |
|------|------|
| <i class="clip-button"></i> | 将代码块复制到本地剪贴板，允许粘贴到其他应用程序。 |
| <i class="fas fa-play"></i> | 对于 Rust 代码示例，这将执行示例代码并显示编译输出（参见 [playground]）。 |
| <i class="fa fa-eye"></i> | 对于 Rust 代码示例，这将切换“隐藏”行的可见性。有时，较大的示例会隐藏那些不特别相关的行（参见 [hiding code lines]）。 |
| <i class="fas fa-clock-rotate-left"></i> | 对于 [editable code examples][editor]，这将撤销所做的任何更改。 |

这里有一个示例：

```rust
println!("Hello, World!");
```

[editor]: ../format/theme/editor.md
[playground]: ../format/mdbook.md#rust-playground
[hiding code lines]: ../format/mdbook.md#hiding-code-lines
