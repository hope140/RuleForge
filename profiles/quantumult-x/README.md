# Quantumult X 配置输出

这里存放 Quantumult X 的策略命名、规则顺序、完整配置模板和生成结果说明。

## 两种交付物

- [`config.example.conf`](config.example.conf) 是沿用既有实际 Quantumult X 模板整理的完整配置。策略组、DNS、远程重写、本地规则、定时任务和各配置分区均保留；`[server_remote]`、`[server_local]` 不携带节点，`[mitm]` 不携带本地证书材料。
- [`filter_remote.safe.conf`](../../outputs/quantumult-x/filter_remote.safe.conf) 是只包含 `[filter_remote]` 的规则片段，适合已经有完整配置、只想独立更新规则的用户。

完整模板中的 `[filter_remote]` 使用当前生成的分类顺序和 `update-interval=86400`，并在安全分类后、AI 分类前接入 `priority-overrides.safe.list`。该小文件只承载跨分类 specificity/业务 override 必须提前命中的规则，例如 Google 的 gvt1 子域；模板引用 29 个分类文件及 1 个跨分类优先规则文件。

维护示例配置时，构建后运行 `python tools/ruleforge.py sync-qx-profile` 同步整个 `[filter_remote]` 段，或加 `--check` 核对内容和顺序。若远程条目的 `force-policy` 依赖缺失的策略组，工具会列出组名并停止写入。兼容旧顺序的优先文件保留 Xbox 下载主机，防止旧版微软规则抢先命中。

## 更新已有配置

1. 先保留原有订阅和证书。合并新版 `[dns]` 与六个地区组的筛选表达式，并从示例配置的 `[policy]` 同步「苹果直连」「微软服务」「微软下载」「游戏商店」「游戏下载」策略，并将「AI」「苹果服务」首选调整为「美国节点」、地区测速 `tolerance` 调整为 `50`。删除旧「海外抖音」「Spotify」策略。
2. 按新版 `[filter_remote]` 同步分类引用和顺序，删除旧 TikTok 引用；Spotify 过滤器仍保留，但策略改为「国际媒体」，`proxy-exception` 统一指向「全球加速」。
3. 先检查「美国节点」能否选到可用节点，若为空请手动为 AI 与苹果服务选择有节点的地区。更新远程规则，用连接日志分别确认商店页面、Apple 国内 CDN/云上贵州、微软应用下载和游戏下载命中相应策略。共用微软下载域名的 Windows 更新也会命中「微软下载」。

两个游戏组与苹果直连、微软下载使用与 Mihomo 相同的 Koolson Qure 彩色图标。地区测速组识别国旗、常见城市名，并按字母边界识别 HK01、US-01 等短码，容差 `tolerance=50`，含多个地区标签的节点可在「特殊节点」手选。该组包含全部节点。

远程规则引用的策略名称如下。

- 苹果直连（默认直连）
- 苹果服务（默认美国节点）
- 港台番剧
- 国际媒体
- AI
- 谷歌服务
- GitHub
- 微软服务（默认跟随全球加速）
- 微软下载（默认直连）
- YouTube
- Netflix
- 游戏商店（默认跟随全球加速）
- 游戏下载（默认直连）
- 电报代理
- 美国节点
- direct
- reject
- 全球加速
- proxy（保留于手动策略选项，远程规则 `proxy-exception` 已统一指向「全球加速」）
- 兜底策略

## 分类文件顺序

生成的 `filter_remote.safe.conf` 使用以下优先级：

1. 明确的 `direct-exception`
2. `reject`、`privacy`
3. 跨分类优先规则
4. AI 与 Google Voice、YouTube、Netflix、Telegram 等专项服务
5. 开发者、GitHub、Apple、社交、Google、微软下载、微软服务、云服务、港台番剧和国际媒体（含 Spotify）
6. 游戏下载和游戏商店
7. 支付宝、微信、国内服务和国内影音直连规则
8. 代理例外和全球代理兜底

这是远程过滤器的业务优先级。跨分类 priority 文件只复制已经通过审计、但所在分类文件顺序无法表达的获胜规则，不改变分类文件的归属。完全相同 selector 的策略冲突按 `security > explicit override > specificity > category semantics > same-category source preference > fallback` 裁决；只有明确的 `direct-exception` 可以覆盖 `reject`。域名后缀、关键词、通配符和 CIDR 的 ordered overlap 会保留双方，并在审计报告中记录 first-match 约束。

分类文件使用 Quantumult X 原生的小写规则类型，并为每条规则保留完整的策略列。生成时会清理上游行尾注释，并过滤 Surge/Clash 专属选项，只保留当前配置使用的 QuanX 兼容选项。远程过滤器片段另外使用 `force-policy` 绑定分类策略；这样即使关闭资源解析器（`opt-parser=false`），规则也能直接导入。

单独的 `filter_remote.safe.conf` 输出只是 `[filter_remote]` 片段，不包含 `[policy]`、节点订阅、最终规则、DNS、重写或 MITM。导入前必须确认本地存在上面列出的策略名；`force-policy` 只对实际命中的远程资源生效，未命中的域名仍由本地其他规则和最终策略处理。所有 IP / ASN / GeoIP 分类规则均统一输出 `no-resolve`，避免命中前序业务 IP 规则时提前触发本地 DNS 解析。QX 没有 Mihomo 的 `GEOSITE,openai` 兜底，也没有 Mihomo 的 `GEOSITE,cn` 域名兜底，因此 `oaistatsig.com` 已作为 QX 专用补充规则登记；`geoip,GOOGLE`、`geoip,NETFLIX` 与末尾补充的 `geoip, cn-without-bgp, direct` 依赖增强版 GeoIP 库（如 Loyalsoldier `Country.mmdb`），使用默认 MaxMind 官方库时不会命中但也不影响其他规则。QX 规则文件也不能声明订阅节点的 UDP 能力；完整模板设置 `fallback_udp_policy = reject`，分流选中的代理节点不支持 UDP 转发时，该 UDP 连接会被拒绝。

完整模板在 `[dns]` 中启用了 `no-system`、`no-ipv6`、`prefer-doh3`，使用腾讯 `https://doh.pub/dns-query` 和 [360 公共 DoH](https://sdns.360.net/mobile/dnsPublic.html) 并发解析。按 [QX 官方配置说明](https://github.com/crossutility/Quantumult-X/blob/master/sample.conf)，开启 DoH 后仅保留指定域名的明文定向查询，通用的 `119.29.29.29` 和 `180.184.1.1` 只在停用加密 DNS 时生效。`dns_exclusion_list` 已扩展覆盖局域网、连通性检测、NTP、Tailscale 与网银/运营商认证域名。「谷歌服务」和「GitHub」默认首选「全球加速」，「AI」与「苹果服务」默认首选「美国节点」，「国际媒体」已包含「韩国节点」。节点订阅、服务器标签、mitm 配置和本地证书不进入公共生成模板。

微博重写使用本目录的 `weibo.snippet`，基于 fmz200/wool_scripts 的快照修改三条远程 `echo-response` 为 `reject-dict`，保留原匹配条件。该快照不会自动跟随上游更新；引用的外部脚本仍按原地址加载。来源、作者与许可见文件头及 `LICENSE.weibo`。现有配置需将 `[rewrite_remote]` 中的微博地址替换为模板中的地址，更新远程重写后生效。工具类的 BoxJS 重写因涉及本地持久化存储，公共模板默认关闭（`enabled=false`），请仅在确认信任来源脚本且确有需要时手动开启。
