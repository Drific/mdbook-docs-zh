# completions命令

completions命令用于为一些常见的shell生成自动补全。
这意味着当你在shell中输入`mdbook`时，你可以按下shell的自动补全键（通常是Tab键），它可能会显示有效的选项，或者完成部分输入。

完成补全功能的第一步是为您的 shell 安装补全脚本：

```bash
# bash
mdbook completions bash > ~/.local/share/bash-completion/completions/mdbook
# oh-my-zsh
mdbook completions zsh > ~/.oh-my-zsh/completions/_mdbook
autoload -U compinit && compinit
```

该命令为给定的 shell 打印一个自动补全脚本。
运行 `mdbook completions --help` 查看支持的 shell 列表。

自动补全脚本的放置位置取决于你使用的 shell 和操作系统。
查阅你的 shell 的文档以获取更多关于放置脚本位置的信息。