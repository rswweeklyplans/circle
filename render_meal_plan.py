#!/usr/bin/env python3
"""Render a weekly meal plan JSON file to YYYY-MM-DD.html with checks.

Usage: python3 render_meal_plan.py plan.json
Writes <week_start_iso>.html in the repo root. Needs no API keys or packages:
it reuses render_html from generate_meal_plan.py with its imports stubbed.
"""
import glob, json, os, re, sys, types

for m in ("requests", "anthropic", "dotenv"):
    sys.modules.setdefault(m, types.ModuleType(m))
sys.modules["dotenv"].load_dotenv = lambda *a, **k: None
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
from generate_meal_plan import render_html  # noqa: E402

SECTIONS = ("breakfasts", "lunches", "dinners", "snacks")


def main(path):
    data = json.load(open(path))
    errors = []
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", data.get("week_start_iso", "")):
        errors.append("week_start_iso must be YYYY-MM-DD")
    names = []
    for k in SECTIONS:
        items = data.get(k, [])
        if len(items) != 7:
            errors.append(f"{k}: expected 7 items, got {len(items)}")
        for it in items:
            names.append(it["name"])
            if not 3 <= len(it.get("steps", [])) <= 6:
                errors.append(f"{it['name']}: needs 3-6 steps")
            if not it.get("ingredients"):
                errors.append(f"{it['name']}: no ingredients")
    if len(set(names)) != len(names):
        errors.append("duplicate recipe names inside this week")
    blob = json.dumps(data, ensure_ascii=False)
    if "—" in blob or "–" in blob:
        errors.append("em or en dash found; use commas, periods, or colons")

    # No repeats from the last 4 published plans
    out_name = data["week_start_iso"] + ".html"
    prior = sorted(f for f in glob.glob(os.path.join(ROOT, "20??-??-??.html"))
                   if os.path.basename(f) < out_name)[-4:]
    used = set()
    for f in prior:
        used |= set(re.findall(r'data-name="([^"]*)"', open(f).read()))
    repeats = [n for n in names if n.replace("&", "&amp;") in used or n in used]
    if repeats:
        errors.append("repeats from last 4 weeks: " + "; ".join(repeats))

    if errors:
        print("FAILED:\n  " + "\n  ".join(errors))
        sys.exit(1)
    html = render_html(data)
    open(os.path.join(ROOT, out_name), "w", encoding="utf-8").write(html)
    print(f"OK wrote {out_name} ({len(html):,} bytes); checked against {[os.path.basename(p) for p in prior]}")


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    main(sys.argv[1])
