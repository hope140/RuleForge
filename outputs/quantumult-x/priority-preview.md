# RuleForge 优先规则预览

> 仅供审阅，当前模板和正式路由不会引用这些候选规则。

## 摘要

- 目标：`quantumult-x`
- 存活的跨分类重叠：702
- 实际策略不一致：6
- Apple 统一策略缺口：0
- 可自动生成的候选规则：4
- 仍需审阅：2
- 无法构造验证样例：0

## 候选优先规则

| 规则 | 分类 | 策略 | 可信度 | 证据数 | 验证样例 |
| --- | --- | --- | --- | ---: | --- |
| `host,googletraveladservices-cn.com,谷歌服务` | `google` | `谷歌服务` | medium | 1 | `googletraveladservices-cn.com` |
| `host,googletraveladservices.com,谷歌服务` | `google` | `谷歌服务` | medium | 1 | `googletraveladservices.com` |
| `host,ctldl.windowsupdate.com,全球加速` | `microsoft` | `全球加速` | medium | 1 | `ctldl.windowsupdate.com` |
| `host,officecdn.microsoft.com,全球加速` | `microsoft` | `全球加速` | medium | 1 | `officecdn.microsoft.com` |

## 未自动处理的差异

| 验证样例 | 预期策略 | 当前策略 | 关系 | 原因 |
| --- | --- | --- | --- | --- |
| `googletraveladservices-cn.com` | `reject` | `direct` | `host-keyword-overlap` | third-rule-interference / security-contract / high |
| `googletraveladservices.com` | `reject` | `direct` | `host-keyword-overlap` | third-rule-interference / security-contract / high |
