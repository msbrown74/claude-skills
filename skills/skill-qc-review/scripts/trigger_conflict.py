#!/usr/bin/env python3
"""Trigger-conflict scan: does the target skill compete with other skills for the same requests?

Usage:
  python3 trigger_conflict.py <target SKILL.md> <other> [<other> ...] [--json]

Each <other> is a SKILL.md, a folder of skills (searched for */SKILL.md), or a
text/JSON catalog.  Catalog formats: JSON list of {"name","description"}, or a
text file with one skill per paragraph written "name: description".
"""
import json, re, sys
from pathlib import Path

STOP = set("""a an and are as at be by can do does for from has have how i if in into is it its me my of on
or our so that the their them then there these this to use used user users when where which while who will
with without you your asks ask wants want not do don t file files also any all one each""".split())

def fm_desc(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return "", ""
    for i, l in enumerate(lines[1:], 1):
        if l.strip() == "---":
            raw = "\n".join(lines[1:i])
            try:
                import yaml
                d = yaml.safe_load(raw) or {}
                return str(d.get("name", "")), str(d.get("description", "") or "")
            except Exception:
                name = re.search(r"(?m)^name:[ \t]*(.+)$", raw)
                m = re.search(r"(?ms)^description:\s*[>|]?-?\s*(.*?)(?=^\S|\Z)", raw)
                return (name.group(1).strip() if name else ""), (" ".join(m.group(1).split()) if m else "")
    return "", ""

def load(arg):
    p = Path(arg)
    out = []
    if p.is_dir():
        for f in sorted(p.rglob("SKILL.md")):
            n, d = fm_desc(f.read_text(encoding="utf-8", errors="replace"))
            out.append({"name": n or f.parent.name, "description": d, "source": str(f)})
    elif p.suffix == ".json":
        for s in json.loads(p.read_text(encoding="utf-8")):
            out.append({"name": s.get("name", ""), "description": s.get("description", ""), "source": str(p)})
    else:
        t = p.read_text(encoding="utf-8", errors="replace")
        if t.lstrip().startswith("---"):
            n, d = fm_desc(t)
            out.append({"name": n or p.parent.name, "description": d, "source": str(p)})
        else:
            for para in re.split(r"\n\s*\n", t):
                m = re.match(r"\s*[-*]?\s*`?([\w.-]+)`?\s*[:\u2013-]\s*(.+)", para, re.S)
                if m:
                    out.append({"name": m.group(1), "description": " ".join(m.group(2).split()), "source": str(p)})
    return out

def words(s):
    return [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2]

def grams(s):
    w = words(s)
    return set(w) | {a + " " + b for a, b in zip(w, w[1:])}

def triggers(desc):
    return re.findall(r'"([^"\n]{2,})"', desc) + re.findall("\u201c([^\u201d\n]{2,})\u201d", desc)

def positive(desc):
    """The description minus its exclusion clause, so named hand-offs do not count as overlap."""
    return re.split(r"(?i)\b(?:do not|don'?t)\b", desc)[0]

def exclusion_text(desc):
    m = re.search(r"(?is)\b(do not|don'?t)\b(.*)", desc)
    return m.group(2).lower() if m else ""

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) < 2:
        sys.exit(__doc__)
    found = load(args[0])
    if found and found[0]["description"]:
        tgt = found[0]
    else:
        body = Path(args[0]).read_text(encoding="utf-8", errors="replace")
        paras = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not p.lstrip().startswith(("#", "---"))]
        tgt = {"name": Path(args[0]).parent.name if Path(args[0]).name == "SKILL.md" else Path(args[0]).stem,
               "description": " ".join(paras[0].split()) if paras else ""}
        print("  WARNING: target has no frontmatter description; using its first paragraph. It cannot trigger until a description is added.")
    seen, others = {tgt["name"]}, []
    for a in args[1:]:
        for o in load(a):
            if o["name"] not in seen:
                seen.add(o["name"]); others.append(o)
    tg, excl = grams(positive(tgt["description"])), exclusion_text(tgt["description"])
    rows = []
    for o in others:
        og = grams(positive(o["description"]))
        if not og:
            continue
        jac = len(tg & og) / max(1, len(tg | og))
        hits = [t for t in triggers(tgt["description"]) if len(set(words(t))) >= 2 and set(words(t)) <= set(words(positive(o["description"])))]
        back = [t for t in triggers(o["description"]) if len(set(words(t))) >= 2 and set(words(t)) <= set(words(positive(tgt["description"])))]
        routed_away = o["name"].lower() in excl
        routed_back = tgt["name"].lower() in exclusion_text(o["description"])
        score = round(100 * min(1.0, jac * 3 + 0.15 * len(hits) + 0.15 * len(back)))
        sev = "HIGH" if score >= 50 else "MEDIUM" if score >= 25 else "LOW"
        if sev != "LOW" and (routed_away or routed_back):
            sev += " (mitigated: exclusion names the other skill)"
        rows.append({"other": o["name"], "overlap_score": score, "severity": sev,
                     "shared_terms": sorted(t for t in tg & og if " " in t)[:8] or sorted(tg & og)[:8],
                     "target_triggers_covered_by_other": hits, "other_triggers_covered_by_target": back,
                     "target_excludes_other": routed_away, "other_excludes_target": routed_back})
    rows.sort(key=lambda r: -r["overlap_score"])
    res = {"target": tgt["name"], "compared": len(rows), "conflicts": [r for r in rows if not r["severity"].startswith("LOW")], "all": rows}
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2)); return
    print(f"{tgt['name']}: compared with {len(rows)} skill(s); {len(res['conflicts'])} possible conflict(s)")
    print("  word-overlap screen only: also judge the top 5 and any same-domain skill by meaning (see SKILL.md)")
    for r in rows[:15]:
        print(f"  {r['overlap_score']:>3}  {r['severity']:<10} {r['other']}  shared: {', '.join(r['shared_terms'][:5])}")
        for h in r["target_triggers_covered_by_other"]:
            print(f"         target trigger also fits {r['other']}: \"{h}\"")
        for h in r["other_triggers_covered_by_target"]:
            print(f"         {r['other']} trigger also fits target: \"{h}\"")

if __name__ == "__main__":
    main()
