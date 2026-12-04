#!/usr/bin/env python3
"""Tavaan-Docs deep audit script — evidence-based checks."""
import os, re, hashlib, json, collections

import sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
ROOT = ROOT.rstrip("/")
report = {}

md_files = []
for dirpath, dirnames, filenames in os.walk(ROOT):
    if ".git" in dirpath:
        continue
    for f in filenames:
        if f.endswith(".md"):
            md_files.append(os.path.join(dirpath, f))

report["total_md"] = len(md_files)

# 1) Standard 19-file audit structure per component folder
STD = {"README.md","Agent.md","01-goal-scope.md","02-concepts.md","03-architecture.md",
"04-public-api.md","05-behavior.md","06-config.md","07-contracts.md","08-extensibility.md",
"09-security.md","10-performance.md","11-error-handling.md","12-testing.md","13-example.md",
"14-acceptance.md","15-limitations.md","16-references.md","17-machine-readable.md"}

components = []  # all dirs that look like component audit folders
for base in ["tavaan/02-موتورها", "tavaan/03-سرویس‌ها", "tavaan/01-اجزای-ششگانه"]:
    b = os.path.join(ROOT, base)
    for cat in sorted(os.listdir(b)):
        catp = os.path.join(b, cat)
        if not os.path.isdir(catp):
            continue
        for eng in sorted(os.listdir(catp)):
            engp = os.path.join(catp, eng)
            if os.path.isdir(engp):
                files = set(os.listdir(engp))
                missing = STD - files
                extra = files - STD
                components.append({"path": os.path.relpath(engp, ROOT),
                                   "n_files": len(files), "missing": sorted(missing), "extra": sorted(extra)})

report["n_components"] = len(components)
bad_struct = [c for c in components if c["missing"] or c["extra"]]
report["bad_structure"] = len(bad_struct)
report["bad_structure_examples"] = bad_struct[:10]

# 2) DOC ID uniqueness
ids = []
for p in md_files:
    try:
        txt = open(p, encoding="utf-8").read()
    except Exception as e:
        continue
    for m in re.finditer(r"DOC-[A-Z]+-\d+", txt):
        ids.append((m.group(0), os.path.relpath(p, ROOT)))
id_count = collections.Counter(i for i, _ in ids)
dup_ids = {k: v for k, v in id_count.items() if v > 1}
report["total_doc_id_occurrences"] = len(ids)
report["unique_doc_ids"] = len(id_count)
report["doc_ids_appearing_in_multiple_files"] = len(dup_ids)

# Files that DECLARE an ID (usually in title/header)
declared = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    m = re.search(r"(?:شناسه|ID)[^\n]{0,30}(DOC-[A-Z]+-\d+)", txt[:3000])
    if m:
        declared.append((m.group(1), os.path.relpath(p, ROOT)))
decl_count = collections.Counter(i for i, _ in declared)
report["declared_ids"] = len(declared)
report["declared_ids_unique"] = len(decl_count)
report["declared_id_conflicts"] = {k: v for k, v in decl_count.items() if v > 1}

# 3) Broken local links
link_re = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
broken = []
checked = ok = external = anchoronly = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    base_dir = os.path.dirname(p)
    for m in link_re.finditer(txt):
        target = m.group(1).strip()
        if target.startswith(("http://", "https://", "mailto:", "#")):
            if target.startswith("#"):
                anchoronly += 1
            else:
                external += 1
            continue
        path_part = target.split("#")[0]
        if not path_part:
            anchoronly += 1
            continue
        full = os.path.normpath(os.path.join(base_dir, path_part))
        checked += 1
        if not os.path.exists(full):
            broken.append({"file": os.path.relpath(p, ROOT), "target": target})

report["internal_links_checked"] = checked
report["external_links"] = external
report["broken_links"] = len(broken)
report["broken_examples"] = broken[:25]

# 4) Image references
img_re = re.compile(r"!\[[^\]]*\]\(([^)]+)\)")
imgs = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    for m in img_re.finditer(txt):
        imgs += 1
report["images"] = imgs

# 5) Depth: lines & bytes distribution
lines_list, bytes_list = [], []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    lines_list.append(txt.count("\n") + 1)
    bytes_list.append(os.path.getsize(p))
lines_list.sort(); bytes_list.sort()
def pct(a, q):
    return a[int(q * (len(a) - 1))]
report["files_under_20_lines"] = sum(1 for l in lines_list if l < 20)
report["files_under_50_lines"] = sum(1 for l in lines_list if l < 50)
report["median_lines"] = pct(lines_list, 0.5)
report["p10_lines"] = pct(lines_list, 0.1)
report["p90_lines"] = pct(lines_list, 0.9)
report["median_bytes"] = pct(bytes_list, 0.5)

# 6) Duplication: normalized content hash (strip paths/IDs)
norm_hash = collections.Counter()
group_examples = collections.defaultdict(list)
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    t = re.sub(r"DOC-[A-Z]+-\d+", "DOC-X", txt)
    t = re.sub(r"\s+", " ", t).strip()
    h = hashlib.md5(t.encode()).hexdigest()
    norm_hash[h] += 1
    group_examples[h].append(os.path.relpath(p, ROOT))
dup_groups = {h: c for h, c in norm_hash.items() if c > 1}
report["exact_duplicate_groups"] = len(dup_groups)
report["exact_duplicate_files"] = sum(dup_groups.values())
top_dups = sorted(dup_groups.items(), key=lambda kv: -kv[1])[:8]
report["top_duplicate_groups"] = [{"count": c, "example": group_examples[h][0], "other": group_examples[h][1]} for h, c in top_dups]

# near-dup: first 300 chars signature
sig = collections.defaultdict(list)
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    body = re.sub(r"^#.*?\n", "", txt)
    s = re.sub(r"\s+", " ", body)[:400]
    if len(s) > 200:
        sig[s].append(os.path.relpath(p, ROOT))
near = {k: v for k, v in sig.items() if len(v) > 1}
report["near_duplicate_groups"] = len(near)
report["near_duplicate_files"] = sum(len(v) for v in near.values())
report["near_dup_examples"] = sorted(near.values(), key=len, reverse=True)[:5]

# 7) Placeholders / TODO
ph_re = re.compile(r"TODO|FIXME|در حال تکمیل|بعداً تکمیل|XXX|placeholder|coming soon|به‌زودی", re.I)
ph_hits = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    for m in ph_re.finditer(txt):
        ph_hits.append({"file": os.path.relpath(p, ROOT), "frag": txt[max(0, m.start()-40):m.end()+40].replace("\n", " ")})
report["placeholder_hits"] = len(ph_hits)
report["placeholder_examples"] = ph_hits[:10]

# 8) Secrets
sec_re = re.compile(r"(api[_-]?key|secret|token|password|passwd)\s*[:=]\s*['\"]?[A-Za-z0-9+/]{16,}", re.I)
secrets = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    for m in sec_re.finditer(txt):
        secrets.append({"file": os.path.relpath(p, ROOT), "frag": txt[max(0, m.start()-30):m.end()+10].replace("\n", " ")})
report["secret_hits"] = len(secrets)
report["secret_examples"] = secrets[:5]

# 9) Persian typography issues
typo_checks = {
    "می شود (بدون نیم‌فاصله)": re.compile(r"می [شدهبر]"),
    "نمی شود": re.compile(r"نمی [شدهبر]"),
    "ي عربی": re.compile(r"ي"),
    "ك عربی": re.compile(r"ك"),
    "ها جداشده": re.compile(r"\w ها "),
}
typo_stats = {}
typo_examples = {}
for name, rx in typo_checks.items():
    n = 0
    ex = []
    for p in md_files:
        txt = open(p, encoding="utf-8").read()
        k = len(rx.findall(txt))
        if k:
            n += k
            if len(ex) < 5:
                ex.append(os.path.relpath(p, ROOT))
    typo_stats[name] = n
    typo_examples[name] = ex
report["typography"] = typo_stats
report["typography_examples"] = typo_examples

# 10) Headings: files without H1
no_h1 = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    if not re.search(r"^# ", txt, re.M):
        no_h1 += 1
report["files_without_h1"] = no_h1

print(json.dumps(report, ensure_ascii=False, indent=1))
