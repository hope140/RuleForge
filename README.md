# RuleForge

RuleForge 收集多个公开项目的代理分流规则，经过统一解析、规范化、去重和冲突裁决后，生成 Quantumult X 与 Mihomo 可以使用的分类规则。

项目只处理公开规则及其生成过程，不提供节点订阅，也不保存账号、Cookie、Token、证书或私钥。

## 输出内容

### Quantumult X

- [已裁决分类规则](outputs/quantumult-x/categories/safe/)用于远程分流。每条规则都带有策略列。
- [候选分类规则](outputs/quantumult-x/categories/candidates/)保留去重后的候选项，其中包括发生过冲突、最终可能被排除的规则。
- [远程过滤器片段](outputs/quantumult-x/filter_remote.safe.conf)按业务优先级引用各分类文件。
- [完整配置模板](profiles/quantumult-x/config.example.conf)沿用既有 Quantumult X 模板，已移除节点订阅和私有证书内容，可直接导入后补入自己的节点。
- [构建摘要](outputs/quantumult-x/build.json)记录来源哈希、规则数量和裁决统计。
- [冲突报告](outputs/quantumult-x/conflicts.md)记录冲突内容、处理结果和裁决原因。
- [Curation 报告](outputs/quantumult-x/curation.json)记录共享基础设施排除项和业务分类纠正。
- [审计报告](outputs/quantumult-x/audit.json)记录共享基础设施根域的 risk 项。
- [跨分类优先规则](outputs/quantumult-x/priority-overrides.safe.list)承载分类文件顺序无法表达的具体规则优先级。
- [优先规则预览](outputs/quantumult-x/priority-preview.md)用实际 first-match 样例列出审计判断与当前路由不一致的规则；当前模板不会引用这些候选规则。
- [AI Curation 清单](curation/ai.drop.list)记录可审计的排除项。

### Mihomo

- [已裁决 Classical 规则](outputs/mihomo/categories/safe/)不包含策略列，具体策略由配置中的 `RULE-SET` 指定。
- [候选分类规则](outputs/mihomo/categories/candidates/)用于审阅合并和裁决前的候选项。
- [Rule Provider 片段](outputs/mihomo/rule-providers.safe.yaml)包含 29 个业务分类及按策略拆分的远程 `priority-*` 优先覆盖规则提供者。
- [路由规则片段](outputs/mihomo/rules.safe.yaml)按业务优先级引用 `priority-*` 与 29 个业务 Rule Provider。遇到无法按策略分组的优先规则时，整组保留原内联顺序。
- [通用配置示例](profiles/mihomo/config.example.yaml)提供双订阅、地区测速组和业务策略组。
- [构建摘要](outputs/mihomo/build.json)与[冲突报告](outputs/mihomo/conflicts.md)记录 Mihomo 来源的构建结果。
- [Curation 报告](outputs/mihomo/curation.json)记录共享基础设施排除项和业务分类纠正。
- [审计报告](outputs/mihomo/audit.json)记录共享基础设施根域的 risk 项。
- [优先规则预览](outputs/mihomo/priority-preview.md)用 Mihomo 当前 Rule Provider 顺序模拟实际命中；当前模板不会引用这些候选规则。
- [AI Curation 清单](curation/ai.drop.list)记录可审计的排除项。

## Quantumult X 配置示例

升级时请同时合入 [QX 的策略、DNS 和远程过滤器](profiles/quantumult-x/README.md#更新已有配置)或 [Mihomo 的策略组、规则提供者和路由](profiles/mihomo/README.md#规则更新)。仅刷新远程列表不会改变地区筛选、空组处理和 DNS 设置。保留自己的节点订阅与本地证书。

下载 [完整 Quantumult X 配置模板](profiles/quantumult-x/config.example.conf) 后，在 `[server_remote]` 或客户端的节点管理中加入自己的订阅。模板的策略组、DNS、远程重写、本地规则、定时任务和 MITM 分区沿用既有实际模板；公共文件不包含节点订阅、账号信息或本地证书材料。

模板每天刷新 29 个分类规则文件及跨分类优先规则。使用旧配置时，先按新版模板同步「苹果直连」「微软服务」「微软下载」「游戏商店」和「游戏下载」策略，再合入[远程过滤器片段](outputs/quantumult-x/filter_remote.safe.conf)，删除旧「海外抖音」「Spotify」策略及旧 TikTok 过滤器引用。具体合入位置见 [QX 模板说明](profiles/quantumult-x/README.md)。

## Mihomo 配置示例

下载 [`profiles/mihomo/config.example.yaml`](profiles/mihomo/config.example.yaml) 后，将 `proxy-providers` 下两个 `url` 的完整值替换为自己的订阅地址，包括占位地址的 `https://example.invalid/` 前缀。

```yaml
https://example.invalid/REPLACE_WITH_SUBSCRIPTION_1
https://example.invalid/REPLACE_WITH_SUBSCRIPTION_2
```

模板默认只监听本机，`secret` 为空，TUN 与 IPv6 关闭，DNS 使用 Fake-IP 与 `cache-algorithm: arc`。模板启用 `geodata-mode: true` 与 GeoSite/GeoIP 数据库（24 小时自动更新），使 `GEOSITE,private`、`GEOSITE,cn` 及 `GEOIP,CN`、`GEOIP,CN-WITHOUT-BGP`、`GEOIP,GOOGLE`、`GEOIP,NETFLIX` 等多标签规则均可稳定命中。Proxy Provider 节点 UDP 默认显式关闭，确认服务端支持后再按 provider 开启。业务策略组排在地区测速组之前（`AI` 与 `苹果服务` 默认首选 `美国节点`，`苹果直连` 默认 `DIRECT`，地区测速容差 `tolerance: 50`），保留订阅原始节点名称，策略组图标主要来自 Orz-3 mini，两个游戏组及苹果直连/微软下载使用 Koolson Qure 彩色图标。完整使用说明见 [Mihomo 模板说明](profiles/mihomo/README.md)。

Mihomo 的 29 个分类和 4 个优先规则集均指向本仓库 `main` 分支，每 86400 秒刷新一次；GeoIP 与 GeoSite 数据也按 24 小时自动更新。Quantumult X 完整模板中的远程规则和重写资源同样统一为每日刷新。

## 业务分类

| 分类 | 策略 | 用途 |
| --- | --- | --- |
| `reject`、`privacy` | `reject` | 广告、跟踪和隐私规则 |
| `alipay`、`wechat` | `direct` | 支付宝与微信直连 |
| `china-services` | `direct` | 国内电商、地图、出行和常用服务 |
| `china-streaming` | `direct` | 哔哩哔哩、优酷、爱奇艺和 AcFun |
| `china-direct`、`direct-exception` | `direct` | 国内直连与明确的直连例外 |
| `ai` | `AI` | OpenAI、Claude、Gemini、Copilot、Windsurf、Cursor、Perplexity、Grok 等 AI 服务（默认首选美国节点） |
| `apple-cn` | `苹果直连` | Apple 国内 CDN、App Store/iOS 更新与云上贵州（`icloud.com.cn` / `icloud.cn`），默认直连 |
| `apple` | `苹果服务` | Siri、搜索、Apple Music、Apple Intelligence、iCloud Private Relay、Apple TV+ 与 Apple News |
| `google-voice` | `美国节点` | Google Voice |
| `google` | `谷歌服务` | Google 相关服务 |
| `microsoft-download` | 微软下载 | 微软商店及复用同一内容域名的 Windows 下载，默认直连 |
| `microsoft` | 微软服务 | Microsoft、OneDrive、微软商店和 Xbox 的非下载服务，默认跟随全球加速 |
| `cloud` | `全球加速` | Dropbox、MEGA 等云服务 |
| `social` | `全球加速` | Twitter、Facebook、Instagram、Discord 等社交服务 |
| `developer` | `全球加速` | GitLab、Docker、Figma、Notion、npm 等开发者服务 |
| `github` | `GitHub` | GitHub 相关服务 |
| `spotify` | 国际媒体 | Spotify 保留规则来源，不再单列策略组 |
| `telegram` | `电报代理` | Telegram |
| `youtube` | `YouTube` | YouTube |
| `netflix` | `Netflix` | Netflix |
| `game-store` | 游戏商店 | Steam 商店、社区网页及 Epic 商店、账户、启动器和游戏库服务，默认跟随全球加速 |
| `game-download` | 游戏下载 | Steam、Epic、Xbox、PlayStation、Nintendo、Blizzard、EA 专用内容下载域名、Steam 客户端更新和两个腾讯游戏更新主机，默认直连 |
| `china-media` | `港台番剧` | 国内及港台媒体补充规则 |
| `global-media` | `国际媒体` | 国际流媒体 |
| `proxy-exception` | `全球加速` | 明确的代理例外 |
| `proxy` | `全球加速` | 全球代理兜底 |

Mihomo 模板在 AI 规则后使用 `GEOSITE,openai,AI` 覆盖官方 OpenAI 域名，再处理其他业务和代理规则；最后使用 `GEOSITE,cn,DIRECT` 作为中国域名兜底，再依次使用不带 `no-resolve` 的 `GEOIP,CN,DIRECT` 与 `GEOIP,CN-WITHOUT-BGP,DIRECT` 兜底识别未收录在 `GEOSITE,cn` 中的中国大陆 IP 站点（含未在全球公网 BGP 宣告的大陆二级运营商/PCDN/专网 IP；前面 29 个分类规则集中的 IP/ASN/GeoIP 规则均保持 `no-resolve`）。

Steam 客户端登录和维持会话使用的 `cmp*.steamserver.net` 和 `ext*.steamserver.net` 通过 `direct-exception` 直连。网页登录与社区随「游戏商店」，内容下载与客户端更新随「游戏下载」。

微软下载只新增 `dl.delivery.mp.microsoft.com` 及其子域。微软商店与 Windows 更新共用此 [下载域名](https://learn.microsoft.com/windows/privacy/windows-11-endpoints-non-enterprise-editions)，用到该域名的 Windows 更新也走「微软下载」。Xbox 走这个域名时同样适用；[已明确用途的游戏下载主机](sources/local/custom/game-download.list)归入「游戏下载」，不把整个 Xbox 域名或登录、联机划入直连。TikTok 不再有独立策略，按其他适用规则和兜底处理。

Windows 联网检测域名 `msftconnecttest.com` 和 `msftncsi.com` 在两端直连。仅 `p2pupdate.gamedl.qq.com`、`p2pupgrade.gamedl.qq.com` 两个腾讯更新主机从 AWAvenue 拦截项转入「游戏下载」。其余 PCDN 拦截保持原样。Mihomo 在拒绝与隐私规则之后优先直连 12 个专用 Windows 下载进程，普通浏览器仍按业务域名分流。

## 生成过程

规则按业务用途分类，同一个分类可以同时包含域名、IP 段等不同规则类型。目标渲染器负责把统一规则模型转换为客户端语法，不改变分类和策略。

每次构建依次执行以下步骤。

1. 拉取来源并更新缓存。
2. 按来源格式解析为统一规则模型。
3. 合并同一业务分类中的多个来源。
4. 应用可审计的 Curation 规则，排除共享云厂商 ASN 和通用 SaaS 根域。
5. 规范化规则并删除完全重复的内容。
6. 检查语义重叠和策略冲突。
7. 按安全策略、显式业务 override、规则具体程度、业务分类语义、同分类来源优先级和稳定 fallback（仅用于 semantic overlap 排序）进行裁决，并以最终目标客户端会实际匹配的语义为准。
8. 对仍然存活的跨分类重叠构造域名或 IP 样例，并按最终分类顺序模拟实际 first-match。
9. 生成客户端规则、构建摘要、冲突报告、Curation 报告和不生效的优先规则预览。

冲突裁决会处理域名关键词、通配符和 CIDR 重叠。裁决顺序为 `security > explicit override > specificity > category semantics > same-category source preference > fallback`。完全相同的 selector 只有在存在安全、显式业务或 category preference 时才选择一个结果，否则保持 unresolved；fallback 只用于 semantic overlap 的 first-match 排序。普通 `direct` 不覆盖 `reject`，只有明确的 `direct-exception` 才允许这样做。共享云厂商和 SaaS 根域会进入审计风险清单，专用业务分类通常为 high、宽泛策略分类为 medium；更具体的业务 hostname 不因位于同一根域而被一并标记。

跨分类优先规则会同时纳入必须排在其前面的业务规则，并按裁决约束排序，避免提升一条规则时反过来遮挡已有业务归属。`direct-exception`、`reject`、`privacy` 安全分类仍固定排在优先文件之前；业务约束存在循环、无法生成一致顺序时，构建失败并保留旧输出。

`categories/candidates/` 用于检查候选规则，`categories/safe/` 才是提供给客户端的已裁决版本。

`priority-preview.json` 和 `priority-preview.md` 只用于观察潜在路由变化。预览会过滤已经被其他冲突淘汰的规则；精确域名、更窄后缀或 CIDR 等可以构造可靠样例的差异会列为候选，关键词及受到第三条规则干扰的关系继续标记为待审阅。Apple 国内 CDN 和云上贵州使用「苹果直连」，Siri、搜索、Apple Music 和云端中继使用「苹果服务」。审计分别检查两组的实际命中，明确的拒绝与直连例外仍然优先。预览文件不会被完整模板或远程片段引用。

## 规则来源

当前活跃上游为 [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)（AI、Apple CN、GitHub、Telegram、YouTube、Netflix、Spotify 每日更新域名集）、[TG-Twilight/AWAvenue-Ads-Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule)（秋风广告规则）、[ConnersHua/RuleGo](https://github.com/ConnersHua/RuleGo) 与 [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)，并保留已归档的 [Blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script) 列表作为存量多类型覆盖基础。本地补充统一归档在 [`sources/local/custom/`](sources/local/README.md)（主动维护）与 `sources/local/continuity/`（历史迁移基线）中。

保留已审阅的本地补充和既有策略。NPM 使用上游的 Npmjs 分类；Copilot 仅纳入明确的服务端点。换源不改订阅地址。详细说明见[来源迁移与验证](docs/source-recovery-2026-11-30.md)。

Quantumult X 与 Mihomo 使用两份独立清单。两份清单保持相同的 29 个业务分类和策略边界，各自采用适合目标客户端的上游格式，生成结果不会互相作为输入。`oaistatsig.com` 等常用补充已统一维护在 `sources/local/custom/ai.list` 中。

- [Quantumult X 来源清单](sources/quantumultx.yaml)
- [Mihomo 来源清单](sources/mihomo.yaml)
- [来源字段与冲突优先级](sources/README.md)
- [Quantumult X 输出说明](profiles/quantumult-x/README.md)
- [处理架构](docs/architecture.md)
- [回归测试说明](tests/README.md)

## 本地构建

需要 Python 3.11 或更高版本。生成器只使用 Python 标准库，不需要安装第三方 Python 包。

```powershell
python tools/ruleforge.py lint --manifest sources/quantumultx.yaml
python tools/ruleforge.py lint --manifest sources/mihomo.yaml
python tools/ruleforge.py build --manifest sources/quantumultx.yaml --refresh --fail-on-conflict
python tools/ruleforge.py build --manifest sources/mihomo.yaml --refresh --fail-on-conflict
python tools/ruleforge.py sync-qx-profile
python tools/ruleforge.py sync-qx-profile --check
python tools/ruleforge.py sync-mihomo-profile
python tools/ruleforge.py sync-mihomo-profile --check
python -m unittest discover -s tests -v
```

带有 `--refresh` 的构建会访问上游来源；使用 `--offline` 可复用已有缓存进行本地验证，缓存缺失时直接失败。清单缺少有效来源、字段重复或分类策略不一致时，lint 和构建都会失败。任一来源抓取失败、没有解析出规则、出现解析异常、不受支持的规则类型或在 `--fail-on-conflict` 下仍有未决冲突时，构建会失败。生成过程先写入同盘暂存目录，全部检查和渲染成功后才替换正式输出；失败构建不会覆盖上一次可用结果。

## 更新前预检

有仓库写权限时，可在 GitHub 仓库的 **Actions → RuleForge 更新预检 → Run workflow** 手动运行。运行摘要会显示对比的两个提交，以及 Quantumult X 和 Mihomo 的预检结果；也可从 Artifacts 下载 Markdown 报告。它以运行开始时检出的 `main` 规则作为已发布基线，使用所选分支的生成代码刷新上游。此入口独立于定时更新，不提交或发布规则。GitHub 要求该工作流先存在于默认分支，才会提供首次手动运行入口。

先更新本地分支，使 `outputs/` 对应已发布基线，然后在仓库根目录运行：

```powershell
python tools/ruleforge.py preflight --report preflight.md
```

命令在临时目录刷新 Quantumult X 和 Mihomo，比较来源哈希、来源条目数、候选及安全分类规则，以及两端生成路由。报告显示每个变动文件的增删条目数，也会标记只调整顺序、文件缺失、无规则条目和骤减（至少减少 10 条且降幅至少 30%）。注释、空行、生成时间和缓存标记不计入变更。

省略 `--report` 会打印到终端；指定的报告文件必须尚不存在。用 `--candidate /path/to/generated-outputs` 可直接比较另一份已生成的输出，无需联网；用 `--baseline` 可指定另一份基线。预检不覆盖规则、不提交、不发布，也不会改变定时更新。上游刷新、构建或比较失败时返回非零，并在报告中标出无法比较的平台；数量提示供人工复核。生产更新还会独立检查规则数量。

## 自动更新

[Update proxy rules](.github/workflows/update-rules.yml) 每天在 UTC 2 时 17 分运行，对应中国时间 10 时 17 分。也可以从 GitHub Actions 页面手动触发。

工作流先构建两端规则，同步模板并运行回归测试。Mihomo 内核先检查完整模板，再用生成的 Provider 和路由片段启动独立实例。实例从本地 HTTP 服务读取本次构建的规则，逐分类核对实际载入条数和缓存内容，并验证 AI、29 个分类与优先规则集组合的 DNS 行为（所有 IP / ASN / GeoIP 规则统一带 `no-resolve` 且 CIDR 均已规范化为网络地址）。检查通过后才提交生成结果与模板。单纯的生成时间和缓存状态变化不会产生提交。

生产工作流会在两端构建后，从本次检出的 `main/outputs` 比较已发布和候选的来源条目数、安全分类规则数和优先规则总数。优先文件缺失、条数不符、订阅失效或 Mihomo 优先路由与摘要不符时停止发布。仍启用的来源、仍生成的安全分类或任一端的优先规则总数减少至少 10 条且降幅至少 30%，或由非空变空，都会阻止本次发布。缺少构建摘要、应生成的安全分类文件未落盘或文件与记录条数不符时，同样停止发布。双端均无历史产物时会校验首次生成的候选目录。清单新增、移除或停用的来源，以及随清单移除的安全分类，会单独列出。保留的来源 ID 和分类仍会检查降幅。

被拦时，在对应 Actions 运行的 **Check for rule loss before publishing** 步骤或 Summary 查看客户端、来源 ID 或分类名，以及变更前后的条数。确认属于有意的大幅减少后，可审阅并提交对应的重新生成产物作为新基线。也可在本地用 `python tools/ruleforge.py check-release --baseline /path/to/published/outputs --candidate outputs` 复查。

CI 使用固定版本的 Mihomo v1.19.30，并校验下载文件的 SHA256。内核检查通过后，工作流会按刚发布的提交 SHA 下载 29 个 Mihomo、29 个 Quantumult X 规则文件、QX 远程过滤器及优先规则、Mihomo 路由片段、两端完整模板和两套优先规则预览，与本地构建结果逐字节比对；同时确认 `main` 分支公开地址仍可读取。

## 使用边界

- 上游规则可能出现误判、遗漏、更新延迟或地址失效。使用者需要结合自己的网络环境测试。
- 静态测试和 Mihomo 内核配置检查只能证明文件格式与引用关系成立，不能代替真实客户端、节点、DNS 和业务页面验收。
- Quantumult X 与 Mihomo 使用独立上游清单，同名分类的覆盖数量和客户端行为可能不同；切换客户端后应分别验收常用域名。
- 规则内容的许可、署名和转载要求以上游项目说明为准。本项目不主张拥有上游规则的原创权。
- 请遵守所在地法律、组织网络规定和目标服务条款，不要将本项目用于违法或未经授权的用途。
- 正式使用前应保留原配置，以便出现问题时回退。

## 致谢

感谢以下公开规则项目及其维护者。

- [MetaCubeX/meta-rules-dat](https://github.com/MetaCubeX/meta-rules-dat)（活跃 GeoSite / GeoIP 规则来源）
- [TG-Twilight/AWAvenue-Ads-Rule](https://github.com/TG-Twilight/AWAvenue-Ads-Rule)（活跃广告拦截规则来源）
- [Blackmatrix7/ios_rule_script](https://github.com/blackmatrix7/ios_rule_script)（已归档，存量多类型规则基线）
- [ConnersHua/RuleGo](https://github.com/ConnersHua/RuleGo)
- [ACL4SSR/ACL4SSR](https://github.com/ACL4SSR/ACL4SSR)
- [MagicRule](https://github.com/magical404/MagicRule)
