# 本地规则补充

本目录按维护角色分为两个子目录，清单通过 `local:custom/<name>.list` 与 `local:continuity/<name>.list` 引用，均不访问网络，也不存放订阅或凭据。

## 目录结构

- `custom/`：长期主动维护的本地业务补充规则，按业务分类组织（如 `ai.list`、`apple-cn.list`、`apple.list`、`game-download.list`、`game-store.list`、`china-direct-mihomo-processes.list` 等），替代原清单中散落的单条 `inline:` 定义。
- `continuity/`：MagicRule 换源迁移时从历史已发布基线保留的覆盖补齐清单（只减不增；当新的活跃上游完全覆盖对应分类时逐步移除）。
