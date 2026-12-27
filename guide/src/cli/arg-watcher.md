#### `--watcher`

用于确定文件何时发生变化的不同后端。

* `poll`（默认）--- 通过每隔一秒扫描文件系统来检查文件修改。
* `native` --- 使用操作系统的原生设施在文件发生变化时接收通知。
  这可能具有较低的持续开销，但可能不如基于 `poll` 的监视器可靠。更多信息请参阅以下问题：[#383](https://github.com/rust-lang/mdBook/issues/383) [#1441](https://github.com/rust-lang/mdBook/issues/1441) [#1707](https://github.com/rust-lang/mdBook/issues/1707) [#2035](https://github.com/rust-lang/mdBook/issues/2035) [#2102](https://github.com/rust-lang/mdBook/issues/2102)
