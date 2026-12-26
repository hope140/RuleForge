# Mihomo 示例配置

[`config.example.yaml`](config.example.yaml) 是一份不含真实订阅和密钥的通用 Mihomo 配置。它使用两个订阅提供者，并引用本仓库生成的 29 个分类和 4 个优先规则集。

## 使用方法

1. 下载 `config.example.yaml`。
2. 将 `proxy-providers` 下两个 `url` 的完整值替换为真实订阅地址，包括占位地址的 `https://example.invalid/` 前缀。
3. 如果本机端口冲突，修改 `mixed-port` 或 `external-controller`。
4. 将配置导入 Mihomo 客户端，等待订阅、规则和 GeoSite 数据下载完成。
5. TUN 默认关闭，普通应用需要使用系统代理 `127.0.0.1:7890`；需要接管未配置代理的应用时，再按客户端权限开启 TUN。

只有一个订阅时，可以删除 `provider-2` 配置块，并把 `特殊节点` 的 `use: [provider-1, provider-2]` 改为 `use: [provider-1]`。地区组使用 `include-all: true`，会自动从现有 provider 中筛选节点。

## 默认设置

- `mixed-port` 使用 7890。
- 外部控制器只监听 `127.0.0.1:9090`。
- `secret` 为空。
- `allow-lan`、TUN 与 IPv6 默认关闭（TUN 开启时内置 `strict-route: true` 与 `any:53` / `tcp://any:53` 双协议 DNS 劫持）。
- DNS 使用 Fake-IP 模式与 `cache-algorithm: arc`，并配置 `direct-nameserver` 与包含 `geosite:private`、`geosite:connectivity-check`、Apple Push、Tailscale、NTP/STUN、游戏平台的 `fake-ip-filter`。
- `find-process-mode` 使用 `strict`，以支持规则中的 `PROCESS-NAME`。
- 策略选择和 Fake-IP 状态会保存。
- 启用 `geodata-mode: true`，使用 MetaCubeX 的 `geoip.dat` 与 `geosite.dat`，每 24 小时自动更新，确保 `GEOIP,CN`、`GEOIP,CN-WITHOUT-BGP`、`GEOIP,GOOGLE`、`GEOIP,NETFLIX`、`GEOIP,private` 等多标签规则均可稳定匹配。
- Proxy Provider 的节点 UDP 默认显式关闭（`override.udp: false`）。只有确认机场服务端和具体节点支持 UDP 后，才应改为 `true`；该设置会影响 provider 下的节点，不等于策略组本身的 UDP 标记。
- 本地私有域名/网段优先使用 `GEOSITE,private,DIRECT`、完整 IPv4/IPv6 私有段及 `GEOIP,private,DIRECT,no-resolve` 直连；`GEOSITE,cn,DIRECT` 位于明确代理规则之后，用于优先按域名覆盖常见中国站点；其后的末尾兜底 `GEOIP,CN,DIRECT` 与 `GEOIP,CN-WITHOUT-BGP,DIRECT` 刻意不带 `no-resolve`（与 QX 模板一致），分别覆盖全球 BGP 可见与未在全球 BGP 宣告的 APNIC 中国大陆 IP（如部分二级运营商、PCDN、游戏下载及政企专网节点），以便未被 `GEOSITE,cn` 收录的国内业务域名与纯 IP 连接仍可直连，同时前面 29 个分类规则集仍保持全量 `no-resolve`。
- 跨分类优先覆盖规则会按策略拆分为远程 `outputs/mihomo/priority/priority-*.list` Rule Provider，置于安全分类之后、业务分类 Rule Provider 之前，与全部 29 个分类一同自动每日刷新，避免在配置模板中展开大量内联规则。

控制器目前只允许本机访问。若要改成局域网或公网监听，应先设置随机密钥，并同时限制防火墙和访问来源。

## 策略组

业务策略组排在地区测速组之前。地区组从两个订阅中筛选香港、台湾、日本、韩国、新加坡和美国节点，`url-test` 容差设为 `tolerance: 50`（ms）避免频繁抖动切节点；「特殊节点」是全量手选组，包含匹配地区的节点、多地区节点和无地区标签的节点。英文地区短码按字母边界识别，支持 `HK01`、`US-01` 等编号标签；`Australia`、`Business` 等单词中的字母不会被当作地区短码。地区组使用 `url-test`，业务组再引用地区组。模板保留订阅原始节点名称，不额外添加前缀。

策略组主要使用 Orz-3 mini 的彩色图标。「苹果直连」「微软下载」「游戏商店」「游戏下载」使用 Koolson Qure 彩色图标，与 QX 一致。地区测速要求健康检查返回 HTTP 204。六个地区组可识别国旗、常用中英文城市名及编号短码。地区组与「特殊节点」使用 [`empty-fallback: REJECT`](https://wiki.metacubex.one/config/proxy-groups/#empty-fallback)。筛选结果为空时会拒绝连接，可在业务策略中改选有节点的地区。空组保护只处理没有候选节点的情况。

「AI」与「苹果服务」默认首选「美国节点」；「苹果直连」「微软下载」和「游戏下载」默认直连；「微软服务」和「游戏商店」默认跟随全球加速。Spotify 跟随「国际媒体」，不再显示独立组。从旧版升级时，保留自己的订阅地址并更新完整模板；手工合并需同步策略组、Rule Provider 和路由规则，并删除旧「海外抖音」「Spotify」策略以及 TikTok Provider 和引用。

## 规则更新

模板引用 29 个业务分类 Classical 文本 Rule Provider 及按策略拆分的远程 `priority-*` 优先覆盖 Rule Provider，并额外加载 GeoIP/GeoSite 数据库。规则文件不带策略列，`rules` 中的 `RULE-SET` 负责把分类交给对应策略组；`priority-*` 优先规则集在安全分类之后、业务 Rule Provider 之前命中，`RULE-SET,ai,AI` 后紧跟 `GEOSITE,openai,AI`，用于覆盖 curated AI 清单之外的 OpenAI 域名；`GEOSITE,cn,DIRECT` 与末尾 `GEOIP,CN,DIRECT`、`GEOIP,CN-WITHOUT-BGP,DIRECT` 负责中国站点与纯 IP 兜底。构建时会将共享云厂商 ASN 和通用 SaaS 根域从 AI 分类中排除，并把宽泛共享根域写入 `outputs/mihomo/audit.json` 的风险清单，专用分类为 high、宽泛策略分类为 medium。

每个 Rule Provider 的刷新间隔为 86400 秒，也就是 24 小时。GitHub Actions 每天更新一次仓库中的规则文件，客户端按自己的刷新间隔重新下载。若订阅节点本身经过实测支持 UDP，再把对应 Proxy Provider 的 `override.udp` 从 `false` 改为 `true`，不能仅修改策略组的 UDP 标记。若不支持 UDP，应保持关闭，或对地区敏感的 UDP/443 流量明确阻止并使用 TCP fallback。

在 Windows 上，qBittorrent、aria2、Motrix、迅雷及其他指定下载程序通过 `priority-direct` 优先直连，包括访问 GitHub 和 Microsoft 时。拒绝与隐私规则仍排在前面。网盘、远程桌面及局域网工具继续使用后置的 `china-direct`。进程识别要求流量经过本机内核，单看远端设备转发过来的连接无法确定进程名。

维护仓库时，构建后执行 `python tools/ruleforge.py sync-mihomo-profile`，再执行同命令加 `--check` 检查一致性。同步会更新 `BEGIN/END RULEFORGE GENERATED PROVIDERS` 与 `BEGIN/END RULEFORGE GENERATED RULES` 两个托管区块，保留本地网络规则、末尾兜底、订阅、DNS 和策略组。同步前先按新版模板补齐 `rule-providers` 的托管标记与「苹果直连」等策略组。标记缺失、重复、反向或生成规则引用了缺失的规则集及策略组时，同步和 `--check` 都会报错并保留原文件。`--output` 可将组装结果写入另一文件供内核验证。

## DNS 与 TUN 边界

模板默认是普通系统代理模式，不会因为 `dns.enable` 就自动接管 Windows 的全部 DNS 请求。Fake-IP 在请求经 Mihomo DNS 解析时生效，`fake-ip-filter` 已排除局域网、NTP、STUN、Windows 联网检测以及运营商/网银认证域名；模板同时内置 `sniffer` 域名嗅探，便于在开启 TUN 或直连 IP 场景下按 TLS SNI / HTTP Host 还原域名分流。

模板用 `119.29.29.29` 与 `180.184.1.1` 引导解析，常规查询和代理节点域名解析均使用 `https://doh.pub/dns-query` 并以 `180.184.1.1` 作为冗余备选（不使用 AliDNS）。遇到海外 CDN 解析不佳、DoH 不可达或地区服务异常时，应按网络环境补充 `nameserver-policy`、`fallback` 或专用 DNS，不能只更换节点。

## 迁移范围

Quantumult X 的重写、MITM、脚本和定时任务没有迁入这份模板。Mihomo 内核检查通过只能证明配置格式、策略引用和 Rule Provider 引用有效，真实订阅、节点连通性、DNS 和客户端界面仍需单独测试。
