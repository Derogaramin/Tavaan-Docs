#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""چک‌گرِ CI (تک‌گذر و سریع) — دروازهٔ پذیرش مستندات Tavaan-Docs.

خروجی: اگر هر یک از شمارنده‌های بحرانی > ۰ باشد با exit 1 خارج می‌شود.
بررسی‌ها: پیوند شکسته، کاراکتر CJK، نشانگر DEEPEN، H2 تکراری، املای سیاهه،
وجود LICENSE/SECURITY.md/CONTRIBUTING.md.
"""
import os, re, sys, collections

ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
ROOT = os.path.abspath(ROOT)

md = []
for dp, _, fs in os.walk(ROOT):
    if "/.git" in dp or "/upload" in dp or "/scripts" in dp or "/skills" in dp or "/tools" in dp:
        continue
    for f in fs:
        if f.endswith(".md"):
            md.append(os.path.join(dp, f))

cjk = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff]")
link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
deepen_re = re.compile(r"<!-- A\d[\w-]*-DEEPEN[\w-]* -->")
SPELL = [("مربوع", "مربوط"), ("منتقط", "منقطع"), ("فlood", "فلود"), ("تعمییق", "تعمیق")]

res = {"broken_links": 0, "cjk_files": 0, "deepen_files": 0, "dup_h2_files": 0,
       "spell_files": 0, "files": len(md)}
for p in md:
    try:
        t = open(p, encoding="utf-8").read()
    except Exception:
        continue
    if cjk.search(t):
        res["cjk_files"] += 1
    if deepen_re.search(t):
        res["deepen_files"] += 1
    for a, _ in SPELL:
        if a in t:
            res["spell_files"] += 1
            break
    h2 = re.findall(r"^## .+$", t, re.M)
    if any(v > 1 for v in collections.Counter(h2).values()):
        res["dup_h2_files"] += 1
    b = os.path.dirname(p)
    for m in link_re.finditer(t):
        tg = m.group(1).strip()
        if tg.startswith(("http://", "https://", "mailto:", "#")):
            continue
        pp = tg.split("#")[0]
        if not pp:
            continue
        if not os.path.exists(os.path.normpath(os.path.join(b, pp))):
            res["broken_links"] += 1

missing = [f for f in ["LICENSE", "SECURITY.md", "CONTRIBUTING.md"]
           if not os.path.exists(os.path.join(ROOT, f))]

print("files:", res["files"])
print("broken_links:", res["broken_links"])
print("cjk_files:", res["cjk_files"])
print("deepen_files:", res["deepen_files"])
print("dup_h2_files:", res["dup_h2_files"])
print("spell_files:", res["spell_files"])
print("missing_root_files:", missing)

failed = (res["broken_links"] > 0 or res["cjk_files"] > 0 or res["deepen_files"] > 0
          or res["dup_h2_files"] > 0 or res["spell_files"] > 0 or bool(missing))
print("RESULT:", "FAIL" if failed else "PASS")
sys.exit(1 if failed else 0)
