# 阅读书籍

本章介绍如何与 mdBook 生成的书籍进行交互。
假设您正在阅读 HTML 格式的书籍。
其他输出格式（如 PDF）的选项和格式会有所不同。

一本书被组织成 *章节*。
每个章节是一个单独的页面。
章节可以嵌套成一个层级结构的子章节。
通常，每个章节会被组织成一系列 *标题* 来细分章节。

## 导航

有几种方法可以在书籍的章节之间导航。

左侧的 **侧边栏** 提供了所有章节的列表。
点击任何章节标题都会加载该页面。

如果窗口太窄，特别是在移动设备上，侧边栏可能不会自动显示。
在这种情况下，页面左上角的菜单图标（三条水平线）可以用来打开和关闭侧边栏。

页面底部的 **箭头按钮** 可以用来导航到上一章或下一章。

键盘上的 **左右箭头键** 可以用来导航到上一章或下一章。

## 顶部菜单栏

页面顶部的菜单栏提供了一些与书籍交互的图标。
显示的图标取决于书籍生成时的设置。

| 图标 | 描述 |
|------|-------------|
| <i class="fas fa-bars"></i> | 打开和关闭章节列表侧边栏。 |
| <i class="fas fa-paintbrush"></i> | 打开一个拾色器来选择不同的颜色主题。 |
| <i class="fas fa-magnifying-glass"></i> | 打开一个搜索框以在书籍中进行搜索。 |
| <i class="fas fa-print"></i> | 指令网页浏览器打印整本书。 |
| <i class="fab fa-github"></i> | 打开一个链接到托管书籍源代码的网站。 |
| <i class="fas fa-pencil"></i> | 打开一个页面以直接编辑您当前正在阅读的页面的源代码。 |

点击菜单栏会使页面滚动到顶部。

## 搜索

每本书都内置了一个搜索系统。
在菜单栏中点击搜索图标 <i class="fas fa-magnifying-glass"></i>，或者按下键盘上的 <kbd>/</kbd> 或 <kbd>S</kbd> 键，会打开一个输入框以输入搜索词。
输入一些词会实时显示匹配的章节和部分。

点击任何结果会跳转到该部分。
上箭头键和下箭头键可以用来导航搜索结果，按回车键会打开高亮的部分。

加载搜索结果后，匹配的搜索词将在文本中被高亮显示。
点击一个高亮的词或按下 <kbd>Escape</kbd> 键会移除高亮显示。

## 代码块

mdBook 书籍通常用于编程项目，因此支持高亮显示代码块和示例。
代码块中可能包含几种不同的图标以与它们进行交互：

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
|------|-------------|
| <i class="clip-button"></i> | 将代码块复制到您的本地剪贴板，以便在其他应用程序中粘贴。 |
| <i class="fas fa-play"></i> | 对于 Rust 代码示例，这将执行示例代码并在示例下方显示编译器输出（参见 [playground]）。 |
| <i class="fa fa-eye"></i> | 对于 Rust 代码示例，这将切换隐藏行的可见性。有时，较大的示例会隐藏不特别相关的行（参见 [hiding code lines]）。 |
| <i class="fas fa-clock-rotate-left"></i> | 对于 [editable code examples][editor]，这将撤销您所做的任何更改。 |

这里有一个示例：

```rust
println!("Hello, World!");
```

[editor]: ../format/theme/editor.md
[playground]: ../format/mdbook.md#rust-playground
[hiding code lines]: ../format/mdbook.md#hiding-code-lines
