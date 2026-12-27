# completions 命令

completions 命令用于为一些常见的 shell 生成自动补全脚本。
这意味着当你在 shell 中输入 `mdbook` 并按下自动补全键（通常是 Tab 键）时，它会显示有效的选项或完成部分输入。

首先需要为你的 shell 安装自动补全脚本：

```bash
# bash
mdbook completions bash > ~/.local/share/bash-completion/completions/mdbook
# oh-my-zsh
mdbook completions zsh > ~/.oh-my-zsh/completions/_mdbook
autoload -U compinit && compinit
```

该命令会为给定的 shell 打印一个补全脚本。
运行 `mdbook completions --help` 查看支持的 shell 列表。

将补全脚本放置的位置取决于你使用的 shell 和操作系统。
请查阅你的 shell 文档以获取更多关于放置脚本位置的信息。
