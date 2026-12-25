# RuleForge 优先规则预览

> 仅供审阅，当前模板和正式路由不会引用这些候选规则。

## 摘要

- 目标：`quantumult-x`
- 存活的跨分类重叠：1196
- 实际策略不一致：5
- Apple 统一策略缺口：0
- 可自动生成的候选规则：0
- 仍需审阅：5
- 无法构造验证样例：0

## 候选优先规则

| 规则 | 分类 | 策略 | 可信度 | 证据数 | 验证样例 |
| --- | --- | --- | --- | ---: | --- |
| 无 |  |  |  | 0 |  |

## 未自动处理的差异

| 验证样例 | 预期策略 | 当前策略 | 关系 | 原因 |
| --- | --- | --- | --- | --- |
| `weather-analytics-events.apple.com` | `苹果服务` | `reject` | `nested-host-suffix` | third-rule-interference / value-category-contract / high |
| `gsp4-cn.ls.apple.com.edgekey.net` | `苹果服务` | `苹果直连` | `host-keyword-overlap` | third-rule-interference / value-category-contract / high |
| `probe-content.icloud.com.cn` | `苹果服务` | `苹果直连` | `host-keyword-overlap` | third-rule-interference / value-category-contract / high |
| `ctldl.windowsupdate.com` | `微软服务` | `direct` | `host-inside-host-suffix` | priority-insertion-ineffective / specificity / medium |
| `officecdn.microsoft.com` | `微软服务` | `direct` | `host-inside-host-suffix` | priority-insertion-ineffective / specificity / medium |
