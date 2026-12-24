#### `--watcher`

有不同的后端用于确定文件是否已更改。

* `poll`（默认）--- 每秒扫描文件系统以检查文件修改情况。
* `native` --- 使用操作系统的原生功能来接收文件更改通知。
  这种方式可能具有更少的持续开销，但可能不如基于 `poll` 的监视器可靠。更多信息请参阅这些问题：[#383](https://github.com/rust-lang/mdBook/issues/383) [#1441](https://github.com/rust-lang/mdBook/issues/1441) [#1707](https://github.com/rust-lang/mdBook/issues/1707) [#2035](https://github.com/rust-lang/mdBook/issues/2035) [#2102](https://github.com/rust-lang/mdBook/issues/2102)