#!/usr/bin/env python3
"""Shortening candidates for a skill: text that every run loads but most runs do not need.

Usage:
  python3 slim_plan.py <SKILL.md or skill folder> [--json]
  python3 slim_plan.py <SKILL.md or skill folder> --check <slimmed SKILL.md or folder>

Report only; it never edits anything.  Three kinds of candidate:
  compact   repeated sentences, a preamble with no instruction in it
  relocate  an optional or advanced section, or changelog/credits text, moved to a reference file
            (assumes bundled files can be read where the skill runs)
  script    a run of deterministic steps (count, sort, compare, validate ...) moved into a script
Tokens are characters / 4.  A relocated block saves its tokens, less the pointer line that replaces it, on
every run that does not need it.  There is no size cut-off: the standard is the same results with fewer tokens.
The script finds text likely to be results-neutral; it cannot prove it.  Confirm with --check and, where behavior
could change, a paired run before accepting any candidate.  --check lists each hard-rule sentence (never, must, do not, only if, always ...) of the
original as kept, reworded, moved to a file, or lost in a slimmed copy.
"""
import json, re, sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from efficiency import tok  # one token estimator for the whole package


HARD = re.compile(r"\b(never|must(?: not)?|do not|don't|only if|always|stop|refuse|forbidden|required)\b", re.I)
PIN = re.compile(r"(?i)when (not )?to use|hard rules?|guardrails?|rules|output format|steps|failure|safety|do not use|"
                 r"boundaries|quick ?start|constraints|package|instructions|workflow|process|"
                 r"\bstep \d|^\d+\.|cannot|can't|unavailable|unreachable|not reachable|fails?\b|errors?\b|fallback|if .* (missing|not available)")
GATE = re.compile(r"(?i)\b(optional|advanced|appendix|examples?|templates?|only (if|when|for)|if available|extended)\b")
HIST = re.compile(r"(?i)changelog|version history|release notes|credits|acknowledg")
PROC = re.compile(r"\b(count|compare|sort|convert|validate|parse|calculate|compute|tally|deduplicate|diff|extract all|for each)\b", re.I)
IMPER = re.compile(r"\b(use|run|read|ask|never|must|do not|always|call|write|return|check|report|apply)\b", re.I)


def resolve(p):
    p = Path(p)
    f = p / "SKILL.md" if p.is_dir() else p
    if not f.is_file():
        sys.exit(f"not found: {f}.  Pass a SKILL.md or a skill folder.")
    return f


def body_start(lines):
    if lines and lines[0].strip() == "---":
        for i, l in enumerate(lines[1:], 1):
            if l.strip() == "---":
                return i + 1
    return 0


def sections(lines, a):
    """## and ### sections as line ranges, ignoring headings inside code fences; plus where the preamble ends."""
    secs, fence, cur, pre = [], None, None, None
    for i in range(a, len(lines)):
        m = re.match(r"^\s*(`{3,}|~{3,})", lines[i])
        if m:
            fence = m.group(1) if fence is None else (None if m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) else fence)
            continue
        h = re.match(r"^#{2,3}\s+(.*)", lines[i]) if fence is None else None
        if h:
            pre = i if pre is None else pre
            if cur: cur["b"] = i; secs.append(cur)
            cur = {"a": i, "b": len(lines), "h": h.group(1).strip()}
    if cur: secs.append(cur)
    return secs, (a, pre if pre is not None else len(lines))


def sentences(text):
    t = re.sub(r"(?ms)^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", "", text)
    return [s.strip() for s in re.split(r"(?<=[.;:!?])\s+|\n", t) if len(s.split()) >= 8]


def norm(s):
    return " ".join(re.findall(r"[a-z0-9]+", s.lower()))


def slug(h):
    out = ""
    for x in re.sub(r"[^a-z0-9]+", "-", re.sub(r"\s*\(.*?\)", "", h).lower()).strip("-").split("-"):
        if len(out) + len(x) + 1 > 30: break
        out = f"{out}-{x}" if out else x
    return out or "extra"


def analyze(path):
    path = resolve(path)
    lines = path.read_text(encoding="utf-8").splitlines()
    a = body_start(lines)
    btok, blines = tok("\n".join(lines[a:])), len(lines) - a
    secs, pre = sections(lines, a)
    refs = sorted(f for f in path.parent.rglob("*.md") if f != path and "__pycache__" not in f.parts) if path.name == "SKILL.md" else []
    cands, judg = [], []

    for s in secs:
        txt = "\n".join(lines[s["a"]:s["b"]])
        t = tok(txt)
        gated = bool(GATE.search(s["h"]) or HIST.search(s["h"]))
        sents = sentences(txt)
        hard = sum(1 for x in sents if HARD.search(x))
        pinned = bool(PIN.search(s["h"])) or (hard >= 2 and sents and hard / len(sents) >= 0.3)
        if pinned and not HIST.search(s["h"]):
            if gated and hard >= 2 and not PIN.search(s["h"]): judg.append(f"section '{s['h']}' looks optional but holds {hard} hard-rule sentences; not offered")
            continue
        if not gated:
            continue
        n, sg = s["a"] + 1, slug(s["h"])
        ptr = f"Read references/{sg}.md only if the task needs {re.sub(chr(32)+'*[(].*?[)]', '', s['h']).strip().lower()}; otherwise skip."
        cands.append(dict(tech="relocate", lines=(n, s["b"]), tokens=t, saves=t - tok(ptr), what=f"section '{s['h']}'",
                          fix=f"Move lines {n}-{s['b']} to references/{sg}.md and leave: \"{ptr}\""))

    taken = {i for c in cands for i in range(c["lines"][0] - 1, c["lines"][1])}
    run, runs = [], []
    for i in range(a, len(lines)):
        if i not in taken and re.match(r"^\s*(\d+\.|[-*])\s", lines[i]) and PROC.search(lines[i]): run.append(i)
        elif run: runs.append(run); run = []
    if run: runs.append(run)
    for r in runs:
        t = tok("\n".join(lines[r[0]:r[-1] + 1]))
        call = "Run scripts/<name>.py <args>; do not read it."
        if len(r) >= 3:
            cands.append(dict(tech="script", lines=(r[0] + 1, r[-1] + 1), tokens=t, saves=t - tok(call), what="deterministic steps (count, compare, sort, validate ...)",
                              fix=f"Replace lines {r[0]+1}-{r[-1]+1} with a script and leave: \"{call}\" (needs a shell)"))

    other = norm("\n".join(f.read_text(encoding="utf-8", errors="replace") for f in refs))
    seen, dups, fence = {}, [], False
    for i in range(a, len(lines)):
        if re.match(r"^\s*(`{3,}|~{3,})", lines[i]): fence = not fence; continue
        if fence: continue
        for x in sentences(lines[i]):
            k = norm(x)
            if k in seen or (len(x.split()) >= 15 and not HARD.search(x) and k in other): dups.append((i + 1, x))
            seen.setdefault(k, i + 1)
    dt = sum(tok(x) for _, x in dups)
    if dups:
        cands.append(dict(tech="compact", lines=(dups[0][0], dups[-1][0]), tokens=dt, saves=dt, what=f"{len(dups)} repeated sentence(s), e.g. \"{dups[0][1][:60]}\"",
                          fix="Delete each repeat and keep the first copy (or the one in the reference file): lines " + ", ".join(str(x) for x in sorted({d[0] for d in dups})[:8]) + "."))
    ptxt = "\n".join(l for l in lines[pre[0]:pre[1]] if not l.startswith("#")).strip()
    first = (sentences(ptxt) or [ptxt])[0] if ptxt else ""
    if ptxt and not IMPER.search(ptxt):
        cands.append(dict(tech="compact", lines=(pre[0] + 1, pre[1]), tokens=tok(ptxt), saves=tok(ptxt) - tok(first), what="preamble with no instruction in it",
                          fix=f"Cut lines {pre[0]+1}-{pre[1]} to one sentence that says what the skill is for."))

    over = btok > 5000 or blines > 500
    cands = [c for c in cands if c["saves"] > 0]
    cands.sort(key=lambda c: -c["saves"])
    if cands: verdict = f"{len(cands)} candidate(s); about {sum(c['saves'] for c in cands)} tokens not loaded on runs that skip them (estimates)."
    elif over:
        verdict = "Over the specification's 5,000-token or 500-line guidance, but no mechanical candidate was found."
        judg.append("size alone is not a defect if every token earns its place; check whether any mode or task section is needed on few runs")
    else: verdict = "No slimming needed."
    return dict(skill=path.resolve().parent.name, body_tokens=btok, body_lines=blines, reference_files=len(refs),
                verdict=verdict, findings=cands, judgment=judg)


def check(orig, new):
    o, n = resolve(orig), resolve(new)
    ol = o.read_text(encoding="utf-8").splitlines()
    nl = n.read_text(encoding="utf-8").splitlines()
    ob, nb = "\n".join(ol[body_start(ol):]), "\n".join(nl[body_start(nl):])
    refs = {f.name: norm(f.read_text(encoding="utf-8", errors="replace")) for f in n.parent.rglob("*.md") if f != n}
    split = lambda t: [x for x in re.split(r"(?<=[.;:!?])\s+|\n", t) if x.strip()]
    nsent = [norm(x) for x in split(nb)]
    nset = [set(x.split()) for x in nsent]
    res = {"kept": 0, "reworded": [], "moved": [], "lost": []}
    for x in split(re.sub(r"(?ms)^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", "", ob)):
        if len(x.split()) < 4 or not HARD.search(x): continue
        k = norm(x)
        if k in nsent or k in norm(nb): res["kept"] += 1; continue
        ks = set(k.split())
        j = max(range(len(nset)), key=lambda j: len(ks & nset[j]) / max(1, len(ks | nset[j])), default=None)
        if j is not None and len(ks & nset[j]) / max(1, len(ks | nset[j])) >= 0.7:
            hw = lambda t: sorted({m.group(0).lower() for m in HARD.finditer(t)})
            res["reworded"].append(x.strip()[:100] + ("  [HARD WORD CHANGED]" if hw(x) != hw(nsent[j]) else "")); continue
        hit = next((nm for nm, t in refs.items() if k in t), None)
        (res["moved"].append((x.strip()[:100], hit)) if hit else res["lost"].append(x.strip()[:100]))
    return res


def main():
    argv = sys.argv[1:]
    if "--check" in argv:
        i = argv.index("--check")
        if i == 0 or i + 1 >= len(argv): sys.exit(__doc__)
        r = check(argv[0], argv[i + 1])
        if "--json" in argv: print(json.dumps(r, indent=2))
        else:
            print(f"hard-rule sentences: kept {r['kept']}, reworded {len(r['reworded'])}, moved to a file {len(r['moved'])}, lost {len(r['lost'])}")
            for x in r["lost"]: print("  LOST: " + x)
            for x, f in r["moved"]: print(f"  moved to {f} (needs a pointer): {x}")
            for x in r["reworded"]: print("  reworded (read both): " + x)
        sys.exit(1 if r["lost"] else 0)
    args = [x for x in argv if not x.startswith("--")]
    if not args: sys.exit(__doc__)
    r = analyze(args[0])
    if "--json" in argv: print(json.dumps(r, indent=2)); return
    print(f"{r['skill']}: body about {r['body_tokens']} tokens, {r['body_lines']} lines, {r['reference_files']} reference file(s)  (characters/4 estimates)")
    print(f"verdict: {r['verdict']}")
    if r["findings"]:
        print("| Technique | Lines | Tokens | Saves | What and fix |\n|---|---|---|---|---|")
        for c in r["findings"]: print(f"| {c['tech']} | {c['lines'][0]}-{c['lines'][1]} | {c['tokens']} | {c['saves']} | {c['what']}. {c['fix']} |")
    for j in r["judgment"]: print("judgment: " + j + "  (read references/slimming.md)")


if __name__ == "__main__":
    main()
