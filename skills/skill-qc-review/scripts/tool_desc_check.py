#!/usr/bin/env python3
"""Tool-description validation: do tool descriptions match their schemas and routing intent?

Usage:
  python3 tool_desc_check.py <tools.json> [--skill SKILL.md] [--json]

tools.json: a JSON list (or {"tools": [...]}) of tool definitions.  Accepted shapes:
  MCP:        {"name", "description", "inputSchema": {"type": "object", "properties": {...}, "required": [...]}}
  Anthropic:  {"name", "description", "input_schema": {...}}
  OpenAI:     {"type": "function", "function": {"name", "description", "parameters": {...}}}
              or the flat form {"type": "function", "name", "description", "parameters": {...}}
  Gemini:     {"functionDeclarations": [{"name", "description", "parameters": {...}}]}
              (also function_declarations); schema types may be upper case
  Bedrock:    {"toolSpec": {"name", "description", "inputSchema": {"json": {...}}}}
Nested wrappers are flattened first, so tool counts and names are provider-neutral.
With --skill, tool names the skill mentions are checked against the list.
Never calls any tool: this reads descriptions only.
"""
import json, re, sys
from pathlib import Path

READ_V = set("get list read search find fetch query lookup view show describe count check preview download browse inspect".split())
WRITE_V = set("""send post create delete remove update write upload move cancel publish reply forward share set add insert drop overwrite
approve submit pay book edit modify rename apply save put patch install run execute deploy commit push merge grant revoke invite close
wipe purge erase truncate reset destroy clear kill terminate format flush archive restore""".split())
DESTRUCTIVE_V = set("delete remove drop wipe purge erase truncate reset destroy clear revoke kill terminate overwrite format flush".split())
WRITE = r"\b(" + "|".join(sorted(WRITE_V)) + r")(?:s|es|ed|ing)?\b"   # whole words only (so "settings" and "address" are not writes)
READ = r"\b(" + "|".join(sorted(READ_V)) + r")(?:s|es|ed|ing)?\b"

def flatten(items):
    """Return flat {name, description, schema} dicts from any supported provider shape."""
    out = []
    for t in items if isinstance(items, list) else [items]:
        if not isinstance(t, dict):
            continue
        for key in ("functionDeclarations", "function_declarations"):
            if isinstance(t.get(key), list):
                out.extend(flatten(t[key]))
                break
        else:
            if isinstance(t.get("function"), dict):
                t = t["function"]
            elif isinstance(t.get("toolSpec"), dict):
                t = t["toolSpec"]
            out.append(t)
    return out

def schema(t):
    s = t.get("inputSchema") or t.get("input_schema") or t.get("parameters") or {}
    if isinstance(s, dict) and isinstance(s.get("json"), dict):  # Bedrock wraps the schema in "json"
        s = s["json"]
    return s.get("properties", {}) or {}, set(s.get("required", []) or [])

def name_tokens(n):
    """Strip an MCP namespace (mcp__server__tool, server.tool) and split on _ - . and camelCase."""
    n = n.split("__")[-1].split(".")[-1]
    return [w.lower() for w in re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])|\d+", n)]

def verb_class(n):
    """First token of the name that is a known verb: ('read'|'write'|'destructive'|None, verb)."""
    for t in name_tokens(n):
        if t in DESTRUCTIVE_V: return "destructive", t
        if t in WRITE_V: return "write", t
        if t in READ_V: return "read", t
    return None, None

def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        sys.exit(__doc__)
    try:
        data = json.loads(Path(args[0]).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"cannot read tool definitions from {args[0]}: {e}.  Expected JSON (see usage).")
    tools = flatten(data.get("tools", data) if isinstance(data, dict) and "tools" in data else data)
    out, names = [], [t.get("name", "") for t in tools]
    for t in tools:
        n, d = t.get("name", ""), (t.get("description") or "").strip()
        props, req = schema(t)
        f = []
        add = lambda sev, msg: f.append({"severity": sev, "issue": msg})
        if not d:
            add("FAIL", "no description"); out.append({"tool": n, "findings": f}); continue
        if len(d) < 40: add("WARN", f"description only {len(d)} characters; say what it does, returns and when to use it")
        if len(d) > 2000: add("WARN", f"description {len(d)} characters; long descriptions crowd the model's context")
        if not re.fullmatch(r"[A-Za-z][\w.-]{0,127}", n): add("FAIL", "tool name must be 1-128 letters, digits, _ . - (the MCP specification's SHOULD)")
        elif len(n) > 64: add("WARN", f"tool name is {len(n)} characters; Anthropic accepts up to 128, but the OpenAI API rejects names over 64, so keep it to 64 for portability")
        cls, verb = verb_class(n)
        lead = re.split(r"(?<=[.!?])\s", d)[0]
        lead_w = re.match(r"\s*(\w+)", lead); lv = (lead_w.group(1).lower() if lead_w else "")
        lv_s = re.sub(r"(es|s)$", "", lv)
        lead_read = lv_s in READ_V or lv in READ_V
        lead_write = lv_s in WRITE_V or lv in WRITE_V
        if cls in ("write", "destructive") and lead_read:
            add("FAIL", f"misleading verb: name says '{verb}' (changes data) but the description opens as a read")
        if cls == "read" and lead_write:
            add("FAIL", f"misleading verb: name says '{verb}' (reads) but the description opens as a write")
        if cls == "destructive" and not re.search(r"\b(approv|confirm|irreversib|cannot be undone|permanent|requires)", d, re.I):
            add("WARN", f"destructive tool ('{verb}') does not say that it is irreversible or needs approval")
        ann = t.get("annotations") if isinstance(t.get("annotations"), dict) else {}
        if ann.get("readOnlyHint") is True and cls in ("write", "destructive"):
            add("FAIL", f"annotation readOnlyHint is true but the name says '{verb}' (MCP annotations are hints; clients must not trust them)")
        if ann.get("destructiveHint") is False and cls == "destructive":
            add("WARN", f"annotation destructiveHint is false but the name says '{verb}'")
        if cls == "read" and ann and ann.get("readOnlyHint") is not True:
            add("WARN", "read tool lacks readOnlyHint: true; the MCP default is false, so hosts may treat it as a write")
        for p, spec in props.items():
            pd = (spec or {}).get("description", "")
            if not pd and p.lower() not in d.lower():
                add("WARN" if p not in req else "FAIL", f"parameter '{p}' has no description and is not explained in the tool description")
            if (spec or {}).get("enum") and not any(str(e).lower() in (d + pd).lower() for e in spec["enum"]):
                add("WARN", f"parameter '{p}' enum values are not explained")
        for r in req:
            if r not in props: add("FAIL", f"required parameter '{r}' is not defined in properties")
        mentioned = set(re.findall(r"`([a-z_][a-z0-9_]{2,})`", d)) | set(re.findall(r"\b([a-z]+_[a-z0-9_]+)\b", d))
        for m in sorted(mentioned - set(props) - set(names)):
            add("WARN", f"description mentions '{m}', which is not a parameter (renamed or missing?)")
        out.append({"tool": n, "findings": f})
    # Routing ambiguity: two tools whose descriptions are near duplicates.
    def ws(s): return set(w for w in re.findall(r"[a-z]{4,}", s.lower()))
    amb = []
    for i, a in enumerate(tools):
        for b in tools[i + 1:]:
            A, B = ws(a.get("description", "")), ws(b.get("description", ""))
            if A and B:
                j = len(A & B) / len(A | B)
                if j >= 0.6:
                    amb.append({"tools": [a.get("name"), b.get("name")], "similarity": round(j, 2),
                                "issue": "descriptions nearly identical; say when to pick each one"})
    unknown = []
    if "--skill" in sys.argv:
        body = Path(sys.argv[sys.argv.index("--skill") + 1]).read_text(encoding="utf-8")
        cited = set(re.findall(r"`([A-Za-z][\w.-]*[A-Z][\w.-]*)`", body)) | set(re.findall(r"\btools\.\w+\.(\w+)", body))
        short = {x.split("-")[-1] for x in names} | set(names)
        ignore = {"SKILL", "MD", "JSON", "README", "TODO", "N/A", "PASS", "FAIL", "WARN"}
        unknown = sorted(c for c in cited if c.split("-")[-1].split(".")[-1] not in short
                         and not c.endswith((".md", ".py", ".json", ".txt", ".zip"))
                         and c not in ignore and not c.isupper())
    if not tools and not unknown:
        res = {"tools_checked": 0, "status": "N/A", "detail": "no tools defined and no real tool names cited"}
        if "--json" in sys.argv:
            print(json.dumps(res, indent=2))
        else:
            print("tool descriptions: N/A (no tools defined and no real tool names cited)")
        return
    total = sum(len(o["findings"]) for o in out) + len(amb) + len(unknown)
    fails = sum(1 for o in out for x in o["findings"] if x["severity"] == "FAIL")
    res = {"tools_checked": len(tools), "status": "FAIL" if fails else ("WARN" if total else "PASS"),
           "per_tool": [o for o in out if o["findings"]], "routing_ambiguity": amb,
           "skill_mentions_unknown_tools": unknown}
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2)); return
    print(f"tool descriptions: {res['status']}  ({len(tools)} tool(s), {fails} FAIL, {total - fails} WARN)")
    for o in res["per_tool"]:
        for x in o["findings"]:
            print(f"  {x['severity']:<4} {o['tool']}: {x['issue']}")
    for a in amb:
        print(f"  WARN {a['tools'][0]} / {a['tools'][1]}: {a['issue']} (similarity {a['similarity']})")
    for u in unknown:
        print(f"  WARN skill mentions tool '{u}', which is not in the tool list")

if __name__ == "__main__":
    main()
