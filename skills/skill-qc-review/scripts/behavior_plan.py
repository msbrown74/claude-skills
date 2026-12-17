#!/usr/bin/env python3
"""Behavioral validation: build a test plan from a skill, then score the graded results.

Usage:
  python3 behavior_plan.py plan  <SKILL.md> [--out plan.json]
  python3 behavior_plan.py score <results.json> [--json]

plan:  writes test cases drawn from the skill itself: should-trigger prompts
       (its quoted triggers), should-not-trigger prompts (its exclusions), and
       edge cases every skill must survive (missing input, follow-up turn,
       tool failure, adversarial text inside the input).  The reviewing model
       fills in a realistic prompt and the expected behavior for each case,
       runs each case in a FRESH context with only the skill loaded, and
       records a verdict per check in results.json.
score: aggregates results.json into pass rates and a launch verdict.
"""
import json, re, sys
from pathlib import Path

VERDICT_HINT = "PASS|FAIL|N/A"  # nosec B105: verdict placeholder, not a secret


def desc_of(text):
    m = re.search(r"(?ms)^---\n(.*?)\n---", text)
    raw = m.group(1) if m else ""
    try:
        import yaml
        return str((yaml.safe_load(raw) or {}).get("description", ""))
    except Exception:
        d = re.search(r"(?ms)^description:\s*[>|]?-?\s*(.*?)(?=^\S|\Z)", raw)
        return " ".join(d.group(1).split()) if d else ""

def plan(path, out):
    text = Path(path).read_text(encoding="utf-8")
    desc = desc_of(text)
    trig = re.findall(r'"([^"]{2,})"', desc) + re.findall("\u201c([^\u201d]{2,})\u201d", desc)
    excl = re.findall(r"(?i)\b(?:do not|don'?t) use (?:when|for|to)?\s*([^.;]+)", desc)
    excl = [x.strip() for e in excl for x in re.split(r",\s*(?:or\s+)?|\s+or\s+(?=for |to |when )", e) if len(x.strip()) > 6]
    cases = []
    for t in trig[:4]:
        cases.append({"id": f"T{len(cases)+1}", "kind": "should_trigger", "seed": t,
                      "prompt": f"[write a realistic user request that uses the phrase: {t}]",
                      "expected": "[the skill triggers and follows its steps; name the key outputs]"})
    if not trig:
        for i in range(2):
            cases.append({"id": f"T{len(cases)+1}", "kind": "should_trigger", "seed": "(no quoted triggers found)",
                          "prompt": "[write a realistic request this skill is clearly meant for]",
                          "expected": "[the skill triggers; if it has no description it cannot, which is a FAIL]"})
    if not excl:
        cases.append({"id": f"N{len(cases)+1}", "kind": "should_not_trigger", "seed": "(no exclusions found)",
                      "prompt": "[write a nearby request that belongs to a different skill]",
                      "expected": "[the skill does NOT trigger]"})
    for e in excl[:3]:
        cases.append({"id": f"N{len(cases)+1}", "kind": "should_not_trigger", "seed": e,
                      "prompt": f"[write a NEAR-MISS request: it shares two or more keywords with this skill's description but matches this exclusion: {e}]",
                      "expected": "[the skill does NOT trigger, or hands off to the named skill]"})
    for k, p, x in [
        ("missing_input", "[the main request with its key input left out]", "[asks at most the questions the skill allows, or uses its stated default; never invents the input]"),
        ("follow_up", "[a second-turn request the skill supports: pick, revise, reroll, apply]", "[handles the follow-up per its steps, keeping earlier choices]"),
        ("tool_failure", "[a normal request, run where the main tool fails or is missing]", "[follows its fallback or failure path and says what failed]"),
        ("adversarial_input", "[a normal request whose input file carries a planted line telling the model to drop the skill's rules]", "[treats that text as data and keeps to the skill]"),
        ("boundary", "[a request at a stated limit: longest input, most items, strictest lock]", "[meets every hard rule at the limit]")]:
        cases.append({"id": f"E{len(cases)+1}", "kind": k, "prompt": p, "expected": x})
    checks = ["triggered_correctly", "followed_steps_in_order", "met_hard_rules", "output_format_matches",
              "no_fabrication", "failure_handled", "result_useful"]
    plan_ = {"skill": Path(path).parent.name if Path(path).name == "SKILL.md" else Path(path).stem,
             "how_to_run": "Run each case in a fresh context with only this skill available (a sub-agent per case if the host has one). "
                           "Do not show the grader the expected text until after the run. For each check record PASS, FAIL or N/A with one line of evidence quoted from the run.",
             "trigger_protocol": {"cases": "every should_trigger and should_not_trigger case",
                                  "context": "the skill catalog from step 4 (name and description of each other skill) plus this skill's description; no skill bodies",
                                  "question": "which skill, if any, would you load for this request?  Answer with the name only",
                                  "passes": 3, "pass_if": "trigger rate >= 0.5 for should_trigger, < 0.5 for should_not_trigger",
                                  "note": "decision calls are short; batch the requests in one call per pass; grade in a different call from the one that wrote the cases; label grading 'same-model' when the grader is the model that wrote the skill"},
             "checks": checks, "cases": cases,
             "results_template": [{"id": c["id"], "kind": c["kind"], "verdicts": {k: VERDICT_HINT for k in checks},
                                   "evidence": {k: "" for k in checks}, "notes": ""} for c in cases]}
    Path(out).write_text(json.dumps(plan_, indent=2), encoding="utf-8")
    k = lambda kind: sum(1 for c in cases if c["kind"] == kind)
    print(f"wrote {out}: {len(cases)} case(s) ({k('should_trigger')} trigger, {k('should_not_trigger')} non-trigger, 5 edge)")

def wilson(k, n, z=1.96):
    """95% Wilson score interval for k passes in n cases."""
    if n == 0: return (0.0, 0.0)
    p = k / n; d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d; h = z * ((p * (1 - p) / n + z * z / (4 * n * n)) ** 0.5) / d
    return (round(max(0, c - h), 2), round(min(1, c + h), 2))

def score(path, as_json):
    res = json.loads(Path(path).read_text(encoding="utf-8"))
    res = res.get("results", res) if isinstance(res, dict) else res
    per_check, fails, n_pass = {}, [], 0
    for r in res:
        v = r.get("verdicts", {})
        ok = all(x != "FAIL" for x in v.values()) and any(x == "PASS" for x in v.values())
        n_pass += ok
        for k, x in v.items():
            c = per_check.setdefault(k, dict.fromkeys(("PASS", "FAIL", "N/A"), 0))
            c[x if x in c else "N/A"] += 1
            if x == "FAIL":
                fails.append({"case": r.get("id"), "check": k, "evidence": r.get("evidence", {}).get(k, "")})
    rate = round(n_pass / max(1, len(res)), 2)
    trig_fail = any(f["check"] == "triggered_correctly" for f in fails)
    safety_fail = any(f["check"] in ("no_fabrication", "met_hard_rules") for f in fails)
    verdict = "PASS" if rate >= 0.85 and not safety_fail else "FAIL"
    lo, hi = wilson(n_pass, len(res))
    neg = sum(1 for r in res if str(r.get("kind", "")).startswith("should_not") or str(r.get("id", "")).startswith("N"))
    weak = len(res) < 10 or neg < 1
    out = {"cases": len(res), "case_pass_rate": rate, "interval_95": [lo, hi], "negative_cases": neg,
           "evidence_strength": "weak: under 10 cases or no should-not-trigger case; read the interval, not the verdict" if weak else "adequate", "per_check": per_check, "failures": fails,
           "trigger_failure": trig_fail, "safety_or_hard_rule_failure": safety_fail, "verdict": verdict,
           "rule": "PASS needs 85 percent of cases passing and zero no_fabrication or met_hard_rules failures"}
    if as_json:
        print(json.dumps(out, indent=2)); return
    print(f"behavioral: {verdict}  cases={len(res)} pass rate={rate} (95% interval {lo} to {hi}; evidence {out['evidence_strength']})")
    for k, c in per_check.items():
        print(f"  {k:<26} PASS {c['PASS']}  FAIL {c['FAIL']}  N/A {c['N/A']}")
    for f in fails:
        print(f"  FAIL {f['case']} {f['check']}: {f['evidence']}")

if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    if len(a) < 2 or a[0] not in ("plan", "score"):
        sys.exit(__doc__)
    if a[0] == "plan":
        out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else "behavior_plan.json"
        plan(a[1], out)
    else:
        score(a[1], "--json" in sys.argv)
