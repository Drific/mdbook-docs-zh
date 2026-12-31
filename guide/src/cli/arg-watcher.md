#### `--watcher`

有不同的后端用于确定文件何时发生更改。

* `poll`（默认值）--- 通过每秒扫描文件系统来检查文件修改。
* `native` --- 使用操作系统的原生设施，在文件更改时接收通知。
  这可能会带来较少的持续开销，但可能不如基于 `poll` 的监视器可靠。有关更多信息，请参阅这些问题：[#383](https://github.com/rust-lang/mdBook/issues/383) [#1441](https://github.com/rust-lang/mdBook/issues/1441) [#1707](https://github.com/rust-lang/mdBook/issues/1707) [#2035](https://github.com/rust-lang/mdBook/issues/2035) [#2102](https://github.com/rust-lang/mdBook/issues/2102)
