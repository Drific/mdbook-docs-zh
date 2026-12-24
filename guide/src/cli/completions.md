# The completions command

completions命令用于为一些常见的shell生成自动补全功能。
这意味着当你在shell中输入`mdbook`时，可以按下shell的自动补全键（通常是Tab键），它可能会显示有效的选项，或者完成部分输入。

首先需要为您的 shell 安装补全功能:

```bash
# bash
mdbook completions bash > ~/.local/share/bash-completion/completions/mdbook
# oh-my-zsh
mdbook completions zsh > ~/.oh-my-zsh/completions/_mdbook
autoload -U compinit && compinit
```

该命令会为给定的 shell 打印一个补全脚本。
运行 `mdbook completions --help` 可以查看支持的 shell 列表。

补全文件的存放位置取决于你使用的 shell 和操作系统。如需了解如何放置脚本，请查阅你所使用 shell 的文档。