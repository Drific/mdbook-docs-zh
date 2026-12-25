# 阅读书籍

本章介绍了如何与由mdBook生成的书本进行交互。
这假设您正在阅读一个HTML格式的书本。
其他输出格式（如PDF）的选项和格式会有所不同。

一本书由*章节*组成。
每个章节是一个独立的页面。
章节可以嵌套成子章节的层次结构。
通常，每个章节会被组织成一系列的*标题*来划分章节。

## 导航

有几种方法可以用于在书的章节之间导航。

左侧的**侧边栏**提供了所有章节的列表。
点击任何章节标题会加载该页面。

如果窗口太窄，特别是移动设备上，侧边栏可能不会自动显示。
在这种情况下，可以点击页面左上角的菜单图标（三条横杠）来打开和关闭侧边栏。

页面底部的**箭头按钮**可以用来导航到上一章或下一章。

键盘上的**左右箭头键**可以用来切换到前一章或下一章。

## 顶部菜单栏

页面顶部的菜单栏提供了一些与书籍交互的图标。
显示的图标将取决于生成书籍时的设置。

| 图标 | 描述 |
|------|-------------|
| <i class="fas fa-bars"></i> | 打开和关闭章节列表侧边栏。 |
| <i class="fas fa-paintbrush"></i> | 打开一个选择不同主题颜色的拾色器。 |
| <i class="fas fa-magnifying-glass"></i> | 打开一个在书中搜索的搜索栏。 |
| <i class="fas fa-print"></i> | 指示网页浏览器打印整本书。 |
| <i class="fab fa-github"></i> | 打开一个托管本书源代码的网站链接。 |
| <i class="fas fa-pencil"></i> | 打开一个可以直接编辑你正在阅读的页面源代码的页面。 |

点击菜单栏会将页面滚动到顶部。

## 搜索

每本书都内置了一个搜索系统。
点击菜单栏中的搜索图标 <i class="fas fa-magnifying-glass"></i>，或按下键盘上的 <kbd>/</kbd> 或 <kbd>S</kbd> 键，将打开一个输入框以输入搜索词。
输入一些关键词后，会实时显示匹配的章节和小节。

点击任何结果将会跳转到相应部分。
上箭头和下箭头键可以用来导航搜索结果，回车键将打开高亮部分。

加载搜索结果后，匹配的搜索词将在文本中高亮显示。
点击一个高亮的单词或按下<kbd>Escape</kbd>键将取消高亮显示。

## 代码块

mdBook 书籍通常用于编程项目，因此支持高亮代码块和代码示例。
代码块可能包含几种不同的图标以与它们进行交互：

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
| <i class="clip-button"></i> | 复制代码块到本地剪贴板，以便粘贴到其他应用程序中。 |
| <i class="fas fa-play"></i> | 对于 Rust 代码示例，这将执行示例代码并在示例下方显示编译输出（参见 [playground]）。 |
| <i class="fa fa-eye"></i> | 对于 Rust 代码示例，这将切换“隐藏”行的可见性。有时，较大的示例会隐藏与正在说明的内容无关的行（参见 [hiding code lines]）。 |
| <i class="fas fa-clock-rotate-left"></i> | 对于 [可编辑代码示例][editor]，这将撤销您所做的任何更改。 |

这里是一个例子：

```rust
println!("你好，世界！");
```

[编辑器]: ../format/theme/editor.md
[代码 playground]: ../format/mdbook.md#rust-playground
[隐藏代码行]: ../format/mdbook.md#hiding-code-lines