#!/usr/bin/env python3
"""Corrected DOC-ID analysis + CJK leak + DEEPEN markers + duplication of sections."""
import os, re, collections, json

import sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
ROOT = ROOT.rstrip("/")
md_files = []
for dirpath, _, filenames in os.walk(ROOT):
    if ".git" in dirpath:
        continue
    for f in filenames:
        if f.endswith(".md"):
            md_files.append(os.path.join(dirpath, f))

rep = {}

# 1) Correct DOC ID regex: DOC-<WORDS>-<NUM> possibly multiple segments
id_re = re.compile(r"DOC-[A-Z]+(?:-[A-Z]+)*-\d+")
per_file_ids = {}
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    ids = id_re.findall(txt)
    if ids:
        per_file_ids[os.path.relpath(p, ROOT)] = set(ids)

all_ids = collections.Counter()
for s in per_file_ids.values():
    for i in s:
        all_ids[i] += 1
rep["files_with_ids"] = len(per_file_ids)
rep["unique_ids"] = len(all_ids)
rep["id_prefixes"] = dict(collections.Counter(i.split("-")[1] for i in all_ids))

# Conflicts: same ID used in files of DIFFERENT component folders
by_folder = collections.defaultdict(set)  # id -> set of component folders
folder_of = {}
for p, ids in per_file_ids.items():
    parts = p.split("/")
    comp = None
    if len(parts) >= 4 and parts[0] == "tavaan" and parts[1] in ("02-موتورها", "03-سرویس‌ها", "01-اجزای-ششگانه"):
        comp = "/".join(parts[:4])
    for i in ids:
        by_folder[i].add(comp)
cross = {i: fs for i, fs in by_folder.items() if len([x for x in fs if x]) > 1}
rep["ids_used_across_multiple_components"] = len(cross)

# Engines without ANY id
eng_folders = []
for cat in os.listdir(os.path.join(ROOT, "tavaan/02-موتورها")):
    catp = os.path.join(ROOT, "tavaan/02-موتورها", cat)
    if os.path.isdir(catp):
        for eng in os.listdir(catp):
            if os.path.isdir(os.path.join(catp, eng)):
                eng_folders.append(f"tavaan/02-موتورها/{cat}/{eng}")
eng_with_ids = set()
for p in per_file_ids:
    for ef in eng_folders:
        if p.startswith(ef + "/"):
            eng_with_ids.add(ef)
rep["engines_total"] = len(eng_folders)
rep["engines_with_any_docid"] = len(eng_with_ids)

# 2) CJK characters (Chinese leak)
cjk = re.compile(r"[\u4e00-\u9fff\u3040-\u30ff]")
cjk_hits = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    for m in cjk.finditer(txt):
        cjk_hits.append({"file": os.path.relpath(p, ROOT), "frag": txt[max(0,m.start()-30):m.end()+30].replace("\n"," ")})
        break  # one per file is enough
rep["files_with_cjk"] = len(cjk_hits)
rep["cjk_examples"] = cjk_hits[:15]

# 3) DEEPEN markers
markers = collections.Counter()
files_with_markers = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    ms = re.findall(r"<!-- (A\d-DEEPEN[\w-]*) -->", txt)
    if ms:
        files_with_markers += 1
        for m in set(ms):
            markers[m] += 1
rep["files_with_deepen_markers"] = files_with_markers
rep["marker_counts"] = dict(markers)

# 4) Duplicated H2 headings within a file (e.g., STRIDE table twice, checklist twice)
dup_h2_files = 0
dup_h2_examples = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    h2s = re.findall(r"^## (.+)$", txt, re.M)
    c = collections.Counter(h2s)
    dups = {k: v for k, v in c.items() if v > 1}
    if dups:
        dup_h2_files += 1
        if len(dup_h2_examples) < 10:
            dup_h2_examples.append({"file": os.path.relpath(p, ROOT), "dups": dict(list(dups.items())[:4])})
rep["files_with_duplicate_h2"] = dup_h2_files
rep["dup_h2_examples"] = dup_h2_examples

# 5) ZWNJ vs space for می‌شود
zwnj = 0
space = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    zwnj += len(re.findall(r"می\u200c[شدهبرتگ]", txt))
    space += len(re.findall(r"می [شدهبرتگ]", txt))
rep["mi_ba_zwnj"] = zwnj
rep["mi_ba_fasele"] = space

# 6) Real placeholders (excluding DOC-XXX pattern)
ph = re.compile(r"TODO|FIXME|در حال تکمیل|به‌زودی|coming soon", re.I)
ph_hits = []
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    for m in ph.finditer(txt):
        frag = txt[max(0, m.start()-50):m.end()+50].replace("\n", " ")
        ph_hits.append({"file": os.path.relpath(p, ROOT), "frag": frag})
rep["real_placeholder_hits"] = len(ph_hits)
rep["real_placeholder_examples"] = ph_hits[:8]

# 7) Code fences: how many files contain php code, mermaid
php_files = mermaid = 0
for p in md_files:
    txt = open(p, encoding="utf-8").read()
    if re.search(r"```php", txt):
        php_files += 1
    if re.search(r"```mermaid", txt):
        mermaid += 1
rep["files_with_php"] = php_files
rep["files_with_mermaid"] = mermaid

print(json.dumps(rep, ensure_ascii=False, indent=1))
