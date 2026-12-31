# 阅读书籍

本章介绍如何与由 mdBook 生成的书籍进行交互。  
这里假设你正在阅读 HTML 书籍。  
对于 PDF 等其他输出格式，选项和格式会有所不同。

一本书被组织为多个*章节*。  
每个章节都是一个单独的页面。  
章节可以嵌套为子章节层级。  
通常，每个章节会被组织成一系列*标题*，以细分章节内容。

## 导航

有几种方法可以浏览书籍中的章节。

左侧的**侧边栏**提供所有章节列表。  
点击任意章节标题都会加载该页面。

如果窗口太窄，侧边栏可能不会自动显示，尤其是在移动设备上。  
在这种情况下，可以按下页面左上角的菜单图标（三条水平横线）来打开和关闭侧边栏。

页面底部的**箭头按钮**可用于导航到上一章或下一章。

键盘上的**左右方向键**可用于导航到上一章或下一章。

## 顶部菜单栏

页面顶部的菜单栏提供了一些用于与书籍交互的图标。  
显示的图标取决于生成书籍时的设置。

| 图标 | 说明 |
|------|-------------|
| <i class="fas fa-bars"></i> | 打开和关闭章节列表侧边栏。 |
| <i class="fas fa-paintbrush"></i> | 打开选择器以选择其他颜色主题。 |
| <i class="fas fa-magnifying-glass"></i> | 打开搜索栏以在书籍中搜索。 |
| <i class="fas fa-print"></i> | 指示 Web 浏览器打印整本书。 |
| <i class="fab fa-github"></i> | 打开一个链接，指向托管本书源代码的网站。 |
| <i class="fas fa-pencil"></i> | 打开一个页面，以直接编辑你当前正在阅读页面的源代码。 |

点击菜单栏会将页面滚动到顶部。

## 搜索

每本书都有内置的搜索系统。  
按下菜单栏中的搜索图标 <i class="fas fa-magnifying-glass"></i>，或按下键盘上的 <kbd>/</kbd> 或 <kbd>S</kbd> 键，会打开一个用于输入搜索词的输入框。  
输入一些搜索词会实时显示匹配的章节和小节。

点击任一结果都会跳转到对应小节。  
可以使用上下箭头键在结果中导航，按回车键会打开高亮显示的小节。

加载搜索结果后，匹配的搜索词会在文本中高亮显示。  
点击高亮词语或按下 <kbd>Escape</kbd> 键会取消高亮。

## 代码块

mdBook 生成的书籍常用于编程项目，因此支持对代码块和示例进行高亮。  
代码块可能包含几个不同的图标，用于与代码块交互：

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

| 图标 | 说明 |
|------|-------------|
| <i class="clip-button"></i> | 将代码块复制到你的本地剪贴板，以便粘贴到另一个应用程序中。 |
| <i class="fas fa-play"></i> | 对于 Rust 代码示例，这会执行示例代码，并在示例下方显示编译器输出（参见 [试验场]）。 |
| <i class="fa fa-eye"></i> | 对于 Rust 代码示例，这会切换“隐藏”行的可见性。有时，较长的示例会隐藏与正在演示的内容特别不相关的行（参见 [隐藏代码行]）。 |
| <i class="fas fa-clock-rotate-left"></i> | 对于[可编辑代码示例][编辑器]，这会撤销你做出的任何更改。 |

下面是一个示例：

```rust
println!("Hello, World!");
```

[编辑器]: ../format/theme/editor.md
[试验场]: ../format/mdbook.md#rust-playground
[隐藏代码行]: ../format/mdbook.md#hiding-code-lines
