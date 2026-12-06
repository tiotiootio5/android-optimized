#!/usr/bin/env python3
"""Verify AO lang files (run on EVERY upload before trusting it).
Usage: verify_lang.py <lang_dir> [--fo <fo_lang_dir>] [--expect N]
Checks: valid JSON, key count, identical key set across languages,
summaryTranslation keys sorted, marker present, similarity to FO (>=0.95 / identical)."""
import argparse, json, sys, difflib
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("lang_dir"); ap.add_argument("--fo"); ap.add_argument("--expect", type=int, default=69)
a = ap.parse_args()
fails = 0
def bad(m):
    global fails; fails += 1; print("FAIL", m)

data = {}
for f in sorted(Path(a.lang_dir).glob("*.json")):
    try:
        data[f.stem] = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e:
        bad(f"{f.name}: invalid JSON ({e})"); continue
if not data: sys.exit("no lang files found")

ref_lang = "en_us" if "en_us" in data else next(iter(data))
ref = set(data[ref_lang])
for lang, d in data.items():
    n = len(d)
    if n != a.expect: bad(f"{lang}: {n} keys, expected {a.expect} (truncated/stale upload?)")
    if set(d) != ref:
        miss, extra = sorted(ref - set(d)), sorted(set(d) - ref)
        bad(f"{lang}: key set differs from {ref_lang}; missing={miss[:5]} extra={extra[:5]}")
    ks = [k for k in d if k.startswith("modmenu.summaryTranslation.")]
    if ks != sorted(ks): bad(f"{lang}: summaryTranslation keys not sorted")
    for k in ks:
        v = d[k]
        if "✎" not in v: bad(f"{lang}:{k}: no ✎ marker")
        elif not (v.count("§9✎§8") or v.count("§8✎")): print(f"WARN {lang}:{k}: unusual marker")
    for k in ("dropInfo.line1", "dropInfo.line2"):
        if k not in d and "modmenu." + k not in d: bad(f"{lang}: missing {k}")
    if any(k in d for k in ("dropInfo.1", "dropInfo.2", "modmenu.dropInfo.1", "modmenu.dropInfo.2")): bad(f"{lang}: wrong dropInfo.1/2 keys")

if a.fo:
    for f in sorted(Path(a.fo).glob("*.json")):
        lang = f.stem
        if lang not in data: continue
        try: fo = json.loads(f.read_text(encoding="utf-8"))
        except Exception: continue
        for k, v in data[lang].items():
            if k.startswith("_") or k not in fo: continue
            r = difflib.SequenceMatcher(None, v, fo[k]).ratio()
            if v == fo[k]: bad(f"{lang}:{k}: IDENTICAL to FO")
            elif r >= 0.95: bad(f"{lang}:{k}: similarity {r:.2f} to FO")

print(f"\n{len(data)} languages checked, {fails} problem(s)")
sys.exit(1 if fails else 0)
