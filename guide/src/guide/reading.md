# Reading books

本章介绍了如何与由 mdBook 生成的书籍进行交互。  
这假设你正在阅读的是 HTML 格式的书籍。  
对于其他输出格式（如 PDF），选项和格式会有所不同。

一本书由*章节*组成。
每个章节是一个独立的页面。
章节可以嵌套成一个子章节的层次结构。
通常，每个章节会被组织成一系列*标题*，以细分章节内容。

## Navigation

书籍章节导航有几种方法。

左侧的**侧边栏**提供了一个所有章节的列表。
点击任何一个章节标题将会加载对应的页面。

如果窗口太窄，侧边栏可能不会自动显示，尤其是在移动设备上。在这种情况下，可以点击页面左上角的菜单图标（三个水平条）来打开或关闭侧边栏。

页面底部的**箭头按钮**可用于导航到上一章或下一章。

键盘上的**左右箭头键**可用于导航到上一章或下一章。

## Top menu bar

页面顶部的菜单栏提供了一些用于与书籍进行交互的图标。  
显示的图标将取决于书籍生成时的设置。

| 图标 | 描述 |
|------|-------------|
| <i class="fas fa-bars"></i> | 打开和关闭章节列表侧边栏。 |
| <i class="fas fa-paintbrush"></i> | 打开一个选择不同颜色主题的选项器。 |
| <i class="fas fa-magnifying-glass"></i> | 打开一个搜索栏，用于在书中搜索。 |
| <i class="fas fa-print"></i> | 指示网络浏览器打印整本书。 |
| <i class="fab fa-github"></i> | 打开一个链接，指向托管书籍源代码的网站。 |
| <i class="fas fa-pencil"></i> | 打开一个页面，可以直接编辑你当前正在阅读的页面的源代码。

点击菜单栏会将页面滚动到顶部。

## Search

每本书都有一个内置的搜索系统。
在菜单栏中点击搜索图标 <i class="fas fa-magnifying-glass"></i>，或在键盘上按下 <kbd>/</kbd> 或 <kbd>S</kbd> 键，将打开一个输入框用于输入搜索词。
输入一些关键词后，会实时显示匹配的章节和小节。

点击任何一个结果将跳转到对应的部分。
可以使用上箭头和下箭头键来浏览结果，按 Enter 键将打开高亮部分。

加载搜索结果后，匹配的搜索词将在文本中高亮显示。点击高亮的单词或按下<kbd>Escape</kbd>键即可移除高亮。

## Code blocks

mdBook 书籍通常用于编程项目，因此支持代码块和示例的高亮显示。
代码块可能包含多个不同的图标用于与之交互：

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
| <i class="clip-button"></i> | 将代码块复制到你的本地剪贴板，以便粘贴到其他应用程序中。 |
| <i class="fas fa-play"></i> | 对于 Rust 代码示例，这将执行示例代码并在示例下方显示编译器输出（参见 [代码沙盒]）。 |
| <i class="fa fa-eye"></i> | 对于 Rust 代码示例，这将切换“隐藏”行的可见性。有时，较大的示例会隐藏那些与当前说明不特别相关的内容（参见 [隐藏代码行]）。 |
| <i class="fas fa-clock-rotate-left"><i class="clip-button"> | 对于[可编辑的代码示例][编辑器]，这将撤销你所做的任何更改。 |

Here's an example:

```rust
println!("Hello, World!");
```

[编辑器]: ../format/theme/editor.md
[代码沙盒]: ../format/mdbook.md#rust-playground
[隐藏代码行]: ../format/mdbook.md#hiding-code-lines
