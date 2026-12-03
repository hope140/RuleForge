# RuleForge 优先规则预览

> 仅供审阅，当前模板和正式路由不会引用这些候选规则。

## 摘要

- 目标：`quantumult-x`
- 存活的跨分类重叠：703
- 实际策略不一致：6
- Apple 统一策略缺口：0
- 可自动生成的候选规则：0
- 仍需审阅：6
- 无法构造验证样例：0

## 候选优先规则

| 规则 | 分类 | 策略 | 可信度 | 证据数 | 验证样例 |
| --- | --- | --- | --- | ---: | --- |
| 无 |  |  |  | 0 |  |

## 未自动处理的差异

| 验证样例 | 预期策略 | 当前策略 | 关系 | 原因 |
| --- | --- | --- | --- | --- |
| `googletraveladservices-cn.com` | `reject` | `direct` | `host-keyword-overlap` | third-rule-interference / security-contract / high |
| `googletraveladservices.com` | `reject` | `direct` | `host-keyword-overlap` | third-rule-interference / security-contract / high |
| `googletraveladservices-cn.com` | `谷歌服务` | `direct` | `host-inside-host-suffix` | priority-insertion-ineffective / specificity / medium |
| `googletraveladservices.com` | `谷歌服务` | `direct` | `host-inside-host-suffix` | priority-insertion-ineffective / specificity / medium |
| `ctldl.windowsupdate.com` | `全球加速` | `direct` | `host-inside-host-suffix` | priority-insertion-ineffective / specificity / medium |
| `officecdn.microsoft.com` | `全球加速` | `direct` | `host-inside-host-suffix` | priority-insertion-ineffective / specificity / medium |
