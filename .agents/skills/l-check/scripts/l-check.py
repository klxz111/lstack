#!/usr/bin/env python3
"""Lstack 机械检查器。不判断语义，只检查约束有没有被遵守。

用法:
    python l-check.py anchor   <范围锁卡片路径>       # l-recon 结束: 查证锚点三行齐
    python l-check.py deferred <DEFERRED.md 路径>     # l-verify: 裁决完成 + 文件清空
    python l-check.py gate     <对话文本路径|->        # 新指令: 判定行有没有输出
    python l-check.py fast     <repo 路径> [基准ref]  # 宣称快车道: git diff 阈值
    python l-check.py rot      <工作区路径>            # 房子层感官: 扫腐烂信号(含 corrections 重复未升级)，只报告不阻塞

输出: PASS / FAIL + 具体缺失项。退出码 0=PASS, 1=FAIL。
例外: rot 永远 exit 0 —— 它是报告不是闸门，腐烂是程度问题不是二元约束。
"""

import sys
import re
import subprocess
from datetime import date
from pathlib import Path


def read(path):
    if path == "-":
        return sys.stdin.read()
    p = Path(path)
    if not p.exists():
        return None
    return p.read_text(encoding="utf-8")


def report(ok, missing, label):
    if ok:
        print(f"PASS  {label}")
        return 0
    print(f"FAIL  {label}")
    for m in missing:
        print(f"  - {m}")
    return 1


def cmd_anchor(args):
    text = read(args[0])
    if text is None:
        return report(False, [f"找不到范围锁卡片: {args[0]}"], "anchor")

    missing = []
    if "查证锚点" not in text:
        missing.append("缺少 '查证锚点' 字段")

    lines = text.splitlines()
    candidates = [i for i, l in enumerate(lines) if "查证锚点" in l]
    # 正文里可能提前出现关键词（如验收标准里提到"查证锚点三行齐"），
    # 取第一个其后能收满 3 条编号项的位置，而不是盲目取第一个匹配。
    block = []
    for start in candidates:
        trial = []
        for l in lines[start + 1 : start + 8]:
            s = l.strip()
            if s.startswith("**") and trial:
                break
            if re.match(r"^\d+\.", s):
                trial.append(s)
        if len(trial) >= 3:
            block = trial
            break
        if len(trial) > len(block):
            block = trial
    if candidates:
        if len(block) < 3:
            missing.append(f"查证锚点只有 {len(block)} 行，需要 3 行（命令/坑点/成功标志）")
        else:
            cmd = block[0]
            if not re.search(r"(curl|python|node|npm|git|bash|./|ds |dsh )", cmd):
                missing.append("第 1 行不像可直接执行的命令（应含 curl/python/node/dsh 等）")

    return report(not missing, missing, "anchor")


def cmd_deferred(args):
    text = read(args[0])
    if text is None:
        return report(False, [f"找不到 DEFERRED.md: {args[0]}"], "deferred")

    # 整段跳过 HTML 注释块（模板示例都在里面，不是真实条目）
    body_lines = []
    in_comment = False
    for l in text.splitlines():
        if "<!--" in l:
            in_comment = True
            continue
        if "-->" in l:
            in_comment = False
            continue
        if not in_comment:
            body_lines.append(l)
    body = "\n".join(body_lines)
    entries = re.findall(r"^##\s+(.+)$", body, re.M)
    missing = []
    p_count = 0

    for e in entries:
        if e.strip() in ("当前为空",):
            continue
        seg = body.split(f"## {e}")[-1].split("## ")[0] if f"## {e}" in body else ""
        has_verdict = bool(re.search(r"\[?[DPE]\]?[（(]", seg)) or bool(
            re.search(r"裁决[：:]\s*[DPE]\b", seg)
        )
        if not has_verdict:
            missing.append(f"'{e.strip()}' 没有裁决标记（[D]/[P]/[E] 或 D（丢弃））")
        if re.search(r"\[P\]|P（下轮", seg):
            p_count += 1
        if "待处理" in seg:
            missing.append(f"'{e.strip()}' 仍写着 '待处理' —— 绝不允许留过夜")

    if p_count > 1:
        missing.append(f"P（下轮 PRD）有 {p_count} 条，最多只能 1 条")

    residue = "".join(l for l in body.splitlines() if l.strip().startswith("## "))
    if "当前为空" not in text and entries and not missing:
        missing.append("验收结束时应清空文件（保留模板注释，删除所有条目）")

    return report(not missing, missing, "deferred")


def cmd_gate(args):
    text = read(args[0])
    if text is None:
        return report(False, [f"找不到对话文本: {args[0]}"], "gate")
    tail = text[-3000:]
    if "[l-hold 判定]" not in tail:
        return report(False, ["收到新指令但未输出 [l-hold 判定] 行 —— 禁止编辑"], "gate")
    m = re.search(r"\[l-hold 判定\].*?(类别[：:]\s*\S+)", tail, re.S)
    if not m or not re.search(r"事实错误|偏好|换方向", m.group(1)):
        return report(False, ["判定行缺少类别（事实错误/偏好/换方向）"], "gate")
    return report(True, [], "gate")


def cmd_fast(args):
    repo = Path(args[0])
    base = args[1] if len(args) > 1 else "HEAD"
    try:
        names = subprocess.check_output(
            ["git", "-C", str(repo), "diff", "--name-only", base],
            text=True, stderr=subprocess.DEVNULL,
        ).strip().splitlines()
    except Exception as e:
        return report(False, [f"git diff 失败: {e}"], "fast")
    names = [n for n in names if n]

    missing = []
    if len(names) > 1:
        missing.append(f"快车道要求单文件，实际改了 {len(names)} 个文件")
    if not names:
        return report(False, ["没有检测到改动"], "fast")

    arch = re.compile(r"(package\.json|pnpm-lock|tsconfig|AGENTS\.md|/schema|/migration|/types/|prisma)", re.I)
    for n in names:
        if arch.search(n):
            missing.append(f"{n} 属于架构/依赖文件，不能走快车道")

    try:
        num = subprocess.check_output(
            ["git", "-C", str(repo), "diff", "--numstat", base],
            text=True, stderr=subprocess.DEVNULL,
        ).strip().splitlines()
        total = sum(int(l.split()[0]) + int(l.split()[1]) for l in num if l.split()[0].isdigit())
        if total > 30:
            missing.append(f"快车道建议 ≤30 行改动，实际 {total} 行")
    except Exception:
        pass

    return report(not missing, missing, "fast")


def cmd_rot(args):
    """房子层的感官：扫描环境腐烂信号，输出带日期的报告。

    与其他子命令不同：永远 exit 0，不阻塞验收。
    腐烂是程度问题，不是二元约束；报告本身就是维护痕迹。
    只报机械可判定的四类：注释过期 / index 断链 / 规则无日期 / corrections 重复未升级。
    """
    root = Path(args[0]) if args else Path(".")
    if not root.exists():
        print(f"ROT  找不到路径: {root}")
        return 1

    today = date.today()
    SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".dsh"}
    CODE_EXT = {".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".java", ".rb", ".md"}
    findings = []

    # 1. 注释过期：date：YYYY-MM-DD 超过 90 天
    date_re = re.compile(r"date[：:]\s*(\d{4})-(\d{2})-(\d{2})")
    comment_files = 0
    for p in root.rglob("*"):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix not in CODE_EXT:
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except Exception:
            continue
        comment_files += 1
        for m in date_re.finditer(text):
            try:
                d = date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            except ValueError:
                continue
            age = (today - d).days
            if age > 90:
                line_no = text[: m.start()].count("\n") + 1
                findings.append(
                    ("STALE", f"{p.relative_to(root)}:{line_no}",
                     f"date={d.isoformat()} 已 {age} 天，默认不可信 → 复核或删")
                )

    # 2. index 断链：index 里的本地链接目标不存在
    #    index 的合法落点有两个（见 l-docs）：任意 index*.md、或 docs/README.md。
    #    只扫 index*.md 会漏掉后者，所以两处都收。
    link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
    link_count = 0
    index_targets = list(root.rglob("index*.md"))
    docs_readme = root / "docs" / "README.md"
    if docs_readme.is_file():
        index_targets.append(docs_readme)
    for p in index_targets:
        if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
            continue
        try:
            text = p.read_text(encoding="utf-8")
        except Exception:
            continue
        for m in link_re.finditer(text):
            target = m.group(1).strip().split("#")[0]
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            link_count += 1
            if not (p.parent / target).resolve().exists():
                line_no = text[: m.start()].count("\n") + 1
                findings.append(("BROKEN", f"{p.relative_to(root)}:{line_no}",
                                  f"index 断链: {target} → 可触及性崩塌"))

    # 3. AGENTS.md 段落无日期：整段找不到 date，无法判断保质期
    agents = root / "AGENTS.md"
    rule_count = 0
    if agents.exists():
        text = agents.read_text(encoding="utf-8")
        sections = re.split(r"^##\s+", text, flags=re.M)[1:]
        for sec in sections:
            title = sec.splitlines()[0].strip() if sec.splitlines() else ""
            if not title:
                continue
            rule_count += 1
            if not re.search(r"\d{4}-\d{2}-\d{2}", sec):
                findings.append(("UNDATED", f"AGENTS.md#{title}",
                                 "整段无 date，无法判断保质期 → 复核时优先确认"))

    # 4. corrections 重复未升级：同指纹(症状+根因)出现 ≥2 次且落点仍为"待升级"
    corr = root / "corrections.tsv"
    corr_rows = 0
    if corr.exists():
        try:
            lines = corr.read_text(encoding="utf-8").splitlines()
        except Exception:
            lines = []
        groups = {}
        for ln in lines:
            s = ln.strip()
            if not s or s.startswith("#"):
                continue
            cols = [c.strip().lstrip("\ufeff") for c in ln.split("\t")]
            if len(cols) < 4 or cols[0] in ("日期", "date"):
                continue
            corr_rows += 1
            fingerprint = (cols[1], cols[2])  # 症状 + 根因
            groups.setdefault(fingerprint, []).append(cols[3])
        for (symptom, cause), landings in groups.items():
            if len(landings) < 2:
                continue
            unresolved = [x for x in landings if x in ("", "待升级", "待定", "-", "TBD")]
            if unresolved:
                findings.append(
                    ("CORRECT", f"corrections.tsv#{symptom}",
                     f"同指纹出现 {len(landings)} 次，{len(unresolved)} 次落点仍是'待升级' → 必须升级成检查（l-correct）")
                )

    # 输出：带日期的报告，作为维护痕迹
    print(f"ROT REPORT  {today.isoformat()}  root={root}")
    print(f"  scanned: {comment_files} files / {link_count} links / {rule_count} rule sections / {corr_rows} corrections")
    if not findings:
        print("CLEAN  无腐烂信号")
        return 0

    order = {"BROKEN": 0, "STALE": 1, "UNDATED": 2, "CORRECT": 3}
    for kind, where, msg in sorted(findings, key=lambda x: order.get(x[0], 9)):
        print(f"{kind:<7} {where}  {msg}")
    print(f"-- {len(findings)} 个信号；rot 只报告不阻塞，删不删按 AGENTS.md 第 5 节授权执行")
    return 0


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    cmd, args = sys.argv[1], sys.argv[2:]
    handlers = {
        "anchor": cmd_anchor,
        "deferred": cmd_deferred,
        "gate": cmd_gate,
        "fast": cmd_fast,
        "rot": cmd_rot,
    }
    if cmd not in handlers:
        print(f"未知子命令: {cmd}\n")
        print(__doc__)
        return 2
    return handlers[cmd](args)


if __name__ == "__main__":
    sys.exit(main())
