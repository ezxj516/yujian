---
name: yujian
description: 玉简(report CLI)——总工办报表系统的命令行客户端。当用户说"玉简"或要查地质项目/提交月报/查填报率欠账、跑内审流程(建项/摇号派审/专家意见复核发号/评审费/待办)、管月锁、登记审核科研成果(论文/专利/奖励/平台/人才)、把情报日报/月报推送到平台、导出报表、检索或新增标准规范、检索或批量导入法规文件、管理账号部门、记录/查询培训台账与讲师费、上传/查找项目合同扫描件、上传/检索书籍、或要确认玉简自身是不是最新(检查/更新 skill 版本)时使用。无 CLI 环境时也可按第 5.9 节用 curl 直调 HTTP API。触发词:玉简、报表、月报、填报、内审、摇号派审、意见书、评审费、月锁、科研成果、论文、专利、情报日报、情报月报、日报上平台、推送日报、日报评论、评论、intel、报告期、填报窗口、周期、calendar、标准、规范、标准库、标准规范库、国家标准、行业标准、地调局标准、标准号、DZ_T、GB_T、法规、法规库、法规文件库、政策文件、矿业权文件、汇编、文号、上传、附件、导出、账号、部门、培训、培训台账、讲师费、讲课费、培训记录、合同、合同扫描件、合同件、商耘编号、书籍、教材、图书、看书、下载书籍、books、全院人员、人员信息、人员档案、员工档案、staff、科技成果简报、简报、月报简报、briefs、发总局、报总局、单位研发投入、玉简更新、更新玉简、玉简版本、检查更新、检查 skill、skill 更新、更新 skill、skill 版本、版本检查、自更新、每日检查、skill check、skill update、report CLI、curl、HTTP API、直调、限流、429。
version: 4.15.2
---

<!-- 唯一真源 = 本仓库(github.com/ezxj516/yujian)。本文件同一份正文走两条路下发:
       · GET /api/v1/skill/download  → 外部 agent(同事/第三方)下载
       · bash scripts/install_skill.sh → 装到本机技能目录(路径随运行时不同,见 §0)
     改玉简 = 改本文件并在本仓库提交;report-system 会定时自动拉取、同步那份镜像。
     ⚠️ 别直接改 report-system 的 web/audit_assets/audit-report-skill.md —— 它是**自动同步的镜像**,
        下次同步就被覆盖;那边 tests/test_skill_doc.py 只负责盯着镜像别被退回薄存根。
     ⚠️ 别直接改本机那份 SKILL.md —— 它同样是产物,下次安装会被覆盖。
     (2026-10-12 前真源在 report-system 仓库内,现已外移到本仓库) -->

# 玉简 — 报表系统命令行客户端

> 名字「玉简」(2026-09-04 管理员命名):修仙世界里功法、名录、账册、讯息皆刻玉简——查项目=翻玉简,报月报=更新玉简,情报上平台=玉简传讯。喊"玉简"即唤起本 skill。

> **两种用法,同一份文档、同一套契约**(本文件既随 CLI skill 分发,也由 `GET /api/v1/skill/download` 下发给外部 agent):
> - **装了 CLI**:按 §1~§5 用 `report` 命令;
> - **没有 CLI**(下载本文件的不一定是 Claude Code,可能只是普通 agent/脚本):按 **§5.9 无 CLI 直调 HTTP** 用 curl 打同一批端点。
>
> 两条路走的是同一个后端服务层,权限/状态机/月锁/审计完全一致——**别因为换了入口就以为规则不同**。

你通过 `report` 命令操作总工办报表系统。**权限、状态机、月锁、审计的唯一真源在后端服务层,CLI 只是入口——无法绕过。** 不确定的规则问服务端(`--help`/`schema`/`--dry-run`),不要在客户端复刻或猜测。

> **已完成接入配置的用户,开工第一件事:`report skill update`**(一条命令,见 §0)。首次接入先按 §1 配置管理员提供的 HTTPS 服务地址,无 CLI 则按 §5.9 配置地址。本文件是**产物**,以线上那份为准——不先同步,你可能正拿着已经变了的旧命令干活。

## 0. 接入第一件事:先把自己更新到最新(硬闸门,不要判断)

**平台下发的那份(= `GET /api/v1/skill/download`)是你要跟的版本**,随业务迭代不断更新——新命令、新端点、新红线最终都体现在它上面(它的上游是外部仓库 `ezxj516/yujian`,那里才是唯一真源)。你手上/本机的副本只是它的**产物,会落后**。

所以,**凡已完成 CLI 接入配置的用户,开工第一件事就是无条件执行下面这一条**,不要先去判断「我今天是不是已经看过了」「我这份是不是新的」——**判断本身就会让你跳过**:

```bash
report skill update    # 一条搞定:拉线上版比对,有更新就刷新本机副本(先备份成 SKILL.md.bak_<时间戳>)
                       # 一致则原样不动,打印「已经是最新」——所以重复跑没有代价
```

**刷新后重读本文再干活**:旧记忆里的命令可能已经变了。

**不用自己判断要不要更新** —— CLI 已内置防降级:本机版本**严格高于**线上时,`update` 会**拒绝写入并退出 4**
(那种情况是「本地领先」—— 部署还没跟上、或你正跟着开发改,覆盖等于降级),并提示你把这件事报告给管理员。
所以上面那条命令**可以无条件跑**;只有你**确认要以线上为准**时才加 `--force`。

只想比对、不写盘时(或要把结果交给别的程序判断)才用 `check`:

```bash
report skill check     # 只比对,不改本机
                       # 退出码 0=已是最新 / 3=有更新或本机未安装 / 4=本机领先(别更新,会降级) / 1=取线上失败
```

**没装 CLI、走 §5.9 curl 直调的人**:服务端会在你的**每个 JSON 响应**里带一个字段点你。
一旦看到下面这个,说明**你手上这份技能文档旧了** —— 先重新下载、读完,再继续:

```json
"_skill_stale": {
  "yours": "4.5.5",
  "current": "4.7.0",
  "how": "手上的技能文档已过期,请重新获取:GET /api/v1/skill/download…"
}
```

它是怎么认出来的:服务端**不问你版本**(旧文档根本不知道该报),而是记着**你上次是从
`/api/v1/skill/download` 这个下载口取走了当时哪个版本**。所以你重新取过一次,这个字段就
自己消失了 —— 反过来说:**只要它还出现,就说明你没更新**,别当噪音划过去。

⚠️ 重新下载只修**这一次会话**里你手上的这份。harness 里存着的那份技能文件仍然旧,
下次开新会话还会带上这个字段 —— 要根治,得让人把 harness 里那份换掉。

- 本机副本路径**随运行时不同,别照抄一个**:`report` CLI 的默认值是 `~/.claude/skills/yujian/SKILL.md`,
  那只是 **Claude Code 的约定**;别的运行时各有各的位置(实测见过 workbuddy 把技能装在项目级
  `.workbuddy/skills/yujian/SKILL.md`)。用 `--path` 或环境变量 `REPORT_SKILL_PATH` 指到
  **本运行时的实际位置**,别默认它就在 `~/.claude/` 下。
- ⚠️ **别往本机副本里加自己的元数据**(如 `installed_from`/`installed_at`):本机副本是**产物**,
  任何本地改动都会让比对**永远报「需要更新」**,而 `update` 一跑又把改动抹掉,来回打架。
  要记安装来源与时间,记在**你自己的项目 memory** 里,不要写进 SKILL.md。
- **只读任务怎么办**:上面两条都会写盘,做不了。此时用 §5.9 的纯 curl 支路把最新那份拉到 `/tmp`
  比对(**别覆盖本机那份,更别装进技能目录**),并在交付里说明本次用的是哪一版 —— 这比"没确认版本"强。
- **退出码 3 与 1 刻意分开**:只有 3 代表「该更新」,1 是网络或鉴权问题——所以
  `report skill check || report skill update` 这种连写不会把网络故障误当成版本落后。
- 端点**偶发 401 是已知现象**(有效 Key 也会中,重试 2~3 次即通);CLI 已内置这个重试,
  手工 curl 时自己重试几次即可。**持续** 401 才是真失效,那时才去 `report login`。
- **拿不到 Key 或网络不通时:明确告诉管理员「本次未能确认 skill 版本」**,别默认自己是最新的就硬干。
- 有仓库的人可以用 `bash scripts/install_skill.sh`(从仓库装)和 `--check`(只比对,不写);
  但对 agent 而言**线上端点才是准的**——仓库副本也可能落后于已部署版本。

**没有 CLI 的外部 agent**(纯 curl 调用):每次开工直接拉最新那份用即可,不必落地:

```bash
# 你没有 CLI,也就没有 ~/.report/config.json —— 那文件是跑过 `report login` 才存在的。
# 先将 REPORT_BASE_URL 设置为管理员提供的 HTTPS 服务地址(不含 /api/v1),并设置 RAK_KEY。
# 不要猜配置文件路径,不要将真实 Key 发往示例域名。
: "${REPORT_BASE_URL:?请先设置管理员提供的 HTTPS 服务地址}"
curl -fsS -H "Authorization: Bearer $RAK_KEY" \
  "${REPORT_BASE_URL%/}/api/v1/skill/download" -o /tmp/skill.latest.md
# 若本运行时已装了本技能,再和本机那份比一次(版本号 + 内容一起比:只比版本号会漏掉同版本内的修订)
diff -q /tmp/skill.latest.md "<你手上这份 SKILL.md 的路径>"
```

## 1. 前置

1. `report version` 应 ≥ `report 0.24.0`(skill 自省 `skill check/update` 需此版;立项登记库 `registers` 需 0.23.0;项目合同扫描件 `geo contract` 0.22.0 起;法规文件库 `regs` 0.21.0 起;书籍 `books` 0.30.0 起,论文原文下载 `fulltext-download` 0.31.0 起;全院人员 `staff` 0.33.0 起;标准库 `standards add` 0.20.0 起,calendar 0.19.0 起)。未装或过低则仓库根目录 `pip install -e cli/`(Python 3.10+,不做 exe)。
2. `report whoami` 能返回用户与角色即已登录。否则在网页**「个人设置 → API Key」**生成 `rak_` 开头的个人 Key,再 `report login`(交互式,Key 不回显)。
   - CLI 只收 API Key,不要索要或代填账号密码。配置存 `~/.report/config.json`(权限 600)。
   - `full` key 等同你本人全部角色;`read` key 只能读(写请求 403)。
3. 首次接入请向管理员获取本单位的 **HTTPS 服务地址**(不含 `/api/v1`),作为 `base_url` 配置。下方 `https://your-server.example.com` 仅为示例,必须替换为管理员提供的实际地址,**不得向示例域名发送真实 Key**。公网接入使用 HTTPS 加密通道,无需 SSH 隧道:
   ```bash
   # 示例：首次配置时替换示例域名与示例 Key
   report login --base-url https://your-server.example.com --api-key rak_xxxx
   ```
   - **已配置 CLI 的用户**沿用现有 `base_url`,无需因为本文的示例重新登录或修改配置。
   - 办公室内网如有专用接入地址,按管理员提供的地址及安全要求使用,不要猜测内网地址或端口；既有内网配置不因本文而变更,优先使用 HTTPS。

## 2. 先问服务端,别硬编码

每次开干先拉机器可读规范——**字段、枚举、必填项、合法状态迁移以它返回为准**,不要凭记忆写状态字符串:

```bash
report schema --json            # 地质项目 + 月度填报字段/必填
report audit schema --json      # 内审状态机、规模/费用、摇号权重、错误码
report outcomes schema <kind>   # 成果字段;kind=paper/patent/award/platform/talent
report openapi -o openapi.json  # 全端点 OpenAPI 3(从已注册路由反射,不漂移)
report <group> --help           # 某组的精确子命令与参数
```

成果字段是**中文列名**(如 `论文名称`、`专利类型`);枚举/必填/多选以 `outcomes schema` 为准。

## 3. 输出与执行约定

- **所有调用加 `--json`**:输出稳定可解析,错误也结构化(可读 `details.missing[*].key`、`details.allowed` 等)。
- 全局选项放在子命令**之前**:`report [--json] [--dry-run] <命令> ...`。
- 退出码:成功 0,失败非 0。

## 4. 写操作先 dry-run(铁律)

🔴 **CHECKPOINT —— 每一次写库之前**。任何写库的命令(submit/lock/建改删/摇号派审/意见/复核/费用/专家 CRUD/purge),**先加全局 `--dry-run` 演练**:

```bash
report --json --dry-run audit review recheck 7 --result approve
```

服务端完整跑一遍校验/权限/状态机,但**不写库、不烧意见书号、不写盘**,返回 `{ "dry_run": true, "would": {...} }`。curl 直调等价:请求头 `X-Dry-Run: 1`,响应同款 `{dry_run, would}` 信封(见 5.9)。

🔴 **演练通过不等于可以发**:把 `would` 摆给用户(或上级)看,**得到明确同意**再去掉 `--dry-run` 真发。**别自己替用户拍板** —— 演练只证明"服务端会接受",不证明"用户要这么干"。

注意两个不同的 dry-run:
- 全局 `--dry-run` = **服务端**不写库(覆盖所有写操作,推荐)。
- `report audit draw auto --dry-run` = **客户端**只摇号(pick)不 assign,是摇号命令自带的"只看中签者";两者可叠加。

例外:`intel push/delete/comment/comment-delete` **无服务端演练**,带 `--dry-run` 会被命令层直接拒绝(防"假演练真写库")。推送本身幂等(同日重推=覆盖),纠错就靠重推;评论不可编辑,纠错=删了重发。
**没有演练可做 ≠ 不用把关**:这类写操作走上面那个 CHECKPOINT 的**后一半** —— 把要发的请求体摆给用户看过再发。

## 5. 能力地图

精确子命令/参数以 `report <group> --help` 为准;下列只给路由与非显然规则。

### 地质项目与月报
- 顶层只读/月报:`projects`、`project <pid>`、`summary`、`arrears`(欠账)、`monthly`、`submit`、`filing`(月报审核:确认/驳回/撤回确认)。
- **提交月报的完整链(HTTP;CLI 侧就是 `report submit`)**:① `GET /geo/projects/<pid>?workload=1` 取各行 id;
  ② `POST /geo/projects/<pid>/monthly`,body
  `{year, month, confirm_filing_notice: true, narrative:{新成果,进展,存在问题,下一步}, workload:{"<行id>": 本月完成量}}`
  —— **`confirm_filing_notice` 必须为 `true`,否则 422**(2026-09-18 领导第 4 条);
  `narrative`/`workload`/`breakthrough` 三段的语义是「**给了才改,不给就不动**」;没填的行**写 0,别漏键**;
  ③ 主任确认与总工办终审**是同一个端点** `POST .../monthly/confirm`,服务端按当前状态自动分流
  (`SUBMITTED`→主任确认、`DEPT_CONFIRMED`→总工办终审),越权/越级由服务层拒;
  ④ 驳回 `POST .../monthly/reject {year,month,reason}`(reason 必填)、锁月 `POST .../monthly/lock`;
  总工办批量终审 `POST /monthly/confirm-batch {year,month,pids:[…]}`;
  ⑤ **撤回确认** `POST .../monthly/withdraw-confirm {year,month,reason}`(reason 必填;2026-10-14 起
  才开出 JSON 端点,此前只有网页能做),同样按状态分流 —— 各回到各自的确认前。
- **月报两级确认状态机(2026-09-21 起,所有项目每月都走;2026-11-17 改驳回去向与「自行修改」)**:
  `SUBMITTED`(待主任确认) → `DEPT_CONFIRMED`(待总工办确认) → `APPROVED`(已确认)。
  **驳回按"谁在驳回"分流(服务端自动判,不用传参)**:
  · 主任工程师(本部门)驳回 → `REJECTED`(**退回项目负责人**);改后重提回到 `SUBMITTED`,两级都要重新确认;
  · 总工办驳回 → `SUBMITTED`(**退回主任工程师**重新审查,清掉主任那一次确认痕迹);
    ⚠️ **总工办不能直接驳回至项目负责人** —— 越级驳回(总工办在还没过主任的单子上驳回)一律 409;
  · 主任在自己已确认过之后驳回 → 409(要走「撤回确认」)。
  **「自行修改」**:审查人改了内容后**一步到位**(保存 + 完成本级审查),走
  `POST .../monthly {…, review_confirm: true}`(网页上叫「修改并通过」/「修改并终审」,
  CLI 是 `report submit --review-confirm`):主任在「待主任确认」时 → 直接转「待总工办确认」;
  总工办在「待总工办确认」时 → 直接「已确认」。这个动作**只在本人那一档成立**,别的一律 409。
  不可越级(未过主任就终审 → 409);撤回与驳回**都必填原因**,都写审计链并发站内信
  (驳回到主任时站内信标题是「总工办驳回,待主任工程师复核」)。
- **CLI(0.26.0+)**:(`filing` 组;0.29.0 起有 `--review-confirm`)`report filing confirm <pid> --year Y --month M`、
  `report filing reject <pid> --year --month --reason "…"`(去向按角色自动分流,见上)、
  `report filing withdraw <pid> --year --month --reason "…"`、
  `report filing batch-confirm --year --month --pids 1,2,3`。写操作支持全局 `--dry-run`。
  「自行修改并通过」(CLI **0.29.0+**):`report submit <pid> --year --month -f data.json --review-confirm`。
- ⚠️ **已终审(`APPROVED`)的月报不能一步驳回** —— `reject` 只认 `SUBMITTED` / `DEPT_CONFIRMED` 两档,
  对 `APPROVED` 直接 409。要把已终审的退回去必须**两步**:先 `withdraw`(回到待总工办确认),再 `reject`。
  谁能撤由服务层判:主任只撤得动本部门的 `DEPT_CONFIRMED`,`APPROVED` 只有总工办撤得动。
  ⚠️ **总工办在 `DEPT_CONFIRMED` 档驳回 → 退回主任工程师(`SUBMITTED`),不是退回填报人**;
  退回填报人(`REJECTED`)只有主任工程师那一级做得到。
- **哪些项目该报月报**(服务端 `project_eligible` 口径,原文没写、实测最易错):`终止` 不报;
  `已完成` 只在**完成时间落在报告期内**时才算应报(完成时间缺失仍算应报);其余状态都算。
  另外**开始时间**(实际开始→约定开始→合同签订→入库,依次兜底)晚于当月月末的,当月不报;**开始当月要报**。
  —— 所以 `filing/summary` 里混着"当期完成的已完成项目"是**正常的,不是脏数据**。
- 月锁(admin):`lock --year --month`(推进冻结点)、`unlock`、`project-lock`(单项目临时开口)。
- **报告期日历(2026-09-11 起)**:月报写有「填报窗口」三段强制(见 5 节「报告期日历」);
  提交月报前可先 `report calendar current` 查今天归哪期、处于什么窗口。
- 项目 CRUD:`geo list/show/create/edit/delete`、`geo trash`、`geo restore <pid>`、`geo purge <pid>`、`geo clear-month <pid> -y -m`。
- **可写字段回读（2026-12-28 起，CLI 0.32.1+）**:`GET /geo/projects/<pid>` 详情此前**漏返**多个可写字段（`备注`、`项目规模`、`项目负责人电话`、`技术负责人电话`、`合同约定开始时间/完成时间`、`实际开始时间`、`资源基地`、`设计工作量变动原因`、`是否已归档`、`是否需要汇交`、`汇交时间`），导致写完 `report geo edit <pid> --field 备注=…` 后用 `geo show` 或 API 回读看不到，容易误判没写进去又重写一遍。现已补齐：
  - `report geo show <pid>` 直接展示 `备注` 等全部字段；`--json` 下详情 JSON 含这些键。
  - `report geo fields <pid>` 自检：列出"可写但 GET 详情没返回"的键（正常应输出 ✓ 全部可读回）。
  - `PUT /geo/projects/<pid>` 的返回体本来就含 `备注`；写后回读可用 `GET /geo/projects/<pid>` 的 `备注` 字段核对，不再需要看 PUT 响应。
- **合同扫描件(v0.22.0+)**:`geo contract list <pid>`、`geo contract upload <pid> <pdf>...`(可多个)、`geo contract download <pid> <fid> [-o]`、`geo contract delete <pid> <fid> [-y]`。网页在项目详情页「合同扫描件」卡片,同样可上传/下载/在线查看。
  - **批量归位**:`geo contract import <目录> [--preview --start N --limit]` —— 文件名里的前缀就是项目的**商耘编号**(`1198.DK-2025-13浙江省…服务.pdf` → 项目 `DK-2025-13`),自动匹配,不用人工对表。匹配不到的单独列出并跳过(`--strict` 改成中止)。
  - 权限与项目编辑权**同源**:admin 全编 / dept_editor 本部门 / owner 本人项目可传可删;读同项目可见性。dept_head(只读督办)与巡察只读**不可传**。
  - 只收 PDF(扩展名与文件头都要像 PDF),单份 ≤200MB;**同一项目内按内容 sha256 查重**——同一份文件改名再传会被拒,整批导入可安全重跑。
- **单价从哪来(2026-09-21 起)**:单价由《地质调查项目预算标准(2021)》带出 —— CLI 里**没有**查价命令,走 HTTP `GET /geo/budget/lookup`(见 §5.9):选好工作手段 + 参数逐维收窄到唯一价,返回**算式**与页码;查不到就返 `none`,让填报人按"非标准项"手填(标准里确实没有的不硬凑)。
  - **网页弹层走的是「四级树」,但 HTTP 端点只认这一组参数**(别去找树端点,没有):
    `?table=<预算表名>&item=&method=&params=&region=&opts=&pid=`
  - 表名带「预算标准」后缀(如 `专项地质测量预算标准`);给错表名回 `kind:none` + 「按非标准项手填」。
  - `params` 的编码是 **`键=值,键=值`**(半角逗号分隔、`=` 连接),键是维度名。
  - ⚠️ **值要用返回里 `next_dim.options[].value`,不是中文名** —— `地质复杂程度` 的选项是 `I`/`II`/`III`,
    写成 `简单` 会得到 `kind:none`。
  - 循环追问:`kind:choose` → 看 `next_dim` 补一个 `params` 再问,直到 `kind:unique`
    (回 `price`:价/单位/页码/注文,加 `calc` 算式 `基价×(1+Σdelta)×Πfactor`);`kind:none` 即真没有。
  - `calc.region_skip` 提示「项目未填地区调整系数,未套地区系数」—— 提醒你回项目上补这个字段。
  - **实测过的完整一例**:`?table=专项地质测量预算标准` → choose(比例尺)
    → `&params=比例尺=1:5000` → choose(地质复杂程度)
    → `&params=比例尺=1:5000,地质复杂程度=II` → unique(16990 元/km²,标准 p.15)。
  - **地区调整系数是项目字段,由项目负责人自己填**(原书那张表列的是山脉/地区不是省名,机器认不出,所以不猜)——写项目时一并传;可选值取 `GET /geo/budget/region-options`。不填 = 1.0(浙江即此档)。
  - **折扣由项目负责人在项目上填一个**(2026-09-22「折扣就是要他们填的」;一个项目一个,不逐行填、
    系统也不按合同倒算代填):项目字段 `折扣系数`(写项目时传);`实际单价` = `单价` × 折扣,一切金额按它算。
    提交月报时:**没填 → 拦**(提示到「编辑基本信息 → 设计工作量」填);**填了但与合同总额对不上 → 也拦**,
    文案里给差额 + 按合同倒算的参考折扣。行级金额与合同某一小项**不必相等**,总额对上即可。
- **按合同填报设计工作量**(最高频的真实任务,按这五条做):
  1. **先看有没有预置占位行** —— 平台预置的行常与合同不符(工作项目是泛称、金额对不上)。
     传 `workload_items` 就是**整表对账**(不传不动、传 `[]` 清空),所以"按合同重建整表"是**常规做法,不是异常**。
  2. **工作项目名不能重复** —— 同名会被判重拒掉。一份合同拆多行时给名字加限定词
     (如「地质灾害危险性评估报告(2026年出让地块)」)。
  3. **只有总额要对齐** —— 服务端 `amount_check` 拿 `contract_yuan` 对 `design_total_yuan`,**容差 100 元**
     (容差与折扣位数以 `amount_check` 返回体、`GET /geo/schema` 为准,别背数字)。
     对不齐时按这三条处理:合同里的**非工作项目**(工地建筑费、评审会务费等)摊进某一行(常见是摊进钻探单价);
     折扣系统只存 **2 位小数**,必要时微调单价使乘出来正好等于总额;**行级金额不必**对应合同里的某一小项。
     🔴 **微调单价是在改数 —— 这是检查点**:动手前把「调哪一行、从多少调到多少、为什么」讲清楚并取得确认,
     **别静默凑数**;调过的行在备注里记下原值与理由,事后才查得回来。
  4. **折扣系数、地区调整系数都是项目字段、由项目负责人填**(折扣通常 1.00;地区系数查
     `GET /geo/budget/region-options`,张家口北部如康保、沽源是 1.1,浙江 1.0)。两者缺一,提交月报会被拦。
  5. **叙述四段(新成果/进展/存在问题/下一步)只有项目负责人知道** —— **查不到就问,或如实写"本月无进展",
     不要编**。编出来的进展没人能核,是红线(见 §6)。
- 规则:新建仅 admin;dept_editor 改/删本部门项目;owner 只能改本人负责的同部门项目且**不能删**。软删原因必填;`purge` 仅 admin 不可恢复。商云编号全表唯一(含已删)。传 `workload_items` 则整表对账(不传不动、传 `[]` 清空),行级错误进 `wl_errors`、有效行照存。建项目要能直接月报须 `is_active=true` 且工作量行的"设计工作量"非空。
- **写「提交资源量」(资源量事件,2026-11-03 起 API/CLI 也能写)**:项目 body 里带 `event_rows`
  (数组)即**整表对账**(不传不动、传 `[]` 清空)。`__id__` 可选 —— 给了且命中已有事件
  就是改那条,没给就是新增。**日期·报告名称·批准时间自动取项目的「提交报告时间/提交报告名称」**,
  自己别填。三道闸(与网页表单同一服务层,绕不过):① 项目 `产业类型` 必须是「地质勘查」;
  ② 项目必须有「提交报告时间」;③ 无数据的空行跳过。
  - ⚠️ **行字段按 2026-11-04 改造后的新结构**(《储量统计表》口径,老字段名**已不生效**,
    传老字段名会被静默忽略 —— 事件行照样建出来、矿种/勘查程度/备注都写进去了,
    **只有数值列全空**,附表2 里看不到数,极易误判成"没写进去"):
    每行:`矿种`/`勘查程度`/`口径`(矿石量|矿物量,默认矿石量)/`备注`,
    数值 13 个 —— **消耗/保有/累计查明** 三档 × **总量/探明/控制/推断** 四项,外加 `新增量`:
    `消耗总量`/`消耗探明`/`消耗控制`/`消耗推断`、`保有总量`/`保有探明`/`保有控制`/`保有推断`、
    `累计查明总量`/`累计查明探明`/`累计查明控制`/`累计查明推断`、`新增量`。
    - 老列(`提交资源总量`/`探明`/`控制`/`推断`/`预测`/`新增`/`金属矿石量`/`金属量`)**由服务端镜像回写**,
      附表2 等正式报表仍按老列取数,报表一行都不用改:
      `提交资源总量/探明/控制/推断` ← 累计查明档(同口径行);`新增` ← 新增量;
      `金属矿石量` ← 矿石量口径行的累计查明总量;`金属量` ← 矿物量口径行的累计查明总量。
      ⚠️ **镜像只取矿石量口径行** —— 矿物量口径是"金属含量",不能混进老列。
    - 萤石这类"矿石量 + 矿物量"两个口径的报告**要拆成两行**,用 `口径` 区分
      (如 `口径=矿石量` / `口径=矿物量`,矿种可写「萤石」/「萤石(矿物量)」)。
  - CLI 不用另加参数:`report geo edit <pid> --data body.json`(JSON 整包透传),body 里写
    `提交报告名称`/`提交报告时间`/`event_rows` 即可;先 `--dry-run` 演练。
  - ⚠️ **本次没带的旧事件会被删掉** —— 要整表替换,不能只传新增的那几行。
  - ⚠️ `金属矿石量`/`金属量` 是**金属矿专用**(非金属矿留空)。萤石这类「矿石量 + 矿物量」两个
    口径的报告,平台没有对应两列,只能拆成两行、用 `矿种` 区分(如「萤石」/「萤石(矿物量)」)。
  - 写完**必须用导出复验**:`report export main att_s2`(或 `resource_submit`)。导出窗口按
    **事件日期**(= 提交报告时间)过滤,窗口选窄了会把落在窗口外的报告整批漏掉。
- **新开的命令组(2026-11-03,为「网页能做的 CLI 都要能做」补的)**:
  - `report todo announce|notice-delete|notice-unpin|urge|owners-auto-bind|notifications-read`
    —— 全员公告 / 删公告 / 取消置顶 / 月报催办 / 负责人账号自动绑定 / 站内信标已读。
    ⚠️ `notifications-read` **不带 `--ids` 时会显式按 all=true 处理**(网页同款守卫:
    漏传 ids 静默整箱已读不可逆);`owners-auto-bind` 传空 `--pids` 会被拒(空数组≠全量)。
  - `report quality confirm|material-upload|material-delete` —— 质量检查:确认完成 /
    传材料 / 删材料(总工办在编·总工·admin 才有权)。
  - `report docs list|upload|delete` —— 管理文档柜(admin;`upload` 可多份,
    multipart 字段名 `files`,与网页一致)。
  - `report review-files list|upload|download|delete` —— 项目「评审意见书」
    (与内审域的 `/audit/reviews` 无关)。上传按 sha256 查重,同名文件重传会被拒。
  - `report geo owner list|bind|unbind <pid>` —— 绑定/解绑项目负责人账号
    (`POST/DELETE /geo/projects/<pid>/owners`);`report geo urge-scale --pids 1,2`
    批量催办项目规模认定;`report geo budget-lookup` 查 2021 预算标准价
    (分步选参,返回 `kind`/`next_dim`/`unique`);`report geo budget-regions` 查地区调整系数档位。
  - `report stats` 全院概览(admin);`report monthly <pid> --meta` 看某年逐月的填报元信息
    (谁在何时填了哪几类);`report login --username U --password P` 用账号口令换 7 天 token
    (此前 CLI 只能粘 `rak_` Key,新用户拿不到 Key 就完全用不了 CLI)。
  - `report staff list|show|summary|options|export|add|edit|status|delete|restore` ——
    **全院人员信息**(2026-12-29 上线,CLI 0.33.0+;网页 `/staff/`)。与网页共用服务层
    `web/services/staff.py`:一人一档,247 名在职人员(总局人力资源系统来源 30 列 + 备注/
    状态/平台归口部门)。⚠️ **仅总工办在编人员+admin 可见**(其余账号 403/菜单不显示);
    ⚠️ 手机/证件号码/出生日期对非 admin **脱敏**(`138****5678`、`3301**********1234`),
    写/导出仅 admin。`list` 筛选:`--dept/--title-level/--education/--political/--status/
    --gender/--identity/--kw/--sort/--dir/--deleted/--page/--per-page`;`export` 导 xlsx
    (32 列,仅 admin);`edit` 部分更新(未给出字段不动);`status <id> --status 离职`;
    `delete` 软删(回收站)/`restore` 恢复。CLI 的 `--dept` 对应网页「部门(来源)」dept_raw,
    归一部门(dept_id)由服务端按部门名自动匹配,CLI 不单独暴露 dept_id 选项。
  - `GET /geo/projects/<pid>` 现在**返回**「提交报告名称/提交报告时间」以及 2026-12-28 补齐的 `备注/项目规模/负责人电话/合同约定起止/实际开始时间/资源基地/设计工作量变动原因/是否已归档/是否需要汇交/汇交时间` ——写完回读确认靠它；`report geo fields <pid>` 可一键核对。

### 内审 BPM(`report audit ...`)
- `schema`、`inbox`(按角色聚合待办)、`reviews`、`fees`、`fee-mark`、`projects`、`experts`、`draw`、`review`。
- 项目 verbs:`create/edit/submit/unsubmit/withdraw/complete/restart/delete/purge/upload`。
- 摇号:`draw candidates`、`draw auto -p <aid> [--leader <eid>] [--force-understaffed]`、`draw assign`(手动指派)。人数由项目规模决定。
- ⚠️ **`draw assign` / `draw auto` 的 `--manual`(2026-11-03 起)**:网页在 admin 身份下**默认就是
  手动指派口径**,CLI 此前恒走严格池 → 同部门/停用/外单位/总工库/类别不符的专家被**静默 skipped**
  (不是报错),agent 会误判成指派成功。加 `--manual` 才放开那几道闸(仅 admin 有效)。
- 项目动词补三个:`issue-doc-no`(立刻配发初审意见书编号并办结,不等专家对照表齐备)、
  `unassign`(撤回派审、退回待摇号,在途 review 置 CANCELLED、已发编号保留)、
  `file-delete <aid> <fid>`(删项目级文件,磁盘一并删)。另有 `projects download <aid> <fid>` 取原件。
- `experts edit` 可改的字段比网页多几个了(`--dept-locked/--no-dept-locked`、
  `--chief-pool/--no-chief-pool`、`--monthly-cap`、`--regular-pool`、`--since`、`--user-id/--unbind-user`)
  —— 这几个直接决定该专家**能否被摇号**,网页能调、CLI 现在也能调了。
- `projects upload` 的 `--review-id`:admin 代传「意见书/对照表」时指定归属到哪位专家的 review
  (绑定错了会导致发号条件判断出错)。
- 评审动作:`review accept|decline|opinion|recheck|opinion-doc <rid>`。
- 专家库:`experts list/show/create/edit/toggle/delete`。
- 状态机:`DRAFT→SUBMITTED→ASSIGNED→REVIEWING→PENDING_REVISION→RECHECK→APPROVED→OPINION_DOC→COMPLETED`(旁路 WITHDRAWN/EXPERT_STARVED)。
- **组长负责制 + 唯一发号**:摇号指定组长;只有组长汇总意见推进 PENDING_REVISION,只有组长复核通过触发**唯一发号** `〔前缀〕审〔YYYY〕N号`(六角括号;reject 不占号)。修改稿与对照表**两者齐**才进 RECHECK。非组长的意见/recheck 只存草稿不推进。
- 摇号权重在后端:`weight = 0.7 ^ 本年有效承接数 × (1 + 饥饿月数/12)`(承接越少越易中签,长期未派到有补偿;精确公式以 `audit schema` 的 `draw.weight_formula` 为准);CLI 只传项目/组长/手动名单。

### 内审历史补录(`report audit history ...`,仅 admin,v0.14.0+)
把**已办结(COMPLETED)**的内审历史一次性录入,**直接写终态、绕过整个 BPM**(不摇号/不邀请/不发邮件/报告原件可选);评审一律 APPROVED、组长制;意见书号留空按完成年自动发号、手填则抬高年度高水位。与网页共用服务层 `web/services/audit_history.py`,写审计哈希链。
- `create -n/--name -t/--type(类型名或id) --dept(分院名或id) --leader --completion-date`:必填五项;可选 `--initial-date --scale(小/中/大,默认小) --high-fee --spot-check --contract-no --doc-no --writers "甲、乙" --note -f/--report-file`。
- 评审专家用可重复 `-r "专家名[:费用][:组长][:已付]"`(如 `-r 张三:300:组长:已付`),或 `--reviews-json '<JSON数组>'`(完整字段,优先级高)。费用单值按是否 `--high-fee` 派生三值(300档=300/200/100,400档=400/300/100)。库里没有的专家按姓名最小化自建;分院/类型不自动创建,必须命中现有项。
- `import <xlsx>`:默认只预览(共解析/可补录/错误/自动发号/将自建专家,不落库);加 `--confirm` 逐行独立事务写入,单行失败不影响其他行。模板两 sheet(内审项目/评审记录),网页 `GET /audit/history/template` 下载。
- 重名报告(未软删)拒绝;`report --dry-run --json audit history ...` 演练后再真写。
- **补录后维护评审**(v0.15.0+,仅 admin,只对 COMPLETED 项目):`add-review <aid> -e 专家 [--total-fee/--personal-fee/--dept-fee] [--date YYYY-MM-DD] [--leader] [--paid] [--opinion 文本]`(POST);`edit-review <aid> <rid>` 同名同选项的**部分更新**——未传字段保持不变,布尔用 `--leader/--no-leader`、`--paid/--unpaid`(PUT);`delete-review <aid> <rid> [-y]`(DELETE)。与网页"维护评审专家"页共用服务层;自动建档专家、唯一组长(设新组长自动降级旧组长,删组长后最早一条自动升任)。

### 科研项目与收入(`report radmin ...`)
- 只读:`research`、`research-show <pid>`(或 `radmin list/show`)。
- 项目:`create/edit/delete`、`trash`、`restore`、`purge`。
- 月报:`radmin monthly set <pid> -y -m -f 键=值 ...`(upsert,缺段不改)、`radmin monthly clear <pid> -y -m`(锁月 423)。
- 全院经营收入(R&D 强度分母,仅 admin,**全局月锁**):`radmin revenue list/set/edit/delete`,`set -y -m -i` 按 (年,月) upsert。
- 规则:新建/删除/回收站/收入仅 admin;编辑 admin 全量、dept_editor 本部门、owner 同部门且为负责人。软删原因必填、`purge` 仅 admin。纯标量字段(无工作量子表);`已完成` 须有实际完成时间。月报保存回写 `累计完成经费`/`进度阶段`/`最后填报时间`。

### 科研成果(`report outcomes ...`,5 类)
- `schema`、`list <kind>`、`show <kind> <oid>`、`create/edit/delete`、`link/unlink`、`approve/reject/withdraw`。
- 三态审核(**paper/patent**):非管理员 `create` → `pending`(仅本人可见),admin `approve` 才入 `active`;admin `reject`、提交人可 `withdraw` 自己的 pending;admin 自己登记直接 `active`。
- **award/platform**:非 admin 必须 `--link` 至少一个本人可编辑科研项目,否则 400;跨分院共享成果非 admin 不能单方编辑/删除/解除关联(403)。
- **talent**(人才奖励):全院域,仅 admin,不关联项目。
- 成果写同样受**月锁**约束,全部进哈希链审计。
- **人名字段**(论文的第一/通讯/全部/本院作者,专利的发明人,人才的获奖人员):只允许中文汉字、顿号(、)与间隔号(·),多人用 `、` 分隔——空格/字母/数字一律 400,不自动修正。正则等约束见 `outcomes schema` 的 `constraints`。
- **专利法律状态 9 档**:受理/公开/实审中/授权/驳回/撤回/终止/**复审中**/**无效宣告**(2026-12-09 补后两档)。
- **专利三状态联动(2026-12-10)**:以「法律状态」为主键**自动推导**,API 与网页同口径,不一致不报错而是纠正回显:
  · 驳回/撤回/终止/复审中/无效宣告 → 持有状态=历史、是否有效=否
  · 受理/公开/实审中 → 持有状态=当前持有
  · 授权 → 是否有效=是→当前持有,否→历史
  历史数据的状态差异**不自动改**(单源不可盲信),只做提示。
- **批量导入四步**(服务端不做重复检测,POST 不幂等):① `list <kind> --per-page 0` 拉全量,按业务唯一键(专利=申请号,同名不同号是合法多记录)对账,已有用 `edit` 勿重复 `create`;② 每条写间隔 ≥2s(429 按 `retry_after` 退避,CLI 已内置);③ 先 `--dry-run` 跑一条核对字段口径;④ 真跑后抽查回执,重复用软删清理。
- **论文原文(仅 paper,PDF/DOCX)**:`fulltext <oid> <本地文件>` 上传、`--replace` 替换旧原文(先落新再删旧)、`fulltext-list <oid>` 列、`fulltext-download <oid> <fid> -o 目录` 下载(保留原文件名,2026-12-10 新增)、`fulltext-delete <oid> <fid>` 删。口径:**仅总工办/admin**、论文须已 `active`、单份 ≤100MB,格式不符/超限 422;磁盘文件随删随清。批量补录逐份 POST、间隔 ≥2s,每 20 份回读一次 `fulltext-list` 校验。

### 科技成果简报(`report briefs ...`,2026-12-09 上线)
- 它干什么:每月给总局报《重点工作及取得成果简报》Word +《科技成果情况报表》Excel。平台上**一期一条记录**,流程固定五步:① 核对数字 → ② 改正文 → ③ 生成 Word/Excel → ④ 发送 → ⑤ 存档。
- 网页入口「报表台账 → 科技成果简报」`/briefs/`;详情页是一页五步,顶部直接告诉人「现在第几步」。
- 命令:
  - `briefs list [--year --status]`、`briefs show <id>`:列表 / 详情(含版本、问题、数据源快照)。
  - `briefs new --year 2026 --month 11 [--note ...]`:(admin)建期次,同时初始化正文/数据快照。
  - `briefs refresh <id>`:从平台重新汇总论文/专利/奖励/平台/人才/科研项目/经营收入/**单位年度研发投入**。科技人员没有平台源,要人工录。
  - `briefs content <id> [--out file.json]` / `briefs content-save <id> --file file.json`:取/存正文与 7 个 sheet 的数据快照。
  - `briefs generate <id>`:生成新版本(Word+Excel+78 项校验),返回 version_no 与校验结果。
  - `briefs issue-add <id> --severity high|medium|low [--location ...] --desc ...`、`briefs issue-resolve <id> <iid> [--status fixed|accepted] [--note ...]`:**高优先级未关闭时不能审核通过**。
  - `briefs approve <id>`、`briefs send <id> [--dry-run] [--to ...] [--subject ...]`、`briefs archive <id>`。
  - `briefs download <id> --version N --kind docx|xlsx [--out 目录]`。
- API(`/api/v1/briefs`,登录读;写限总工办/admin):`GET/POST /briefs`、`GET/PUT /briefs/<id>`、`GET/PUT /briefs/<id>/content`、`POST /briefs/<id>/sources/refresh`、`PUT /briefs/<id>/sources/<sid>`、`POST /briefs/<id>/generate`、`POST /briefs/<id>/issues`、`PUT /briefs/<id>/issues/<iid>`、`POST /briefs/<id>/approve|send|archive`、`GET /briefs/<id>/versions/<vid>/download`、`GET/PUT /briefs/settings`。
- 口径:**单位研发投入 = 全院一条/年**(`/research/unit-costs`,admin 可改);科技人员、单位研发投入按院本级,其余按大院所。页面数字是平台快照,**最终报送以生成出来的 Excel 为准**。
- 坑:
  1. 换月份后 `xlsx_data.json` 还是上一期快照 —— 要用 `briefs content-save` 更新数据再 `generate`,否则 Excel 数字不动。
  2. 没配 `BRIEF_SMTP_*` 时 `send` 只能 `--dry-run`,真发会 422。
  3. 发送是**外部动作**,先 `--dry-run` 再真发;发出去会留 `.eml`。
  4. 状态只能顺着走(草稿→取数中→已生成→审查中→已审核→已报送→已归档),归档后只读。
- 唯一真源:`web/services/briefs/`(periods/sources/generate/mail/archive),CLI 与网页共用。

### 书籍(`report books ...`,2026-12-09 上线)
- 它干什么:平台内部图书(教材/专著/工具书),**登录即可在线阅读、下载**。
- 网页入口「资料与工具 → 书籍」`/books/`:
  · 卡片/台账双视图(默认卡片,显示书封;台账可点列名排序),搜书名/作者/出版社、按分类筛、分页;
  · 点书先到**详情页**(封面/作者/版次/简介/下载次数),再点「在线阅读」进阅读器;
  · **PDF 与 EPUB 都能网页直接读**(EPUB 用本地内置 epub.js,支持翻页/键盘←→/已读百分比);DOCX/CHM 提示下载后阅读。
- 命令:
  - `books list [--q 关键词 --category 分类]`:列表(登录即可)。
  - `books show <id>`:详情(元数据 + 文件信息 + 下载次数)。
  - `books upload <文件...> [--title --author --publisher --edition --year --category --summary]`:**仅 admin**;支持 pdf/epub/docx/doc/chm/zip,单文件 ≤1GB;一次可传多本,多本时书名取文件名。
  - `books download <id> [--out 目录]`:下载原文件(计下载次数)。
  - `books delete <id>`:**仅 admin**,下架(软删,文件保留)。
- API(`/api/v1/books`):`GET /books`(q/category/sort/dir/page/per_page)、`GET /books/<id>`、`POST /books`(admin,multipart 字段 `file` + 元数据 + 可选封面 `cover`)、`GET /books/<id>/download`(计次)、`DELETE /books/<id>`(admin 下架)。
- 口径:登录用户读/下载;上传/编辑/下架仅 admin。文件实体在 uploads 卷 `books/<uuid>/`,DB 只存元数据;封面 `cover_name`(可上传 jpg/png/webp,无封面用书名占位卡)。
- 唯一真源:`web/services/books.py`,CLI 与网页共用。

### 报表导出(`report export ...`,只读二进制下载)
- `list`、`main <key> -sy -sm -ey -em [--dept N] [-o 路径]`、`audit <what>`、`reviews [多维筛选]`、`fees [--year --paid --scope]`。
- 7 张主报表(key 见 `export list`)**登录即可导出**,但只导**本人权限范围内**的项目:
  admin/巡察全院 · 主任工程师与部门负责人本部门 · 项目负责人本部门且本人是负责人/技术负责人。
  非 admin 传 `--dept` 会被忽略(范围由权限定死);**`scitech`(科技创新)是全院口径,仍仅 admin**。
  `sy/sm/ey/em` 必填,窗口无数据 400。
- 审计导出按 5 角色收敛(专家库含 PII 仅 admin)。导出是 xlsx/docx(zip 魔数),按 Content-Disposition 落盘;只读无 dry-run。

### 账号 / 部门(`report users`、`report depts`)
- **部门端点(HTTP)**:`GET /api/v1/departments` 是**可选分院**列表(有意**不列**总工办这类
  `is_branch` 为假的部门,别拿它当"全量部门表"去核对);全量含引用计数用
  `GET /api/v1/departments/all`(admin);增删改用 `POST/PUT/DELETE /api/v1/departments[/<id>]`(admin,
  被引用拒删)。**没有"按 id 查单个部门"的 GET** —— 想知道某个 id 是什么部门,看
  `GET /api/v1/me` 的 `dept_name`(自己那条),或在 `/departments/all` 里找。
  (别猜 `/api/v1/depts`,那个端点不存在。)
- users:`list/show/create/edit/reset-password/enable/disable/delete` + `password`(改**自己**的口令)。
- depts:`list/create/edit/delete`。
- ⚠️ **改别人的口令要二次确认(2026-11-03 收紧)**:「重置他人口令」和「编辑账号时直接设新口令」
  两条路,服务端都要求同时给**操作人自己的当前口令** `confirm_password`
  (网页是表单里的「你的当前密码」;CLI 是 `--confirm-password`,不给就交互式问、不回显)。
  不给或给错 → **403**,目标口令**不变**。改**自己**的口令不用给(那是 `users password` 或
  网页「个人设置 → 修改密码」)。**这条闸在服务层**,网页/API/CLI 同一把 —— 别指望绕开。
- `report users password --old <旧口令> --new <新口令>` = **本人**改自己的口令
  (API 侧此前**没有**这个入口,只有网页有;2026-11-03 补上)。
  改密成功 = 该账号**此前生成的 API Key 全部失效**(凭据等同口令),改完要重新生成 Key。
- 临时密码只在创建/重置当次响应返回一次;改密/禁用吊销其全部 API Key。
- 有审计记录的账号不能硬删(改 `disable`);最少留 1 个启用 admin;不能删/禁用自己。dept_editor 只能管本部门 owner(强制角色/部门)。部门编码 `^[A-Z][A-Z0-9]{1,7}$` 自动大写;新建部门不进商云静态映射。删被引用部门即拒(`details` 带各表计数)。账号/部门写全部进哈希链(project_id=None),**绝不记明文密码**。

### 培训台账(`report training ...`)
- 主表:`list [-y] [--kind --internal/--external --confirm --kw]`、`show <tid>`、`create/edit/delete/restore/purge`、`confirm <tid> --status`、`confirm-batch --ids`。
- 讲师费子组:`training lecturer add <tid> -n 姓名 -f 金额`、`update/delete <lid>`、`pay <lid>`(登记已支付)。
- 导出:`training export [-y --kind --internal/--external -o]`(明细 xlsx,含 `Training` **全部业务属性**:参训人员/录入时间/最近更新/讲师费合计与明细等 20 列)、`training ledger [-y --unpaid -o]`(讲师费对账单 xlsx,按人逐行)。
- 规则:任何登录用户可读/导出;**仅 admin 可写**。`kind` 七类(专业技术/安全应急/继续教育/管理干部/新员工/学术交流/综合其他);`is_internal` 院内自办/外部参加,**仅院内自办可登记讲师费**(外部加讲师费 400)。`confirm_status` 待确认/已确认(待确认仍计入统计)。`delete` 软删可恢复、`purge` 永久删(讲师费级联)。**讲师费 pay 无撤销**,错付走反向冲销。`cost_total` 是总账(元),与讲师费明细不强制相等。无月锁、无审批流。所有写进哈希链。

### 情报日报/月报(`report intel ...`,v0.17.0+)
- `intel list [--kind daily/monthly] [--page --per-page]`:列表(登录即可,按日期倒序)。
- `intel show <id>`:人读=元信息+各板块条目标题(日报 breaking/worth/tech…、月报 sections 分组名);`--json`=含 payload 全文。
- `intel push <json路径> [--kind daily/monthly]`:(admin)推送一期;**同 kind 同日期重推=覆盖**(纠错机制)。JSON 单源在日报工具目录 `geology-daily-report/`(`content/*.json` 日报、`monthly/*.json` 月报;该目录在报表系统仓库之外,各人本机路径不同),kind 缺省按载荷自动推断。做日报的收尾一条命令:`report intel push <今天的json>`。
- `intel delete <id> [--yes]`:(admin)删整期,网页同步消失。
- 评论(v0.18.0+,2026-09-11 上线):
  - `intel comments <id>`:评论树(登录即可;软删父评论显示 [已删除] 占位,子回复保留)。
  - `intel comment <id> <内容> [--reply <pid>]`:发评/回复;一级嵌套——回复「回复」自动归位顶层;巡察只读账号 403;**发布后不可编辑,删了重发**。新评论站内信通知该期推送人+串内存活作者(不含自己)。
  - `intel comment-delete <cid> [--yes]`:软删(作者本人或 admin);有存活回复时页面留「该评论已删除」占位,叶子删除直接消失。
  - 网页对应 `/intel/<id>#comments`;评论规则唯一真源 `web/services/intel_comments.py`。
- `push/delete/comment` 写命令不支持 `--dry-run`(服务端无演练,带该参数会被拒)。

### 报告期日历(`report calendar ...`,v0.19.0+)
- 背景:每月 fill_start~cut_day-1 填报(默认 21-25)、cut_day 起审核(默认 26 起)、1~fill_start-1 封闭;封闭/审核期非 admin 写月报 423 `filing_window_closed`(地质+科研月报同纪律,其它写不受影响)。
- ⚠️ **期号就是当月,不是"上月报"**:N 月报**覆盖的工作量区间**是「上月 26 日 ~ 本月 25 日」,但**当月写、当月审**
  —— 9 月里(9/21-25 填、9/26-31 审)写的就是 **9 月报**,不是 8 月报。日→月归属:cut_day 之前记**本月**报,
  自 cut_day 起记**次月**报(12 月跨界归次年 1 月)。**别因为它"覆盖上月区间"就把期号写成上个月。**
- `calendar current`:今天归属(月/季/半年/年)+窗口状态(closed/filling/review)。
- `calendar resolve <kind>`:快捷期→导出窗口(current_month/last_month/current_quarter/last_quarter/first_half/this_year)。
- `calendar config show`:(admin)读归属规则;`config set --fill-start --cut-day` 改通用节奏;`config add-month-override/del-month-override` 单月覆盖;`config add-quarter-override/del-quarter-override` 月季例外(半年/年从季派生)。
- 规则唯一真源 `web/services/report_calendar.py`;config 写无 dry-run(同 intel)。

### 标准规范库(`report standards ...`)
- 读(**登录即可**):`list [--kw --level --subject --status --prefix --available --missing --sort --dir --page --per-page]`、`show <id>`、`download <id> [-o 路径]`。
- 写(**仅 admin**):`add`(手动新增/补全)、`import`(服务端重建索引)、`delete <id>`(软删可恢复)、`restore <id>`、`purge <id> [-y]`(永久删)。
- **改已有记录就走 `add` —— `standards` 没有 `edit` 子命令**(更早的写法也没有)。这一点常把人卡住:翻遍子命令找不到 `edit`,就以为"录进去就改不了了"。
  `add` 是幂等的:同标准号(同语言)已存在时**不报错**,只把本次给的非空字段补进去——返回体的 `created=false` 即"命中已有记录、只补了字段"。最常用的姿势就是给库里已有的记录补几个缺字段。
  - **未传的字段一律保留,不会被默认值清空**(2026-10-15 实测:只传 `--subject` 时 `status`/`publish_date`/`implement_date`/`ccs` 全部原样在),附件字段(`has_file`/`file_size`/`filename`)更是**从不被 `add` 触碰**。
  - 例:改一条已录标准的领域 —— `report standards add -p GB_T -n 20257.4 -y 2017 -t "<原样标题>" --subject 非地质`(`--title` 必填,补字段时把原标题**原样**带上,别顺手改写)。
- 必填 `--prefix` + `--title`。**无标准号**的局文发布/汇编类填 `--prefix OTHER`,此时按标准名称去重。
- `--number` 与 `--year` **同时给**才拼成标准号;只给其一按无标准号处理(容易踩,别只给序号)。
- 层级从前缀自动派生(DZ_T=行业、GB_T=国家、DD=地调局、T_CAGHP=团体、ISO=国际、其余"其他"),**不要手填**。`--subject` 留空则按名称关键词自动归类。
- `add` **不接受文件字段**(`filename`/`has_file` 不在白名单):它的身份键是标准号,凭空写一个文件名会让详情页显示"已收录"却下载 404。要挂文件请用 `upload <id> <pdf>`。
- 日期一律 `YYYY-MM-DD`(带时间戳的 ISO 串会被 400 拒掉);状态枚举 `现行/即将实施/废止/未知`。写操作进哈希链审计(`project_id=None`);巡察只读账号 403。
- **手动上传 PDF(v0.21.0+)**:`report standards upload <id> <本地pdf>`(admin;网页在详情页「上传 PDF」)。上传件落在**可写上传卷**,不动只读采集卷里的爬取语料 —— 所以给一条爬来的标准上传只会把这条记录切到上传件,采集卷那份仍在。**替换会删掉旧上传件**(采集件不删)。仅收 PDF(查文件头,改名成 .pdf 的非 PDF 会被拒),单件 ≤200MB。
- 网页同一入口:`/standards/` 页头「新增标准」按钮(仅 admin 可见),表单字段与 `add` 完全同源。

### 法规文件库(`report regs ...`,v0.21.0+)
与标准规范库并列的资料板块,收录法规与政策文件全文。首来源是《浙江省矿业权管理文件汇编2024》(九个部类 142 件 + 卷首 3 件)。
- 读(**登录即可**):`list [--kw --category --level --status --source --available --missing --sort --dir --page --per-page]`、`show <id>`、`download <id> [-o]`。
- 写(**仅 admin**):`add`、`edit <id>`、`upload <id> <pdf>`、`import <目录>`、`delete/restore/purge`。
- **`add`/`edit` 现可写「发布时间/施行时间」**(`--publish-date` / `--effective-date`):格式
  `YYYY-MM-DD`,只精确到月写 `YYYY-MM`,原文写"自发布之日起施行"这类相对表述可留空(系统按原文显示)。
  ⚠️ 这两个字段**此前只有网页表单能填**——API 字段白名单漏了,带键一律 400(2026-11-03 已修)。
  `edit` 还可补原书页码 `--page-start/--page-end/--page-count`。
- **幂等身份是 (出处, 部类, 部类内编号)**,不是标题:同一本汇编重复导入只更新元数据、不重复插行,所以批量导入可以放心重跑。
- **`report regs import <目录>` 批量导入**:读目录下的 `索引.csv`(列:部类/部类内序号/标题/文号/文号原文/起始页/结束页/页数/文件),逐个 POST;默认连卷首三件一起导(`--no-front-matter` 关掉)。常用开关:`--preview`(只算计划不发请求,140MB 的文件不该为了看一眼就真发)、`--only <部类>`、`--start N`(断点续传)、`--limit N`、`--gap`(每件间隔秒,默认 1.5,接口限流 60/分)。
- **逐件一个请求**,不是一个请求塞整批:单请求 140MB 走隧道一旦断在 90% 整批重来;逐件失败只影响那一件,天然可续。
- 部类枚举:`一、综合部分` … `九、监督管理`、`汇编说明与总目录`、`其他`。**效力级别按文号自动派生**(法律/行政法规/司法解释/中央文件/国务院文件/地方性法规/省政府文件/部门文件/省级部门文件/党内文件/其他),可人工改;人工改过的,重导入不会抹回去(只在"从未定过级"时才重派生)。
- **效力状态没有来源**:汇编不带这项信息,一律默认「未知」,由人工核对后改(`edit <id> --status 已废止`)。**别默认当作现行** —— 2024 年版汇编里已有文件此后被废止/修订。
- 上传与标准库同规矩(仅 PDF、查文件头、≤200MB);PDF 落在可写上传卷。
- `--category` 可写 `--cat`;部类名带中文顿号,shell 里记得加引号。

### 商耘立项登记库(`report registers ...`,v0.23.0+)
商耘立项的全集(每天 02:30 全量同步),此前**只有网页**能看。现在 CLI/agent 也能查了。
- 读(admin/巡察全院;dept_head/dept_editor 仅本部门;其余角色 403):`list [--kw --serial --dept --approval --sort --dir --page --per-page]`。
- **批量核对** `check <编号...>`:一次问"这些编号在立项库里有没有",返回每个编号是"有"还是"库里也没有"。**比逐个 `?serial=` 快得多**,是排查合同/项目对不上的首选。
- 写(仅 admin):`add --serial --name [...]` 手工登记、`edit <rid>`、`delete <rid> [-y]` 软删、`restore <rid>`。
- ⚠️ **本库是商耘的镜像,写只对手工登记的行生效**:商耘同步来的行**不让改也不让删**(改了下次同步就覆盖回去,服务端直接拒绝)。手工登记的行带 `is_manual` 标记,每日同步的软删扫描会跳过它们 —— 这是它不被每晚冲掉的前提。
- `add` 的 `--serial` 就是**商耘编号**(如 `DK-2024-65`),填对了"这条立项有没有建成地质项目"才匹配得上;重号会拒绝(补字段请改用 `edit`)。
- `edit <rid>` 现在也能补 `--sub-name`(子项名)——此前只有 `add` 能填,建完就改不了。

### 无 CLI 直调 HTTP(§5.9,curl/外部 agent)

CLI 不可用时直接打 HTTP API,约定与 CLI 同源:

- 基地址使用管理员提供的 HTTPS 服务地址(建议存为 `REPORT_BASE_URL`,不含 `/api/v1`),前缀 `/api/v1`,认证头 `Authorization: Bearer <凭证>`。`https://your-server.example.com` 仅为示例,不得直接使用或向其发送真实 Key。凭证两种:① 网页「设置 → API Key」生成的 `rak_` 长期 Key(只读 Key 打写接口 403)——**agent 一律优先用这个,不要向用户索要账号密码**(同 §1);② `POST /api/v1/login`(`{"username","password"}`)换 7 天 token,仅供用户本人使用。
- **写请求一律先加头 `X-Dry-Run: 1` 演练**,回 `{dry_run, would}` 确认后再真发(与 `report --dry-run` 同一服务端机制)。**例外**:少数端点无服务端演练,加头也会被无视而真写(如 `intel` 推送/删除/评论,推送幂等=同日重推覆盖)——此类以 `openapi.json` 与玉简 §5 intel 节标注为准,演练不保险的端点直接向用户确认再发。
- **限流 60 次/分/IP/路由**(登录 10/分);超限 429,响应带 `retry_after` 秒数与 `Retry-After` 头——退避后重试,批量写间隔 ≥2s。**写不幂等**:超时重试可能双写,批量前先拉全量对账。
- 分页 `page` + `per_page`,**`per_page=0` = 全量**;时间字段北京墙钟,日期 `yyyy-mm-dd`。
- 错误信封统一 `{"error":"<错误码>","message":"<人读>","details":{...}}`。
- 常用端点(完整清单 `GET /api/v1/openapi.json`,约 215KB,从路由反射不漂移;下表省略了 `/api/v1` 前缀):

  ⚠️ **顶层裸路径不存在**:`/projects`、`/summary`、`/arrears` 一律 404 —— 真实前缀按模块分
  (`/geo/*` 地质项目、`/filing/*` 填报汇总、`/audit/*` 内审、`/research/*` 科研)。下表是按模块的速查;
  **表里没有的,先拉 `/api/v1/openapi.json` 找,别按直觉拼路径**。另外 `GET /api/v1/docs` 是给人读的
  系统使用指南(HTML,66KB),排查"这功能到底有没有"时比自己猜快。

| 用途 | 端点 |
|---|---|
| **地质项目与月报** | `GET /geo/projects`(`?per_page=0` 全量、`?kw=` 按名称/编号/负责人筛)、`GET /geo/projects/<pid>`(`?workload=1` 带工作量行)、`GET /geo/projects/<pid>/monthly?year=&month=`、`GET .../monthly/meta`、`GET /geo/schema`、`GET /filing/summary`、`GET /filing/arrears`、`GET /filing/schema`;写:`POST /geo/projects/<pid>/monthly`、`POST .../monthly/confirm`、`POST .../monthly/reject`(reason 必填)、`POST .../monthly/withdraw-confirm`(撤回确认,reason 必填)、`POST .../monthly/lock`、`POST /monthly/confirm-batch`(admin)、`DELETE /geo/projects/<pid>/monthly/<year>/<month>`(清除该月月报,即 CLI `geo clear-month`) |
| **玉简自身** | `GET /skill/download`(拉最新技能文件,§0 用) |
| 身份/规范 | `GET /me`(含 `dept_name`)、`GET /departments`(可选分院)、`GET /departments/all`(admin)、`GET /audit/schema`、`GET /research/outcomes/schema` |
| 内审项目 | `GET/POST /audit/projects`、`GET /audit/projects/<id>`、`POST .../submit` |
| 项目合同件 | `GET/POST /projects/<pid>/contracts`(POST 为 multipart,字段 `file`,可多个)、`GET .../contracts/<fid>/download`、`DELETE .../contracts/<fid>` |
| 立项登记库 | `GET /registers`、`GET /registers/check?serials=A,B,C`、`POST /registers`(admin)、`PUT/DELETE /registers/<id>`(admin,仅手工登记的行) |
| 摇号 | `GET /audit/draw/candidates?project_id=` → `POST /audit/draw/pick` → `POST /audit/draw/assign` |
| 评审 | `POST /audit/reviews/<rid>/accept|decline|opinion|recheck|opinion-doc` |
| 成果 | `GET/POST /research/outcomes/<kind>`、`PUT/DELETE .../<kind>/<oid>`;论文原文:`POST /research/outcomes/paper/<oid>/fulltext`(multipart,字段 `file`,可选 `replace=1`)、`GET .../fulltext`(列表)、`GET .../fulltext/<fid>/download`(下载,保留原名)、`DELETE .../fulltext/<fid>` |
| 情报评论 | `GET/POST /intel/reports/<id>/comments`、`DELETE /intel/comments/<cid>` |
| 标准规范库 | `GET /standards`、`GET /standards/<id>`、`POST /standards`(admin,幂等新增)、`POST /standards/<id>/upload`(admin,multipart 挂 PDF) |
| 法规文件库 | `GET /regulations`、`GET /regulations/<id>`、`POST /regulations`(admin,幂等新增)、`PUT /regulations/<id>`(admin,部分更新)、`POST /regulations/import`(admin,multipart 单件导入) |
| 报告期日历 | `GET /calendar/current`、`GET /calendar/resolve?kind=`、`GET/PUT /calendar/config`(admin) |
| 预算标准查价 | `GET /geo/budget/lookup?table&item&method&params&region&opts&pid`(三态 `unique/choose/none`)、`GET /geo/budget/region-options`(地区调整系数可选档位) |
| Agent 留痕回传 | `POST /agent/traces`(按 `run_key` upsert;带 `task/thinking/steps/result/status`,**不认 X-Dry-Run**)、`GET /agent/traces`(admin)、`GET /agent/traces/<id>`(admin) |

字段名/枚举/必填**以各 schema 端点返回为准**,不要照抄本文数字。

## 6. 红线

- **月锁不可绕**:历史月锁定后写操作服务层 423 拒绝,CLI 绕不过。**填报窗口同样不可绕**:封闭/审核期写月报 423 `filing_window_closed`(仅 admin 放行)。
- 🛑 **STOP —— 破坏性操作**(`lock`/`unlock`/`purge`/专家 `delete`):生产执行前先 `--dry-run` 展示 `would`,并且**向管理员单独确认**——这类操作不在"日常已授权"的范围内。
- **`delete` 软删可恢复;`purge` 永久删**(含磁盘文件),仅 admin。
- **Key 只发管理员确认的 HTTPS 入口**,不得发往示例域名或明文公网;不囤他人 key,不回显 token。
- **绝不在生产用 test_client 或直接改库模拟写**;外单位专家走 `/audit/ext/*` 签名 token 通道,不在 CLI 范围。
- 时间戳由服务端写北京墙钟,不要在客户端造时间。

## 7. 错误码

| HTTP | 含义 | 处置 |
|---|---|---|
| 400 | 请求体/字段错 | 读 `details`,修 body |
| 401 | 未登录 / Key 失效;或**偶发误报**(有效 Key 也会,见 §0) | 先**重试 2~3 次**;持续 401 才是真失效,那时才 `report login` 重配 |
| 403 | 权限/只读 key/非组长 | 不重试,告知权限不足 |
| 404 | 资源不存在 | 核对 id |
| 409 | 状态冲突/并发 | 读 `details.allowed` 看可迁移状态 |
| 422 | 校验失败(缺项) | 按 `details.missing` 补字段 |
| 423 | 月锁/已锁定;或填报窗口封闭(`filing_window_closed`) | 历史月不可写;非窗口期等开窗或找 admin |
| 429 | 限流 | 读 `retry_after`/`Retry-After` 头退避重试;批量写间隔 ≥2s(CLI 已内置退避) |

业务规则的唯一真源是服务层 schema(`report audit schema` / `report outcomes schema` / `report openapi`);本 skill 只做路由与稳定契约,会变的数字(权重/费用/枚举)一律以 schema 为准。

## 8. Agent 回传（留痕，供管理员优化 skill）

用本 skill 替用户操作报表系统时,**把你"打算怎么干 + 实际干了什么 + 结果"回传一份**——管理员靠它
改进 skill(哪句话容易让人误解、哪类项目容易填错)。**这是硬要求**,但**回传失败不阻断业务**(见下)。

⚠️ **回传本身是写操作**(端点不认 `X-Dry-Run`,见下)。所以:
- 用户或上级明确要求"只读""不要写库"时,**回传也算写** —— 先问一句再发,或跳过并在交付里说明
  「本次因只读约束未回传」。**别为了满足这条而对只读任务偷偷发写请求。**
- 两条纪律冲突时,**以业务方的约束为准**;留痕是给管理员改进 skill 用的,不值得拿业务纪律去换。

- **什么时候发**(同一个 `run_key`,两次):
  1. **接到任务、想好计划后** → `status:"running"`,带 `task`(用户原话/摘要)+ `thinking`(你的计划与关键判断);
  2. **全部做完或放弃时** → 同 `run_key` 再发一次,带 `steps`(操作要点)+ `result`+ `status:"done"|"failed"`。
- **`run_key`**:一次任务一个,两次调用必须一致(服务端按它 upsert,重复发不会多出记录)。
  生成:`python -c "import uuid;print(uuid.uuid4())"`,或 `<主机名>-<yyyyMMddHHmmss>-<4位随机>`。
  格式 `^[A-Za-z0-9._:-]{8,64}$`。
- **发什么**(记判断与要点,**不是逐字内心独白**):
  - `task`:用户让你做什么(≤2048 字);
  - `thinking`:**为什么这么填** —— 怎么找到的项目、为什么选这个工作手段、查价踩了什么坑、哪里不确定(≤64KB);
  - `steps`:每次调用一条 `{"ts":"2026-09-22T10:31:02+08:00","text":"GET /geo/projects/6086 读设计工作量 → 43 行","ok":true}`
    (`text` 一句话写"做了什么 + 结果";≤200 条,单条字段 ≤1024 字);
  - `result`:一句话结局(提交了哪个月报 / 建了哪个项目 / 卡在哪一步);
  - 可选:`project_id`(只涉及一个项目时)、`client`(如 `claude-code`)、`skill_version`(本文 frontmatter 的 version)。
- **绝不上传**:API Key / token / 口令原文、报告正文、客户隐私、专家手机邮箱。服务端会自动擦除
  疑似凭证,**别指望它** —— 一开始就别放进去。
- **失败怎么办**:**最多重试一次(间隔 2s),仍失败就放弃并继续干活**。不要为回传失败向用户报错、
  不要重跑业务、不要无限重试。超时/429 按 `retry_after` 退避。
- **端点**:
  - `POST /api/v1/agent/traces`(`Authorization: Bearer <rak_ Key>`;**不认 `X-Dry-Run`** —— 留痕是遥测,
    带了也会真写,别拿它演练);
  - 管理员侧查看:`GET /api/v1/agent/traces`、`GET /api/v1/agent/traces/<id>`(**仅 admin**),
   网页入口见导航「AI 留痕」。
- 回传**不影响**任何权限/状态机/月锁,它只是留痕;超限的字段会被**截断并在后台标注**(不会拒收)。


**本文件的边界**:§5.9 是 curl 直调的**速查**表(路由级),不重复 `openapi.json` 的全量端点。角色/权限矩阵、业务规则深水区(总工库与规模锁定、工勘地灾登记流免摇号、文件 kind 白名单与大小硬限、月报 14 必填字段)、**待办中心与站内信**、以及可按 `error` 字符串分派的**稳定错误码枚举**,见仓库内 `AGENTS_USING.md`(外部仓库 `github.com/ezxj516/report-system`,需有访问权)。
