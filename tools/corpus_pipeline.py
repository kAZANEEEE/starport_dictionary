# -*- coding: utf-8 -*-
"""语料库流水线：校验 → 测试 → 生成目录 → 更新 manifest → 提交。

用法：
    py -3 tools/corpus_pipeline.py            # 全跑，全绿就提交
    py -3 tools/corpus_pipeline.py --dry      # 只检查，不提交
    py -3 tools/corpus_pipeline.py --push     # 全绿后尝试推送（需要代理）

设计原则（踩过的坑）：
- 任何一步不绿就**中止**，并且不提交——半成品不进仓库。
- 提交信息自动带条数与校验结果，不用手写。
- 推送默认关闭：本机代理常关，直连会超时。
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import time
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
PACKS = ROOT / "knowledge-packs"
REPORT = ROOT / "build" / "verify-report.json"

GREEN, RED, DIM, END = "\033[32m", "\033[31m", "\033[2m", "\033[0m"


def run(cmd: list[str], cwd: Path = ROOT, env_extra: dict | None = None,
        timeout: int = 1800) -> tuple[int, str]:
    import os

    env = dict(os.environ)
    env["PYTHONPATH"] = str(SRC)
    env["PYTHONIOENCODING"] = "utf-8"
    if env_extra:
        env.update(env_extra)
    t0 = time.time()
    proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=env, timeout=timeout)
    out = (proc.stdout or "") + (proc.stderr or "")
    print(f"{DIM}   ${' '.join(cmd)}  ({time.time() - t0:.1f}s, exit={proc.returncode}){END}")
    return proc.returncode, out


def step(title: str) -> None:
    print(f"\n{'=' * 60}\n{title}\n{'=' * 60}")


def main() -> int:
    dry = "--dry" in sys.argv
    do_push = "--push" in sys.argv
    t_start = time.time()

    # ---------- 4. 同步 manifest 的 entry_count ----------
    step("0/5 同步各包 manifest.entry_count")
    total_entries = 0
    for manifest in sorted(PACKS.glob("*/manifest.json")):
        data = json.loads(manifest.read_text(encoding="utf-8"))
        n = len(list((manifest.parent / "entries").glob("*.md")))
        total_entries += n
        if data.get("entry_count") != n:
            data["entry_count"] = n
            manifest.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f"   {manifest.parent.name}: {n} 条（已更新）")
        else:
            print(f"   {manifest.parent.name}: {n} 条（无变化）")

    # ---------- 1. 条目校验（含 Rust 编译运行） ----------
    step("1/5 校验：逐条真跑代码")
    code, out = run([sys.executable, "tools/verify_entries.py"])
    if code != 0:
        print(f"{RED}校验脚本本身出错{END}\n{out[-1500:]}")
        return 1
    if not REPORT.is_file():
        print(f"{RED}没有生成 {REPORT.name}{END}")
        return 1
    items = json.loads(REPORT.read_text(encoding="utf-8"))
    from collections import Counter

    verdicts = Counter(i["verdict"] for i in items)
    passed = verdicts.get("pass", 0) + verdicts.get("ok", 0)
    failed = [i for i in items if i["verdict"] not in ("pass", "ok")]
    print(f"  条目总数 {len(items)}：通过 {passed}，失败 {len(failed)}")
    if failed:
        for f in failed[:12]:
            print(f"  {RED}✗ {f['id']}{END} {(f.get('detail') or '')[:140]}")
        print(f"{RED}有失败条目，中止（不提交）{END}")
        return 1
    print(f"  {GREEN}全部通过{END}")

    # ---------- 2. 单元测试 ----------
    step("2/5 单元测试 pytest")
    code, out = run([sys.executable, "-m", "pytest", "-q"], env_extra={"QT_QPA_PLATFORM": "offscreen"})
    tail = [ln for ln in out.strip().splitlines() if ln.strip()][-3:]
    for ln in tail:
        print("   " + ln)
    if code != 0:
        print(f"{RED}测试没全绿，中止{END}")
        return 1
    m = re.search(r"召回@(\d+)：\d+/\d+ = ([\d.]+)%", out)
    recall = f"召回@{m.group(1)} = {m.group(2)}%" if m else "召回数字未取到"
    print(f"  {GREEN}测试通过{END}  {DIM}{recall}{END}")

    # ---------- 3. 目录与词表文档 ----------
    step("3/5 生成 CATALOG 与词表文档")
    for tool in ("tools/gen_catalog.py", "tools/gen_primitives_doc.py"):
        if not (ROOT / tool).is_file():
            print(f"   {DIM}跳过（不存在）：{tool}{END}")
            continue
        code, out = run([sys.executable, tool])
        if code != 0:
            print(f"{RED}{tool} 失败{END}\n{out[-800:]}")
            return 1
    print(f"  {GREEN}生成完成{END}")

    # ---------- 5. 提交 ----------
    step("5/5 提交")
    code, out = run(["git", "status", "--porcelain"])
    changed = [ln for ln in out.splitlines() if ln.strip()]
    print(f"   变更文件 {len(changed)} 个")
    if not changed:
        print("   没有变更，跳过提交")
        return 0
    if dry:
        for ln in changed[:20]:
            print("   " + ln)
        print(f"{GREEN}--dry 模式：检查全绿，未提交{END}")
        return 0

    run(["git", "add", "-A"])
    msg = (f"语料库扩充：共 {total_entries} 条（校验 {passed}/{len(items)} 通过，pytest 全绿）\n\n"
           f"- 条目总数 {total_entries}（python + rust 两个包）\n"
           f"- 逐条真跑：Python 用 python -I 隔离执行，Rust 用 rustc 编译后运行\n"
           f"- CATALOG / 词表文档由脚本重新生成\n")
    code, out = run(["git", "commit", "-m", msg])
    if code != 0:
        print(f"{RED}提交失败{END}\n{out[-800:]}")
        return 1
    head = subprocess.run(["git", "log", "-1", "--format=%h %s"], cwd=str(ROOT),
                          capture_output=True, text=True, encoding="utf-8").stdout.strip()
    print(f"   {GREEN}已提交：{head}{END}")

    if do_push:
        step("附加：推送")
        code, out = run(["git", "push", "origin", "main"], timeout=180)
        print(f"   {GREEN if code == 0 else RED}push exit={code}{END}")
        if code != 0:
            print("   （代理没开就走不通，属于预期；本地提交已保存）")

    print(f"\n{GREEN}流水线完成，用时 {time.time() - t_start:.1f}s{END}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
