#!/usr/bin/env python3
"""SKILL.md 的结构闸门 —— 真源这一侧的第一道防线。

为什么放在真源仓库:report-system 那份是自动同步的镜像,等它那边测试变红时
坏内容已经在路上了。真正该拦住的是**还没提交的这次改动**,所以闸门放这里。

注意 `_version` 的取法要容忍 CRLF:本仓库钉了 `* text=auto eol=lf`,但
别处(比如 report-system 的 Windows 检出)一样会读出 CRLF —— 那里踩过坑,
多行模式下 `$` 不匹配 `\\r` 与 `\\n` 之间,整段失配会把版本读成 None。
"""

import re
import sys
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "SKILL.md"

# 能力板块标记 —— 与 report-system/tests/test_skill_doc.py 同口径。
# 少一个,下载方的 agent 就少一块能力地图。
MARKERS = [
    "## 5. 能力地图",
    "### 地质项目与月报",
    "### 内审 BPM",
    "### 内审历史补录",
    "### 科研项目与收入",
    "### 科研成果",
    "### 报表导出",
    "### 账号 / 部门",
    "### 培训台账",
    "### 情报日报/月报",
    "### 报告期日历",
    "### 标准规范库",
    "### 法规文件库",
    "### 无 CLI 直调 HTTP",
    "## 6. 红线",
    "## 7. 错误码",
    "## 8. Agent 回传",
]

# 正文必须把「以 schema 为准」这条指向权威端点,否则 agent 会去背过期枚举。
SCHEMA_ENDPOINTS = ["openapi.json", "/audit/schema", "outcomes/schema"]

# 个人机器路径对下载方是噪音,且会让正文看起来像只在本机成立。
BAD_PATHS = ["/Users/", "~/Projects/", "D:\\"]

errors = []


def fail(msg):
    errors.append(msg)


def main():
    if not SKILL.is_file():
        fail(f"SKILL.md 不存在: {SKILL}")
        return

    raw = SKILL.read_bytes()
    if b"\r" in raw:
        fail("SKILL.md 含 CR 字符(CRLF);本仓库要求 LF")

    text = raw.decode("utf-8").replace("\r\n", "\n")

    # —— 存根闸门:宁可拒收,也不能让空壳覆盖完整版 ——
    if re.search(r"^version: .*-stub", text, re.M):
        fail("frontmatter 的 version 是 *-stub —— 这是薄存根,不是完整正文")
    if "本文件为存根" in text:
        fail("正文含「本文件为存根」声明")

    lines = text.splitlines()
    if len(lines) <= 100:
        fail(f"正文只有 {len(lines)} 行(要求 >100)——疑似被截断")

    # —— frontmatter ——
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        fail("开头不是合法的 frontmatter 块(--- ... ---)")
    else:
        fm = m.group(1)
        for key in ("name", "description", "version"):
            if not re.search(rf"^{key}: \S", fm, re.M):
                fail(f"frontmatter 缺 {key}")
        vm = re.search(r"^version:[ \t]*(\S+)[ \t\r]*$", fm, re.M)
        if vm:
            try:
                tuple(int(x) for x in vm.group(1).split("."))
            except ValueError:
                fail(f"version 不是数字段格式: {vm.group(1)!r}")

    # —— 板块完整性 ——
    missing = [k for k in MARKERS if k not in text]
    if missing:
        fail("缺少能力板块: " + ", ".join(missing))

    for ep in SCHEMA_ENDPOINTS:
        if ep not in text:
            fail(f"正文未指向权威 schema 端点: {ep}")

    for bad in BAD_PATHS:
        if bad in text:
            fail(f"正文含个人机器路径 {bad!r},对下载方是噪音/误导")

    if errors:
        print("SKILL.md 校验失败:\n", file=sys.stderr)
        for e in errors:
            print(f"  ✗ {e}", file=sys.stderr)
        sys.exit(1)

    print(f"SKILL.md 校验通过({len(lines)} 行,{len(raw)} 字节,板块 {len(MARKERS)} 个齐全)")


if __name__ == "__main__":
    main()
