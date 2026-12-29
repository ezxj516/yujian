# 玉简

「玉简」是**总工办报表系统**的 AI 技能文档 —— 修仙世界里功法、名录、账册皆刻玉简;这里是那份"刻着全部命令与契约的玉简"。

装上它的 agent 就能通过 `report` 命令(或 §5.9 的 curl 直调)操作地质项目月报、内审 BPM、科研成果、情报日报、标准/法规库、培训台账等模块。

**本仓库是玉简正文的唯一真源。**

## 它怎么到用户手上

```
本仓库 SKILL.md  ← 唯一真源(在这改)
      │
      │  report-system 定时自动拉取(+ 手动触发)
      ▼
ezxj516/report-system: web/audit_assets/audit-report-skill.md  ← 自动同步的镜像
      │
      ├─→ GET <管理员提供的 HTTPS 服务地址>/api/v1/skill/download → 外部 agent 下载
      └─→ bash scripts/install_skill.sh                        → 装到本机技能目录
                    │
                    └─→ report skill update                     → CLI 一键跟上
```

链路上**只有这一处是人写的**,下游全是产物。改这里,别改下游。

公开文档不公布实际服务地址。首次接入请使用管理员提供的 HTTPS 服务地址；已配置 CLI 的用户沿用现有 `base_url`。

> 2026-10-12 之前真源在 `report-system` 仓库里;外移到本仓库是为了让玉简的迭代节奏和报表系统主体解耦。

## 怎么改

1. 改 `SKILL.md`。
2. **递增 frontmatter 的 `version:`**(数字段格式,如 `4.6.0`)。下游靠它判断"谁的副本旧了",不升版本等于白改。
3. 提交到 `main`。CI 会跑结构校验(见下);过了之后 report-system 会自动同步。

规则上**不要把正文里的硬编码数字当权威** —— 枚举、必填、权重、费用一律以服务端 schema 端点为准(`report schema` / `report audit schema` / `openapi.json`)。正文只写路由与稳定契约。

## 校验

`.github/workflows/validate.yml` 在每次 push / PR 上跑 `.github/validate_skill.py`,拦这些:

- **薄存根** —— `version: *-stub` 或正文含「本文件为存根」。历史上发生过一次:正文被搬到仓库外,仓库只剩 33 行存根,于是下载端下发了个空壳。
- **frontmatter** —— 必须有 `name` / `description` / `version`,且 version 是数字段。
- **板块完整性** —— §5 能力地图的 14 个板块 + §6/§7/§8 必须齐全(少一个,下载方的 agent 就少一块能力地图)。
- **权威指向** —— 正文必须指向 `openapi.json` / `/audit/schema` / `outcomes/schema`。
- **无个人机器路径** —— `/Users/`、`~/Projects/`、`D:\` 之类对下载方是噪音。
- **行尾必须 LF**(见下)。

## 行尾:必须是 LF

`SKILL.md` 的**原始字节**在链路上被逐字比对:

- report-system 的 `tests/test_skill_doc.py` 断言「`/api/v1/skill/download` 下发的字节 == 仓库镜像字节」;
- CLI 的 `report skill check` 用原始字节判 `in_sync`。

所以行尾一变就炸。真实故障:Windows 上 `core.autocrlf=true` 把检出转成 CRLF,导致本机副本

1. 与线上哈希对不上,`report skill check` 永远报"需要更新";
2. `skill_cli._version()` 的多行正则 `$` 不匹配 `\r` 与 `\n` 之间,整段失配,**版本被读成 None**,报「本机 vNone」—— 看着像工具坏了。

本仓库用 `.gitattributes` 钉死 `* text=auto eol=lf`,CI 再兜一道。带 CR 提交会被拒。

## 相关

- 下游平台:[`ezxj516/report-system`](https://github.com/ezxj516/report-system)(私有)—— 服务端实现、CLI、自动同步工作流都在那里
- 给 agent 读的补充材料:`report-system` 仓库内的 `AGENTS_USING.md`(权限矩阵、业务规则深水区、待办中心/站内信、稳定错误码枚举)
