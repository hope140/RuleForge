# 换源时保留的已发布选择器

基线：`4af5fcf9084ed158a77f4b2abc69cdf3b43c6c6a`。这些是 QX 和 Mihomo 原有已上线规则的精简补充，仍按原分组；没有新增整站后缀，也没有扩大原 IP 网段。此前通过固定 commit 远程自引用的 `ai`、`github`、`google`、`netflix`、`telegram` 连续性快照也已全部迁入本目录（对应 `restore-published-*`），不再远程拉取本仓库自身产物，并已剔除误判的本地探测域（`mshome.net`、`msftncsi.com`）与共享云 IP 段。具体背景见 [MagicRule 换源记录](../../docs/source-recovery-2026-11-30.md)。

`local:<文件名>.list` 只读取对应来源清单旁的 `local/` 目录。替换或删除其中一条前，应在两端对比已有分流，而不是只看规则条数。
