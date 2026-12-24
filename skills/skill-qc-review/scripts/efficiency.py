#!/usr/bin/env python3
"""Efficiency score (0-100): what a skill costs to load and to run.

Usage:
  python3 efficiency.py <SKILL.md> [--runs runs.json] [--json]

Static checks always run.  If you pass --runs, a JSON list of measured runs
[{"case": "...", "tool_calls": 7, "input_tokens": 12000, "output_tokens": 3000,
"seconds": 40, "passed": true}], the score also uses real cost per run.
The always-loaded budget counts the name and description fields only.
Token counts are estimates (characters / 4, model-neutral and approximate) unless measured runs are given.
"""
import json, re, sys
from pathlib import Path

def tok(s):
    return round(len(s) / 4)

def routing_text(fm):
    """The always-loaded part of the frontmatter: the name and description fields only.  The spec sizes
    this at about 100 tokens; license, compatibility and metadata are not part of that budget."""
    keep, on = [], False
    for l in fm.splitlines():
        m = re.match(r"^([A-Za-z][\w-]*):", l)
        if m: on = m.group(1) in ("name", "description")
        if on: keep.append(l)
    return "\n".join(keep)

def split(text):
    lines = text.splitlines()
    if lines and lines[0].strip() == "---":
        for i, l in enumerate(lines[1:], 1):
            if l.strip() == "---":
                return "\n".join(lines[1:i]), "\n".join(lines[i + 1:])
    return "", text

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--runs" in sys.argv and sys.argv.index("--runs") + 1 < len(sys.argv):
        rv = sys.argv[sys.argv.index("--runs") + 1]
        args = [a for a in args if a != rv]
    if not args:
        sys.exit(__doc__)
    path = Path(args[0])
    text = path.read_text(encoding="utf-8")
    fm, body = split(text)
    findings, s = [], 100
    d_tok, b_tok = tok(routing_text(fm)), tok(body)
    # 1 Always-loaded cost: the description sits in every conversation.
    if not re.search(r"(?m)^description:", fm):
        s -= 20; findings.append("no frontmatter description; the skill cannot be routed to, so every run is wasted")
    elif d_tok > 220:
        s -= 10; findings.append(f"name and description about {d_tok} tokens; they load in every chat, aim for 220 or less (the spec suggests about 100; the 220 cut-off is a local judgement, no host documents it)")
    elif d_tok > 120:
        s -= 3; findings.append(f"name and description about {d_tok} tokens; the spec suggests about 100 for this always-loaded part, so keep only the triggers that earn their place; six quoted phrases earn the full 10 rubric points, so trimming below that trades score for size; hosts budget differently (see Host facts in references/criteria.md), so treat this deduction as a local judgement")
    # 2 Body cost when triggered.
    # No size cut-off: the standard is the same results with fewer tokens.  Deduct only when slim_plan finds text that
    # every run loads and most runs do not need.  Size alone is information (the specification suggests under 5,000).
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import slim_plan
    f = slim_plan.analyze(path)["findings"]
    if f:
        waste = sum(c["saves"] for c in f)
        s -= min(20, round(100 * waste / max(b_tok, 1))); findings.append(f"about {waste} of the body's {b_tok} tokens load on every run and are needed on few (the deduction equals that share, in points); python3 scripts/slim_plan.py lists them")
    elif b_tok > 5000:
        findings.append(f"body about {b_tok} tokens, over the specification's 5,000; no deduction without a candidate, since size alone is not a defect if every token earns its place")
    # 3 Duplicated sentences (paid twice, and a source of drift).
    sents = [x.strip().lower() for x in re.split(r"(?<=[.;:])\s+", re.sub(r"```[\s\S]*?```", "", body)) if len(x.split()) >= 8]
    seen, dups = set(), []
    for x in sents:
        k = " ".join(re.findall(r"[a-z0-9]+", x))
        if k in seen:
            dups.append(x[:80])
        seen.add(k)
    if dups:
        s -= min(15, 5 * len(dups)); findings.append(f"{len(dups)} repeated sentence(s), e.g. \"{dups[0]}\"")
    # 4 Step count and nesting.
    steps = len(re.findall(r"(?m)^\d+\.\s", body))
    subs = len(re.findall(r"(?m)^\s{2,}[-*]\s", body))
    if steps > 12:
        s -= 10; findings.append(f"{steps} top-level steps; over 12 is hard to follow in one pass")
    # 5 Planned tool calls and loops.
    calls = len(re.findall(r"\b(call|run|invoke|search|fetch|query|request|render|generate)\b", body, re.I))
    loops = len(re.findall(r"\b(for each|one by one|repeat|until|loop)\b", body, re.I))
    if loops > 8:
        s -= 10; findings.append(f"{loops} loop or retry phrases; cap retries and batch calls (one script, not one call per item)")
    retries = re.findall(r"retry[^.]{0,60}", body, re.I)
    if retries and not re.search(r"retry (once|one time|at most|up to \d|\d+ times)|once with", body, re.I):
        s -= 5; findings.append("retries have no stated limit")
    # 6 Output burden: size of the reply a normal run produces.
    fmt = None
    lines, sec, fence = body.splitlines(), None, None
    for ln in lines:
        m = re.match(r"^\s*(`{3,}|~{3,})", ln)
        if m:
            fence = None if fence and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) else (fence or m.group(1))
        if fence is None and re.match(r"^#{1,6}\s", ln) and not m:
            if sec is not None:
                break
            if re.match(r"(?i)^#+\s*Output format\s*$", ln):
                sec = []
                continue
        if sec is not None:
            sec.append(ln)
    if sec is not None:
        class _F:  # minimal match-like holder
            def __init__(self, s): self.s = s
            def group(self, i): return self.s
        fmt = _F("\n".join(sec))
    mult = 1
    m = re.search(r"\b(six|6|five|5|ten|10|eight|8|four|4|three|3)\b[^.\n]{0,40}\b(options|items|variants|cards|rows|results)\b", body, re.I)
    if m:
        mult = {"six": 6, "five": 5, "ten": 10, "eight": 8, "four": 4, "three": 3}.get(m.group(1).lower(), int(m.group(1)) if m.group(1).isdigit() else 1)
    tmpl = tok(fmt.group(1)) if fmt else 300
    # Placeholder lines (<...>) in a report template repeat per finding or row: assume 4 of about 40 tokens each.
    placeholders = len(re.findall(r"(?m)^.*<[^>\n]{2,}>.*$", fmt.group(1))) if fmt else 0
    out_est = max(tmpl * (mult if fmt and mult > 1 else 1), tmpl + placeholders * 4 * 40)
    if out_est > 3000:
        s -= 15; findings.append(f"a normal reply is about {out_est} tokens; long replies get cut short or skimmed")
    elif out_est > 1500:
        s -= 7; findings.append(f"a normal reply is about {out_est} tokens; consider a shorter default view")
    # 7 Bundled files that would be read every run.
    root = path.resolve().parent
    refs = [f for f in root.rglob("*.md") if f.name != "SKILL.md"] if path.name == "SKILL.md" else []
    always = [f.name for f in refs if re.search(r"(always|first) (read|load)[^.\n]{0,40}" + re.escape(f.name), body, re.I)]
    if always:
        ref_tok = sum(tok(f.read_text(encoding="utf-8", errors="replace")) for f in refs if f.name in always)
        if ref_tok > 3000:
            s -= 10; findings.append(f"references always loaded add about {ref_tok} tokens: {', '.join(always)}")
    # A skill that fails the structural pass cannot load or be routed to: cap the score.
    struct_fail = False
    try:
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import skill_check as sc
        raw, _ = sc.split_fm(text)
        parsed, _ = sc.parse_fm(raw) if raw is not None else (None, "none")
        struct_fail = any(c["status"] == "FAIL" for c in sc.structural(str(path), text, parsed, raw))
    except Exception:
        struct_fail = not re.search(r"(?m)^description:", fm)
    measured = None
    if "--runs" in sys.argv:
        rp = Path(sys.argv[sys.argv.index("--runs") + 1]) if sys.argv.index("--runs") + 1 < len(sys.argv) else None
        if not rp or not rp.is_file():
            sys.exit(f"--runs file not found: {rp}.  Pass a JSON list of runs; see usage.")
        try:
            runs = json.loads(rp.read_text(encoding="utf-8"))
        except ValueError as e:
            sys.exit(f"--runs file is not valid JSON: {e}")
        n = max(1, len(runs))
        avg = lambda k: round(sum(r.get(k, 0) or 0 for r in runs) / n, 1)
        measured = {"runs": len(runs), "avg_tool_calls": avg("tool_calls"), "avg_input_tokens": avg("input_tokens"),
                    "avg_output_tokens": avg("output_tokens"), "avg_seconds": avg("seconds"),
                    "pass_rate": round(sum(1 for r in runs if r.get("passed")) / n, 2)}
        if measured["avg_tool_calls"] > 15:
            s -= 10; findings.append(f"measured {measured['avg_tool_calls']} tool calls per run; batch or script repeated calls")
        if measured["avg_input_tokens"] + measured["avg_output_tokens"] > 60000:
            s -= 10; findings.append("measured over 60k tokens per run")
        if measured["pass_rate"] < 1:
            findings.append(f"pass rate {measured['pass_rate']}: cost per PASSED run is higher than the average shows")
    s = max(0, s)
    if struct_fail and s > 50:
        s = 50; findings.append("capped at 50: the structural pass FAILs, so the skill cannot load or be routed to")
    res = {"skill": path.parent.name if path.name == "SKILL.md" else path.stem, "efficiency_score": s,
           "band": "Lean" if s >= 85 else "Acceptable" if s >= 70 else "Heavy" if s >= 50 else "Bloated",
           "estimates": {"description_tokens": d_tok, "body_tokens": b_tok, "top_level_steps": steps, "sub_bullets": subs,
                         "tool_call_verbs": calls, "loop_phrases": loops, "reply_tokens_estimate": out_est},
           "measured": measured, "findings": findings}
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2)); return
    print(f"{res['skill']}: efficiency {s}/100 ({res['band']})  " + ", ".join(f"{k}={v}" for k, v in res["estimates"].items()))
    if measured:
        print("  measured: " + ", ".join(f"{k}={v}" for k, v in measured.items()))
    for f in findings:
        print("  - " + f)

if __name__ == "__main__":
    main()
