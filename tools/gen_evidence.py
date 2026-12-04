#!/usr/bin/env python3
"""Generate detailed evidence lists for the Tavaan-Docs critique appendix."""
import os, re, json, collections, subprocess

import sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
ROOT = ROOT.rstrip("/")
OUT = os.environ.get("EVIDENCE_DIR", "evidence-out")
os.makedirs(OUT, exist_ok=True)

md_files = []
for dirpath, _, filenames in os.walk(ROOT):
    if ".git" in dirpath:
        continue
    for f in filenames:
        if f.endswith(".md"):
            md_files.append(os.path.join(dirpath, f))

ev = {}

# ---------- 1) Broken links, grouped by root cause ----------
link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
broken = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    base = os.path.dirname(p)
    for m in link_re.finditer(txt):
        t = m.group(1).strip()
        if t.startswith(("http://", "https://", "mailto:", "#")):
            continue
        pp = t.split("#")[0]
        if not pp:
            continue
        full = os.path.normpath(os.path.join(base, pp))
        if not os.path.exists(full):
            broken.append({"file": os.path.relpath(p, ROOT), "target": t})

files_with_broken = sorted(set(b["file"] for b in broken))
# group by target
by_target = collections.Counter(b["target"] for b in broken)
ev["broken_total"] = len(broken)
ev["broken_files_total"] = len(files_with_broken)
ev["broken_by_target"] = by_target.most_common(30)
json.dump(broken, open(f"{OUT}/broken_links.json", "w"), ensure_ascii=False, indent=1)

# missing 00-فهرست.md check: which section dirs lack an index
sections = sorted(os.listdir(os.path.join(ROOT, "tavaan")))
missing_index = []
for s in sections:
    sp = os.path.join(ROOT, "tavaan", s)
    if not os.path.isdir(sp):
        continue
    if not any(f.startswith("00-") and f.endswith(".md") for f in os.listdir(sp)):
        missing_index.append(s)
ev["sections_without_00_index"] = missing_index

# ---------- 2) CJK-contaminated files (full list) ----------
cjk = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff]")
cjk_files = []
cjk_total_chars = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    hits = cjk.findall(txt)
    if hits:
        cjk_files.append({"file": os.path.relpath(p, ROOT), "count": len(hits), "sample": "".join(hits[:10])})
        cjk_total_chars += len(hits)
ev["cjk_files_total"] = len(cjk_files)
ev["cjk_total_chars"] = cjk_total_chars
json.dump(sorted(cjk_files, key=lambda x: -x["count"]), open(f"{OUT}/cjk_files.json", "w"), ensure_ascii=False, indent=1)

# which standard file names carry CJK?
cjk_by_stdfile = collections.Counter()
for c in cjk_files:
    cjk_by_stdfile[os.path.basename(c["file"])] += 1
ev["cjk_by_stdfile"] = cjk_by_stdfile.most_common(15)

# ---------- 3) Persian typography: exact counts ----------
typo_patterns = {
    "مربوع (درست: مربوط)": re.compile("مربوع"),
    "منتقط (درست: منقطع)": re.compile("منتقط"),
    "فlood (ترکیب فارسی/انگلیسی)": re.compile("فlood"),
    "تعمییق": re.compile("تعمییق"),
    "ابهااد": re.compile("ابهااد"),
    "ی عربی (U+064A)": re.compile("ي"),
    "ك عربی (U+0643)": re.compile("ك"),
    "می با فاصله (بدون نیم‌فاصله)": re.compile(r"می [شدهبر]"),
}
typo = {}
for name, rx in typo_patterns.items():
    total = 0
    nfiles = 0
    fl = []
    for p in md_files:
        txt = open(p, encoding="utf-8").read()
        k = len(rx.findall(txt))
        if k:
            total += k
            nfiles += 1
            fl.append({"file": os.path.relpath(p, ROOT), "count": k})
    typo[name] = {"occurrences": total, "files": nfiles}
    if name == "فlood (ترکیب فارسی/انگلیسی)":
        json.dump(fl, open(f"{OUT}/flood_files.json", "w"), ensure_ascii=False, indent=1)
    if name == "منتقط (درست: منقطع)":
        json.dump(sorted(fl, key=lambda x: (-x["count"], x["file"])), open(f"{OUT}/montaghat_files.json", "w"), ensure_ascii=False, indent=1)
ev["typography"] = typo

# ZWNJ vs space stats
zwnj = space = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    zwnj += len(re.findall(r"می\u200c[شدهبرتگ]", txt))
    space += len(re.findall(r"می [شدهبرتگ]", txt))
ev["zwnj_correct"] = zwnj
ev["space_wrong"] = space

# ---------- 4) DEEPEN markers ----------
mk = collections.Counter()
mk_files = 0
mk_by_stdfile = collections.Counter()
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    ms = re.findall(r"<!-- (A\d-DEEPEN[\w-]*) -->", txt)
    if ms:
        mk_files += 1
        mk_by_stdfile[os.path.basename(p)] += 1
        for m in ms:
            mk[m] += 1
ev["deepen_files"] = mk_files
ev["deepen_markers"] = dict(mk)
ev["deepen_by_stdfile_top"] = mk_by_stdfile.most_common(10)

# ---------- 5) Duplicate H2 examples ----------
dup_files = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    h2 = re.findall(r"^## (.+)$", txt, re.M)
    c = collections.Counter(h2)
    d = {k: v for k, v in c.items() if v > 1}
    if d:
        dup_files.append({"file": os.path.relpath(p, ROOT), "dups": d})
ev["dup_h2_files"] = len(dup_files)
json.dump(dup_files, open(f"{OUT}/dup_h2.json", "w"), ensure_ascii=False, indent=1)

# ---------- 6) Git statistics ----------
def git(*args):
    return subprocess.run(["git", "-C", ROOT] + list(args), capture_output=True, text=True).stdout.strip()
total_commits = git("rev-list", "--count", "HEAD")
authors = git("log", "--format=%an").splitlines()
first = git("log", "--reverse", "--format=%ad", "--date=iso").splitlines()[0]
last = git("log", "-1", "--format=%ad", "--date=iso")
ev["git"] = {
    "commits": total_commits,
    "authors": dict(collections.Counter(authors)),
    "first_commit": first,
    "last_commit": last,
}

# repo size / file stats
total_files = sum(len(f) for _, _, f in os.walk(ROOT) if ".git" not in _)
size = subprocess.run(["du", "-sh", ROOT], capture_output=True, text=True).stdout.split()[0]
ev["repo"] = {"md_files": len(md_files), "total_files": total_files, "size": size}

# ---------- 7) Specific spot-checks ----------
spot = {}
# README claims
r = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()
spot["readme_php_version"] = re.findall(r"PHP[^\n]{0,60}(8\.\d[^\n]{0,10})", r)[:5]
spot["readme_has_no_broken_link_rule"] = bool(re.search(r"لینک شکسته|لینک‌های شکسته|بدون لینک", r))
spot["readme_engine_count_claims"] = re.findall(r"\b(124|۱۲۴)\b", r)[:5]
# PHP 8.4 docs
p84 = os.path.join(ROOT, "tavaan/10-php-8.4/03-موارد-منسوخ.md")
spot["php84_file_exists"] = os.path.exists(p84)
# security layer 14 -> API Resource (104)
sec20 = os.path.join(ROOT, "tavaan/07-امنیت/01-بیست-لایه-امنیتی.md")
if os.path.exists(sec20):
    t = open(sec20, encoding="utf-8").read()
    m = re.search(r"لایه\s*چهاردهم[\s\S]{0,600}", t)
    spot["layer14_excerpt"] = m.group(0)[:400].replace("\n", " ⏎ ") if m else None
    m2 = re.search(r"API Resource\s*\(?104\)?", t)
    spot["layer14_refs_104"] = bool(m2)
# engine 104 actual name
d104 = os.path.join(ROOT, "tavaan/02-موتورها")
n104 = None
for cat in os.listdir(d104):
    catp2 = os.path.join(d104, cat)
    if not os.path.isdir(catp2):
        continue
    for eng in os.listdir(catp2):
        if eng.startswith("104-"):
            n104 = f"{cat}/{eng}"
spot["engine_104_actual"] = n104
# roadmap step 11
g11 = os.path.join(ROOT, "tavaan/15-نقشه-راه-اتمیک/گام-11.md")
if os.path.exists(g11):
    t = open(g11, encoding="utf-8").read()
    spot["g11_tool_names"] = re.findall(r"(PHPUnit|PHPStan|Xdebug|PHPUnit|Psalm|PHPCS)", t)[:10]
    spot["g11_atomic_steps"] = re.findall(r"گام اتمی\s*11\.\d+", t)
    spot["g11_excerpt_300"] = t[:300].replace("\n", " ⏎ ")
# ADR-001 title
adr1 = os.path.join(ROOT, "tavaan/18-adr/ADR-001.md")
if os.path.exists(adr1):
    t = open(adr1, encoding="utf-8").read()
    spot["adr001_title"] = (re.search(r"^#\s+(.+)$", t, re.M).group(1) if re.search(r"^#\s+(.+)$", t, re.M) else None)
# 16-references.md claims about ADR-001
refs_sample = []
refs_wrong = 0
refs_checked = 0
for dirpath, _, fs in os.walk(os.path.join(ROOT, "tavaan/02-موتورها")):
    if "16-references.md" in fs:
        t = open(os.path.join(dirpath, "16-references.md"), encoding="utf-8").read()
        refs_checked += 1
        m = re.search(r"ADR-001[^\n]{0,120}", t)
        if m:
            snippet = m.group(0)
            refs_sample.append({"dir": os.path.relpath(dirpath, ROOT), "snippet": snippet[:120]})
            if re.search(r"موتور\s*محور|موتورمحور|engine", snippet, re.I):
                refs_wrong += 1
spot["references_checked"] = refs_checked
spot["references_wrong_adr001"] = refs_wrong
spot["references_sample"] = refs_sample[:4]
# license doc
lic = os.path.join(ROOT, "tavaan/19-حاکمیت-و-مشارکت/04-ساختار-مجوزدهی.md")
if os.path.exists(lic):
    t = open(lic, encoding="utf-8").read()
    spot["license_doc_claims"] = re.findall(r"(CC BY[- ]SA[^\n]{0,40}|MIT|Apache|AGPL[^\n]{0,30})", t)[:6]
spot["license_file_exists"] = os.path.exists(os.path.join(ROOT, "LICENSE"))
spot["ci_exists"] = os.path.exists(os.path.join(ROOT, ".github/workflows"))
spot["security_md_exists"] = os.path.exists(os.path.join(ROOT, "SECURITY.md"))
spot["contributing_exists"] = os.path.exists(os.path.join(ROOT, "CONTRIBUTING.md"))
# ADR-013 and 200-line rule
adr13 = os.path.join(ROOT, "tavaan/18-adr/ADR-013.md")
if os.path.exists(adr13):
    t = open(adr13, encoding="utf-8").read()
    spot["adr13_title"] = re.search(r"^#\s+(.+)$", t, re.M).group(1) if re.search(r"^#\s+(.+)$", t, re.M) else None
    spot["adr13_has_200_line_rule"] = bool(re.search(r"200\s*خط", t))
idx15 = os.path.join(ROOT, "tavaan/15-نقشه-راه-اتمیک/00-فهرست.md")
if os.path.exists(idx15):
    t = open(idx15, encoding="utf-8").read()
    m = re.search(r"[^\n]{0,80}ADR-013[^\n]{0,120}", t)
    spot["roadmap_attr_to_adr13"] = m.group(0) if m else None
ev["spot"] = spot

# ---------- 8) Word count ----------
words = 0
for p in md_files:
    words += len(open(p, encoding="utf-8").read().split())
ev["total_words"] = words

# ---------- 9) placeholder counts separate ----------
ph = {"به‌زودی": 0, "در حال تکمیل": 0, "TODO": 0, "FIXME": 0}
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    ph["به‌زودی"] += len(re.findall("به‌زودی", txt))
    ph["در حال تکمیل"] += len(re.findall("در حال تکمیل", txt))
    ph["TODO"] += len(re.findall(r"\bTODO\b", txt))
    ph["FIXME"] += len(re.findall(r"\bFIXME\b", txt))
ev["placeholders"] = ph

# ---------- 10) mermaid / php ----------
mer_files = sum(1 for p in md_files if re.search(r"```mermaid", open(p, encoding="utf-8").read()))
php_files = sum(1 for p in md_files if re.search(r"```php", open(p, encoding="utf-8").read()))
ev["files_with_mermaid"] = mer_files
ev["files_with_php"] = php_files

# ---------- 11) component count precisely ----------
def count_components():
    n = 0
    for base in ["tavaan/02-موتورها", "tavaan/03-سرویس‌ها", "tavaan/01-اجزای-ششگانه"]:
        b = os.path.join(ROOT, base)
        for cat in os.listdir(b):
            catp = os.path.join(b, cat)
            if os.path.isdir(catp):
                n += sum(1 for e in os.listdir(catp) if os.path.isdir(os.path.join(catp, e)))
    return n
ev["n_components_precise"] = count_components()
STD = {"README.md","Agent.md","01-goal-scope.md","02-concepts.md","03-architecture.md",
"04-public-api.md","05-behavior.md","06-config.md","07-contracts.md","08-extensibility.md",
"09-security.md","10-performance.md","11-error-handling.md","12-testing.md","13-example.md",
"14-acceptance.md","15-limitations.md","16-references.md","17-machine-readable.md"}
perfect = 0
for base in ["tavaan/02-موتورها", "tavaan/03-سرویس‌ها", "tavaan/01-اجزای-ششگانه"]:
    b = os.path.join(ROOT, base)
    for cat in os.listdir(b):
        catp = os.path.join(b, cat)
        if os.path.isdir(catp):
            for e in os.listdir(catp):
                ep = os.path.join(catp, e)
                if os.path.isdir(ep) and set(os.listdir(ep)) == STD:
                    perfect += 1
ev["components_with_exact_19_files"] = perfect

json.dump(ev, open("/home/z/my-project/scripts/evidence/evidence.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(ev, ensure_ascii=False, indent=1)[:6000])
