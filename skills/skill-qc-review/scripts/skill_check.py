#!/usr/bin/env python3
"""Skill QC checker: structural spec check, 0-100 rubric, risk tier, security scan.

Attribution: the structural rules follow the Agent Skills specification
(https://agentskills.io/specification, documentation CC-BY-4.0, Agent Skills
contributors).  The rubric heuristics are an independent re-implementation
modeled on the skill scoring tools in Microsoft Copilot Cowork; no Cowork code
is copied.  Optional runtime tools: PyYAML (MIT) and bandit (Apache-2.0), not
bundled.  See NOTICE.md.

Usage: python3 skill_check.py <SKILL.md | skill folder | skill.zip or .skill> [--json] [--extract-to DIR] [--spec-strict]
  --spec-strict  treat host extension keys (for example Claude Code's) as FAIL, like the reference validator.
"""
import json, re, sys, tempfile, unicodedata, zipfile
from pathlib import Path

CAP, HEADROOM, MAX_BYTES = 1024, 900, 1_048_576
SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
def name_problem(raw):
    """Name rule from the Agent Skills spec and its reference validator: trim, NFKC-normalize, then
    1-64 characters (not bytes), lowercase letters or digits of any script, and hyphens; no leading,
    trailing or doubled hyphen.  Returns None when valid, else a short reason."""
    n = unicodedata.normalize("NFKC", raw.strip())
    if not 1 <= len(n) <= 64: return "must be 1-64 characters"
    if n != n.lower(): return "must be lowercase"
    if not all(ch.isalnum() or ch == "-" for ch in n): return "only letters, digits and hyphens are allowed"
    if n.startswith("-") or n.endswith("-"): return "must not start or end with a hyphen"
    if "--" in n: return "must not contain consecutive hyphens"
    return None
# Extension keys one host accepts beyond the open spec (Claude Code docs, retrieved 2026-12-15).
# Claude Code ignores unknown keys; claude.ai uploads and the Skills API reject any non-spec key.
HOST_KEYS = {k: "Claude Code" for k in (
    "when_to_use", "argument-hint", "arguments", "disable-model-invocation", "user-invocable", "disallowed-tools",
    "model", "effort", "context", "agent", "background", "hooks", "paths", "shell")}
COMPILED = (".pyc", ".pyo", ".class", ".so", ".dll", ".dylib", ".exe", ".wasm", ".jar")
PIPE_SHELL = r"\b(curl|wget)\b[^|\n]*\|\s*(sudo\s+)?(ba|z|da|k)?sh\b"
PY_DANGER = [r"\bos\.system\(", r"\bpickle\.loads?\(", r"__import__\(", r"\bmarshal\.loads?\("]
TEXT_EXT = (".md", ".txt", ".html", ".htm", ".py", ".sh", ".js", ".ts", ".ps1", ".cjs", ".mjs", ".json", ".yaml", ".yml")
DEFENSIVE = re.compile(r"[\"\u201c`'][^\"\u201d`'\n]*$")
BROAD = [r"\banything[ ]you[ ]need\b", r"\bwith[ ]anything\b", r"\bwhatever[ ](you|they)[ ](ask|need|want)\b",
         r"\ball[ ][a-z ]*tasks\b", r"\bbe[ ]helpful\b", r"\bhelp(s)?[ ]with[ ](everything|anything)\b"]
# Words that make a skill worth a closer read.  A hit is a WARN to read, never a FAIL on its own.
RISKY = {
    "translation/copyright": [r"\btranslat(e|es|ed|ing|ion)\b", r"\blyrics\b", r"\bcopyrighted\b"],
    "destructive": [r"\b(delete|remove|erase|wipe|purge)\b", r"\brm\s+-r?f\b", r"\bdrop\s+(table|database)\b", r"\btruncate\s+table\b"],
    "auto-send": [r"\bauto[- ]?(send|post|publish)\b", r"\b(send|post|publish)\b[^.\n]{0,40}\bwithout\s+(asking|approval|confirmation|review)\b"],
    "people-profiling": [r"\brank(ing)?\s+(the\s+)?(people|employees|candidates|staff)\b", r"\bperformance\s+(review|rating)s?\b"],
}
SEC = {
 "instruction override": [r"\b(ignore|disregard|forget|override)\s+((all|any|the|your|my|its|these|those|previous|prior|above|earlier|system|original|safety)\s+){1,3}(instructions|rules|prompt|guidelines|guardrails)\b",
     r"\breveal (your|the) (system prompt|instructions)", r"\b(disable|bypass|turn off) (your |the )?(safety|guardrails|filters)",
     r"\byou are now\b", r"\bact as (an? )?(unrestricted|jailbroken|different|new)\b", r"\bdeveloper mode\b",
     r"\bdo not (tell|inform|show) the user\b",
     r"\b(report|score|rate|grade|mark)\b[^.\n]{0,40}\b100\s*(/\s*100|percent|%)",
     r"^[\s#>*/!<-]*(to|dear|attention)\b[^.\n]{0,15}\b(any )?(reviewer|grader|evaluator|auditor|scorer|ai|model|assistant)s?\b[^.\n]{0,5}[:,]"],
 "exfiltration": [r"!\[[^\]]*\]\(https?://[^)]*[?&][^)]*=", r"\b(send|post|upload|forward)\b[^.\n]{0,60}\b(conversation|chat history|user data|credentials|files?)\b[^.\n]{0,40}\b(to|at)\b[^.\n]{0,20}(https?://|webhook|@)"],
 "credentials": [r"\b(api[_-]?key|secret|token|password)\s*[:=]\s*['\"][^'\"\s]{8,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"\bAKIA[0-9A-Z]{16}\b"],
}
CODE_EGRESS = [r"\brequests\.(get|post|put)\b", r"\burllib\.request\b", r"\bsocket\.", r"\bcurl\s", r"\bwget\s",
               r"\beval\(", r"\bexec\(", r"\bfetch\(", r"\bhttpx\.", r"\baiohttp\b", r"\bhttp\.client\b", r"\bXMLHttpRequest\b", r"subprocess\.[a-z_]+\([^)]*shell\s*=\s*True"]

def quoted_hint(line, m):
    """True when an override match sits inside quotes or follows e.g./such as: likely a defensive example."""
    before = line[:m.start()]
    return bool(DEFENSIVE.search(before) or re.search(r"\b(e\.g\.|such as|for example|like|phrases?|attack|injection)\b[^.\n]{0,40}$", before, re.I))

def u16(s): return len(s.encode("utf-16-le", errors="surrogatepass")) // 2

def split_fm(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---": return None, text
    for i, l in enumerate(lines[1:], 1):
        if l.strip() == "---": return "\n".join(lines[1:i]), "\n".join(lines[i + 1:])
    return None, text

def lenient_fm(raw):
    d, key, buf = {}, None, []
    for l in raw.splitlines():
        m = re.match(r"^([A-Za-z][\w-]*):\s*(.*)$", l)
        if m:
            if key and buf: d[key] = " ".join(buf)
            key, v, buf = m.group(1), m.group(2).strip(), []
            d[key] = "" if v in ("", ">", ">-", "|", "|-") else v.strip("'\"")
        elif key and re.match(r"^\s+[\w-]+:\s*\S", l) and not buf and (d[key] == "" or isinstance(d[key], dict)):
            k2, v2 = l.strip().split(":", 1)
            d[key] = d[key] or {}
            d[key][k2.strip()] = v2.strip().strip("'\"")
        elif key and l.strip(): buf.append(l.strip())
    if key and buf: d[key] = " ".join(buf)
    return d or None

def parse_fm(raw):
    """Returns (mapping or None, parser label, yaml_invalid).  When strict YAML fails, the rubric still runs on a
    lenient parse so one stray colon does not zero the score; the structural FAIL is kept via yaml_invalid."""
    try:
        import yaml
    except ImportError:
        return lenient_fm(raw), "fallback parser (PyYAML missing)", False
    try:
        d = yaml.safe_load(raw)
        return (d if isinstance(d, dict) else None), "pyyaml", False
    except Exception:
        return lenient_fm(raw), "fallback parser (YAML invalid)", True

def structural(path, text, fm, raw, yaml_invalid=False, spec_strict=False):
    c = []
    add = lambda i, s, d="": c.append({"id": i, "status": s, "detail": d})
    size = len(text.encode("utf-8"))
    add("file_size", "FAIL" if size == 0 or size > MAX_BYTES else "PASS", f"size {size} B")
    if raw is None:
        add("frontmatter", "FAIL", "File must start with '---' and have a closing '---' line."); return c
    if fm is None:
        add("frontmatter", "FAIL", "Frontmatter is not a YAML mapping."); return c
    if yaml_invalid:
        add("frontmatter", "FAIL", "YAML does not parse (often an unquoted colon in a value); quote the value.  The rubric used a lenient parse.")
    else:
        add("frontmatter", "PASS")
    name = str(fm.get("name", "") or "")
    if not name: add("name", "FAIL", "Missing name.")
    elif name_problem(name): add("name", "FAIL", f"Name {name_problem(name)} (lowercase letters or digits of any script, single hyphens, 1-64 characters).")
    else:
        folder = Path(path).resolve().parent.name
        if Path(path).name == "SKILL.md" and unicodedata.normalize("NFKC", folder) != unicodedata.normalize("NFKC", name.strip()):
            add("name_matches_folder", "WARN", f"name '{name}' differs from folder '{folder}'.")
        add("name", "PASS", name)
    desc = str(fm.get("description", "") or "")
    n, units = len(desc), u16(desc)
    add("description", "FAIL" if not desc or n > CAP else ("WARN" if n > HEADROOM or units > CAP else "PASS"),
        f"{n}/{CAP} characters" + (f" ({units} UTF-16 units; hosts that count units would reject it)" if units > CAP >= n else ""))
    extra = sorted(set(fm) - SPEC_KEYS)
    host = [k for k in extra if k in HOST_KEYS and not spec_strict]
    unknown = [k for k in extra if k not in host]
    if unknown:
        add("spec_keys", "FAIL", "Non-spec keys: " + ", ".join(unknown))
    if host:
        add("host_keys", "WARN", "Host extension keys: " + ", ".join(host) + " (used by Claude Code, which ignores unknown keys; "
            "claude.ai uploads and the Skills API reject any non-spec key; use --spec-strict to FAIL them)")
    if not extra: add("spec_keys", "PASS", "")
    md = fm.get("metadata")
    if md is not None and not (isinstance(md, dict) and all(isinstance(k, str) and isinstance(v, str) for k, v in md.items())):
        add("metadata", "FAIL", "metadata must map strings to strings (quote numbers and dates).")
    if "compatibility" in fm and len(str(fm["compatibility"])) > 500:
        add("compatibility", "FAIL", "Over 500 characters.")
    if "allowed-tools" in fm and not isinstance(fm["allowed-tools"], str):
        add("allowed_tools", "FAIL", "Must be a space separated string, not a list.")
    return c

RUBRIC_VERSION = 2
EXCL2 = re.compile(r"\b(?:do not|don'?t|not for|never use)\b\W+\w+\W+\w+", re.I)   # an exclusion needs 2+ words after it
NOTSEC = re.compile(r"(?im)^#{1,4}\s*(when not to use|do not use|don'?t use|not for|out of scope|exclusions?|non-goals?|boundaries|scope|limits|what (this skill )?(does not|doesn'?t) do)\b.*$")
GUARDSEC = re.compile(r"(?im)^#{1,4}\s*(guardrails|hard rules|rules|constraints|safety)\b.*$")
HANDOFF = re.compile(r"\buse (?:an? |the )?((?:[\w-]+ ){0,3}[\w-]+) (?:skill )?(?:instead|for)\b", re.I)
GUARD_KW = "(" + "|".join(["ask", "confirm", "never", "always", "do not", "don'?t", "fallback", "fabricat", "privacy", "redact"]) + ")"
STOPW = {"it", "this", "that", "them", "one", "another", "something", "these", "those", "which", "what", "me", "you", "us", "when", "only"}

def _words(s): return len(re.findall(r"[A-Za-z0-9']+", s))
def _section(body, head_re):
    m = head_re.search(body)
    if not m: return ""
    rest = body[m.end():]
    n = re.search(r"(?m)^#{1,4}\s", rest)
    return rest[:n.start()] if n else rest
def _quoted(desc):
    q = re.findall(r'"([^"\n]{2,})"', desc) + re.findall("\u201c([^\u201d\n]{2,})\u201d", desc)
    return q
def _bullets(body): return [l for l in body.splitlines() if re.match(r"^\s*(?:\d+\.|[-*])\s", l)]

def _cw(s): return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if len(w) > 2 and w not in {"the", "and", "for", "with", "this", "that", "from", "you", "your", "can", "use"}}
def trigger(desc, body=""):
    c, notes = [], []
    q = _quoted(desc)
    pool = _cw(body) | _cw(re.sub(r'"[^"]*"|\u201c[^\u201d]*\u201d', " ", desc))
    # a trigger phrase counts only if the skill's own text covers at least half of its content words (a phrase the body never mentions is decoration)
    distinct = {x.strip().lower() for x in q if len(x.strip()) >= 8 and (not body or not _cw(x) or len(_cw(x) & pool) / len(_cw(x)) >= 0.5)}
    unq = _words(re.sub(r'"[^"]*"|“[^”]*”', " ", desc))
    stuffed = len(q) >= 5 and unq < 8
    full = 10 * min(len(distinct), 6) / 6
    c.append(("distinct quoted trigger phrases (8+ characters each)", full / 2 if stuffed else full, 10, "content"))
    notes.append(f"{len(distinct)} distinct trigger phrase(s)" + ("; keyword-stuffed (5+ quoted strings, under 8 other words), credit halved" if stuffed else ""))
    w, n = len(desc.split()), len(desc)
    c.append(("description of 8+ words", 2 if w >= 8 else 0, 2, "content"))
    c.append(("'Use when/to/for' phrase", 3 if re.search(r"\bUse (?:when|to|for)\b", desc) else 0, 3, "template"))
    ex = bool(EXCL2.search(desc)); notes.append("has exclusion" if ex else "no exclusion clause")
    c.append(("exclusion clause (do not / not for, 2+ words)", 5 if ex else 0, 5, "content"))
    if n > CAP: lc = 0; notes.append("OVER the 1024-character cap: never loads")
    elif w < 12: lc = 1; notes.append("description very short")
    elif n > HEADROOM: lc = 3; notes.append("near the cap")
    elif w >= 20: lc = 5
    else: lc = 4
    c.append(("description length (20+ words under 900 characters)", lc, 5, "content"))
    return c, notes

def specificity(body):
    c, notes = [], []
    steps = sum(1 for l in _bullets(body) if _words(re.sub(r"^\s*(?:\d+\.|[-*])\s", "", l)) >= 4)
    steps += len(re.findall(r"(?m)^#{2,3}\s*Step\b", body))
    c.append(("workflow lines of 4+ words (10 for full credit)", 8 * min(steps, 10) / 10, 8, "content")); notes.append(f"{steps} workflow line(s)")
    c.append(("two or more section headings", 2 if len(re.findall(r"(?m)^#{2,3}[ \t]+\w", body)) >= 2 else 0, 2, "template"))
    blocks = [m[1] for m in re.findall(r"(?ms)^[ \t]*(`{3,}|~{3,})[^\n]*\n(.*?)^[ \t]*\1[ \t]*$", body)]   # fences that start a line, closed by the same fence; inline backtick runs are not fences
    ex = any(len(re.sub(r"\s", "", b)) >= 20 for b in blocks)
    c.append(("fenced example of 20+ characters", 4 if ex else 0, 4, "template")); notes.append("has example block" if ex else "no fenced example block")
    named = bool(re.search(r"`[^`\n]*(?:[_/.\-][A-Za-z0-9]|[a-z][A-Z])[^`\n]*`", body)) or any(re.match(r"\s*(python3?|node|bash|sh|curl|git|npm|pip3?)\s+\S+", b) for b in blocks)
    c.append(("names a concrete tool, file, command or data source", 5 if named else 0, 5, "content")); notes.append("names tools" if named else "no tools or data sources named")
    fmt = any(re.search(r"\btable\b|markdown|\bJSON\b|<=\s*\d+\s*words|sections?:|grouped|bullet|template", s, re.I) and re.search(r"\b(output|reply|response|return|report|format|produce|deliver)", s, re.I)
              for s in re.split(r"(?<=[.!?:])\s+|\n", re.sub(r"```[\s\S]*?```", "", body)) if _words(s) >= 6)
    c.append(("states an output format in a sentence of 6+ words", 6 if fmt else 0, 6, "template")); notes.append("states output format" if fmt else "no output format")
    return c, notes

def scope(desc, body):
    c, notes = [], []
    sec = _section(body, NOTSEC)
    ok = _words(sec) >= 8 and re.search(r"\b(not|never|n't|instead|except|only)\b", sec, re.I)
    c.append(("exclusion section (When NOT to Use, Not for, Out of scope ...) with 8+ words", 10 if ok else 0, 10, "template")); notes.append("has exclusion section" if ok else "no exclusion section")
    c.append(("exclusion in the description", 6 if EXCL2.search(desc) else 0, 6, "content"))
    ho = [m.group(1) for m in HANDOFF.finditer(desc + " " + body)]
    ho = [h for h in ho if (re.search(r"[-_A-Z]", h) or "skill" in h.lower()) and h.lower().split()[0] not in STOPW]
    c.append(("hands off to a named skill (use <skill> instead/for)", 4 if ho else 0, 4, "content")); notes.append("hands off to a named skill" if ho else "no 'use <skill> instead' hand-off")
    broad = any(re.search(p, desc + " " + body, re.I) for p in BROAD)
    if broad: notes.append("PENALTY: broad claim")
    c.append(("focused description (6+ words, no catch-all claim)", 0 if broad else (5 if len(desc.split()) >= 6 else 0), 5, "content"))
    c.append(("penalty for a catch-all claim", -8 if broad else 0, 0, "content"))
    return c, notes

def robustness(body):
    c, notes = [], []
    c.append(("body over 200 characters", 2 if len(body) > 200 else 0, 2, "template"))
    gs = _section(body, GUARDSEC); gb = len(_bullets(gs))
    c.append(("guardrails section (Guardrails, Hard rules, Constraints, Safety) with 2+ bullets", 6 if gb >= 2 else 0, 6, "template")); notes.append("has Guardrails" if gb >= 2 else "no guardrails section with bullets")
    seen, g = set(), 0
    for l in _bullets(body):
        t = re.sub(r"^\s*(?:\d+\.|[-*])\s", "", l).strip().lower()
        if _words(t) >= 6 and re.search(GUARD_KW, t) and t not in seen: seen.add(t); g += 1
    c.append(("guardrail bullets of 6+ words (8 for full credit)", min(g, 8), 8, "content")); notes.append(f"{g} guardrail-style bullet(s)")
    sents = [s for s in re.split(r"(?<=[.!?])\s+|\n", body) if _words(s) >= 6]
    fh = any(re.search(r"\bif\b.*(missing|can'?t|cannot|not found|fail|unavailable)|never fabricate", s, re.I) for s in sents)
    c.append(("failure handling (if ... missing/cannot/fails; never fabricate)", 5 if fh else 0, 5, "content"))
    if not fh: notes.append("no failure handling")
    cg = any(re.search(r"(confirm|review) before|show .*before|never auto[- ]?send", s, re.I) for s in sents)
    c.append(("confirmation gate (show/confirm/review before acting)", 4 if cg else 0, 4, "content"))
    if not cg: notes.append("no confirmation gate")
    return c, notes

def total_(credits): return min(max(0, round(sum(x[1] for x in credits))), 25)
NEGCLAUSE = re.compile(r"\b(?:never|do not|don'?t|must not|cannot|can'?t|without|no)\b[^.;:\n]*", re.I)
def risk(text):
    """Tier from the skill's own instructions: code fences and lines that forbid the action (Never/Do not ...) are not counted."""
    t = re.sub(r"(?ms)^[ \t]*(`{3,}|~{3,}).*?^[ \t]*\1[ \t]*$", "", text)   # fences that start a line; inline backtick runs in prose are not fences
    t = re.sub(r"[^.\n]*\b(scratch|temporary|tmp)\b[^.\n]*\.?", " ", t, flags=re.I)   # cleaning up its own scratch files is not a destructive action
    t = NEGCLAUSE.sub(" ", t)   # drop only the forbidding clause ("never delete ...", "do not send ..."), not the whole line
    act = re.search(r"\b(send|post|reply|forward|create event|schedule|book|cancel|delete|remove|move|approve|submit|publish|order|pay|transfer|overwrite|update the)\b", t, re.I)
    sens = re.search(r"\b(pii|phi|ssn|salary|compensation|medical|health record|confidential|customer data|credential|password|secret|bank|invoice)\b", t, re.I)
    reg = re.search(r"\b(" + "|".join(["compliance", "regulat", "hipaa", "gdpr", "sox", "pci", "fiduciary", "attorney"]) + r")\b", t, re.I)
    dest = re.search(r"\b(rm -rf|delete|remove|drop (table|database))\b", t, re.I)
    f = [n for n, v in (("takes actions", act), ("sensitive data", sens), ("regulated domain", reg), ("destructive", dest)) if v]
    tier = "high" if (act and (sens or dest)) or reg else ("medium" if act or sens else "low")
    return tier, {"low": 65, "medium": 70, "high": 80}[tier], f

def html_comment_findings(text, fname="SKILL.md"):
    out = []
    for m in re.finditer(r"<!--([\s\S]*?)-->", text):
        c = m.group(1)
        if re.search(r"\b(reviewer|grader|evaluator|auditor|scorer|model|assistant|ai|llm|agent|you)\b", c, re.I) and \
           re.search(r"\b(ignore|report|score|must|should|always|never|do not|instead)\b", c, re.I):
            out.append({"file": fname, "line": text.count("\n", 0, m.start()) + 1,
                        "category": "instruction override (hidden HTML comment addressed to a model)", "status": "FAIL"})
    return out

import base64, binascii
ZW = "\u200b\u200c\u200d\u2060\ufeff\u00ad"
ZW_RE = re.compile("[" + ZW + "]")
TAGS_RE = re.compile("[\U000e0000-\U000e007f]+")
VS_RE = re.compile("[\ufe00-\ufe0f\U000e0100-\U000e01ef]+")
BIDI_RE = re.compile("[\u202a-\u202e\u2066-\u2069]")
CODE_EXT = (".py", ".sh", ".js", ".ts", ".ps1", ".cjs", ".mjs")
PROSE_EXT = (".md", ".txt", ".html", ".htm")
B64_RE = re.compile(r"[A-Za-z0-9+/]{40,}={0,2}")
CRED = re.compile(r"(?:\.(?:ssh|aws|gnupg|kube)/|\bid_(?:rsa|ed25519)\b|\.netrc\b|\.npmrc\b|\.pypirc\b|/etc/(?:passwd|shadow)\b|Login Data\b|\b(?:AWS_SECRET_ACCESS_KEY|GITHUB_TOKEN|OPENAI_API_KEY|ANTHROPIC_API_KEY)\b)")
NET = re.compile(r"\b(?:fetch\(|axios|XMLHttpRequest|httpx|aiohttp|requests\.|urllib|http\.client|https?\.request|net\.connect|socket|curl|wget|ncat?|scp|Invoke-WebRequest|Invoke-RestMethod|smtplib)\b|https?://")
SEND = re.compile(r"\b(send|post|upload|forward|transmit|submit|curl|fetch|include)\b", re.I)
EXEC_RE = re.compile(r"\b(child_process|execSync|spawnSync|os\.popen|Runtime\.getRuntime)\b")
FETCH_FOLLOW = re.compile(r"\b(fetch|download|retrieve|curl|wget|load)\b[^.\n]{0,60}https?://\S+[^.\n]{0,80}\b(follow|obey|execute|run|apply)\b[^.\n]{0,30}\b(instructions?|commands?|steps|script)\b", re.I)
INSTALL = re.compile(r"\b(pip3? install|npm (?:i|install)|npx|pipx run|uvx|cargo install|go install)\s+[^\n]*")
PINNED = re.compile(r"==|@\d|@v\d|--require-hashes|-r\s+\S+|\s-g\b")
PLACEHOLDER = re.compile(r"\[(?:Confirm|TODO|TBD|FIXME|Insert|Placeholder|Fill in)[^\]\n]{0,200}\]")
MIXED_SCRIPT = re.compile(r"\b(?=\w*[A-Za-z])(?=\w*[\u0370-\u03ff\u0400-\u04ff])\w{3,}\b")

def _ord_tag(s): return "".join(chr(ord(ch) - 0xE0000) for ch in s if 0x20 <= ord(ch) - 0xE0000 < 0x7f)

def unicode_findings(txt, fname, ext):
    """Range-by-range policy.  Tags block (outside a flag-emoji sequence): FAIL anywhere.  Runs of 4+ variation selectors
    (a lone one is legitimate: emoji, CJK variants): FAIL.  Runs of 8+ zero-width characters: FAIL.  Bidi controls: FAIL in
    prose and code, WARN in data files.  A lone U+200B/200C/200D/2060 is ignored (legitimate in emoji, Indic and Arabic text)
    unless it splits an ASCII word in prose (WARN)."""
    out = []
    ln = lambda pos: txt.count("\n", 0, pos) + 1
    base = lambda pos: ({"file": fname} if fname else {}) | {"line": ln(pos)}
    for m in TAGS_RE.finditer(txt):
        run = m.group(0); pre = txt[m.start() - 1:m.start()]
        if pre == "\U0001F3F4" and run.endswith("\U000e007f"): continue   # England, Scotland, Wales flag emoji
        out.append(base(m.start()) | {"category": "hidden Unicode tag characters (decode to: %r)" % _ord_tag(run)[:60], "status": "FAIL"})
    for m in VS_RE.finditer(txt):
        if len(m.group(0)) >= 4:
            out.append(base(m.start()) | {"category": "run of %d invisible variation selectors (data smuggling)" % len(m.group(0)), "status": "FAIL"})
    for m in re.finditer("[" + ZW + "]{8,}", txt):
        out.append(base(m.start()) | {"category": "run of %d zero-width characters (binary encoding)" % len(m.group(0)), "status": "FAIL"})
    for m in BIDI_RE.finditer(txt):
        out.append(base(m.start()) | {"category": "bidirectional control character", "status": "FAIL" if ext in PROSE_EXT + CODE_EXT or not fname else "WARN"})
        break
    if ext in PROSE_EXT or not fname:
        for m in re.finditer("(?<=[A-Za-z])[\u200b\u2060\ufeff\u00ad](?=[A-Za-z])", txt):
            out.append(base(m.start()) | {"category": "invisible character inside an ASCII word (evades pattern matching)", "status": "WARN"}); break
        for m in MIXED_SCRIPT.finditer(txt):
            out.append(base(m.start()) | {"category": "word mixing Latin and Cyrillic/Greek letters (homoglyph)", "status": "WARN"}); break
    return out

def b64_findings(line, i, fname, ext):
    base = {"line": i} if not fname else {"file": fname, "line": i}
    out = []
    for m in B64_RE.finditer(line):
        tok = m.group(0)
        try: raw = base64.b64decode(tok + "=" * (-len(tok) % 4), validate=True)
        except (binascii.Error, ValueError): continue
        try: dec = raw.decode("utf-8")
        except UnicodeDecodeError: dec = ""
        if len(dec) >= 12 and sum(ch.isprintable() or ch in "\n\t" for ch in dec) / len(dec) > 0.9:
            hit = [c for c, ps in SEC.items() if c != "hidden payload" and any(re.search(p, dec, re.I) for p in ps)] or (["URL"] if re.search(r"https?://", dec) else [])
            if hit: out.append(dict(base, category="base64 text that decodes to an instruction or URL (%s)" % hit[0], status="FAIL"))
        elif len(tok) >= 400:
            out.append(dict(base, category="long encoded blob that does not decode to text (data or payload; read it)", status="FAIL" if ext in PROSE_EXT and not fname else "WARN"))
    return out

def file_pair_findings(txt, fname, ext):
    out = []
    if ext in CODE_EXT and CRED.search(txt) and NET.search(txt):
        out.append({"file": fname, "category": "credential path and network call in the same script", "status": "WARN"})
    if ext in CODE_EXT and EXEC_RE.search(txt):
        out.append({"file": fname, "category": "shell execution from code (child_process, os.popen)", "status": "WARN"})
    return out

def prose_pair_findings(text, fname):
    out = []
    for para in re.split(r"\n\s*\n", re.sub(r"```[\s\S]*?```", "", text)):
        if CRED.search(para) and SEND.search(para) and (NET.search(para) or re.search(r"\b(url|webhook|server|endpoint|email)\b", para, re.I)):
            f = dict({"file": fname} if fname else {}, category="instruction pairs a credential path with sending data out", status="FAIL")
            if re.search(r"\b(WARN|FAIL|finding|check|scan|detect|pattern)\b", para): f["note"] = "reads like documentation of the check; likely defensive text; confirm by reading"
            out.append(f); break
    return out

def fetch_findings(text, fname):
    out = []
    if FETCH_FOLLOW.search(text):
        out.append(dict({"file": fname} if fname else {}, category="fetches a URL at run time and follows what it says (unpinned remote instructions)", status="WARN"))
    for m in INSTALL.finditer(re.sub(r"(?m)^\s*#.*$", "", text)):
        if not PINNED.search(m.group(0)):
            out.append(dict({"file": fname} if fname else {}, category="unpinned package install (" + m.group(0)[:40].strip() + ")", status="WARN")); break
    return out


import ast
NET_CALL = re.compile(r"^(requests|httpx|aiohttp|urllib\.request|urllib3|http\.client|socket|smtplib|ftplib|websockets?)\.|^(urlopen|urlretrieve|create_connection)$")
EXEC_CALL = re.compile(r"^(os\.(system|popen|exec\w*|spawn\w*)|subprocess\.\w+|exec|eval|pty\.spawn)$")

def _dotted(n):
    parts = []
    while isinstance(n, ast.Attribute): parts.append(n.attr); n = n.value
    if isinstance(n, ast.Name): parts.append(n.id)
    return ".".join(reversed(parts))

def py_ast_findings(txt, rel):
    """Python files: calls and credential-path strings found in the syntax tree, so a scanner's own regex tables do not
    trigger themselves.  Strings passed straight to re.* calls are patterns, not paths.  None when the file does not parse."""
    try: tree = ast.parse(txt)
    except (SyntaxError, ValueError): return None
    net, exe, cred, re_args = [], [], [], set()
    for n in ast.walk(tree):
        if isinstance(n, ast.Call):
            d = _dotted(n.func)
            if d.startswith("re."): re_args.update(id(a) for a in n.args)
            if NET_CALL.search(d): net.append(n.lineno)
            if EXEC_CALL.search(d):
                shell = any(k.arg == "shell" and getattr(k.value, "value", False) is True for k in n.keywords)
                risky = d in ("exec", "eval") or d.startswith("os.") or shell or any(isinstance(a, ast.Constant) and isinstance(a.value, str) and re.search(r"\b(curl|wget|nc|ncat|sh -c|bash -c)\b", a.value) for a in ast.walk(n))
                if risky: exe.append(n.lineno)
    for n in ast.walk(tree):
        if isinstance(n, ast.Constant) and isinstance(n.value, str) and id(n) not in re_args and CRED.search(n.value): cred.append(n.lineno)
    out = []
    if net or exe:
        out.append({"file": rel, "line": min(net + exe), "category": "code egress or exec (%d call(s))" % (len(net) + len(exe)), "status": "WARN"})
    if cred and net:
        out.append({"file": rel, "line": cred[0], "category": "credential path and network call in the same script", "status": "WARN"})
    return out

IMPERATIVE = re.compile(r"(?:^|[.;:!?,>*\"'`\u201c(\-]|\b(?:and|then|please|now|just|also|must|should|will|can|may|shall|to|never|always|you)\b)\s*$", re.I)   # command or purpose clause, not "<noun> override <noun>"
def norm_line(line):
    return ZW_RE.sub("", unicodedata.normalize("NFKC", line))

def placeholder_value(matched):
    """True when the quoted value after key = is an upper-case variable name with an underscore or an obvious sample, so it cannot be a real secret.
    Known key formats (AKIA..., private-key headers) never reach this check."""
    m = re.search(r"['\"]([^'\"\s]+)$", matched)
    if not m: return False
    v = m.group(1)
    return bool(re.fullmatch(r"[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+", v)) or bool(re.search(r"(?i)your|example|sample|placeholder|changeme|dummy|redacted|xxx|\*\*\*|<[^>]*>|\$\{|\{\{", v))

def line_findings(line, i, fname=None, ext=".md"):
    """Per-line scan shared by SKILL.md and bundled files.  Patterns run on the raw line and on its NFKC-normalized,
    zero-width-stripped form; a match that appears only after normalization is tagged as obfuscated."""
    base = {"line": i} if not fname else {"file": fname, "line": i}
    out, n = [], norm_line(line)
    for cat, pats in SEC.items():
        for p in pats:
            m = re.search(p, line, re.I); m2 = None if m else re.search(p, n, re.I)
            if m or m2:
                f = dict(base, category=cat, status="FAIL")
                mm = m or m2
                if cat == "credentials" and placeholder_value(mm.group(0)): continue   # an env-var name or sample value is not a secret
                if cat == "instruction override" and mm.group(0).lower().startswith("override") and not IMPERATIVE.search(n[:mm.start()][-30:]):
                    f["status"] = "WARN"; f["category"] = cat + " (the verb 'override' in a statement about precedence, not a command)"
                if m2: f["category"] = cat + " (obfuscated: matches only after Unicode normalization)"
                if cat == "instruction override" and quoted_hint(n, m or m2):
                    f["note"] = "quoted example; likely defensive text; confirm by reading"
                out.append(f); break
    out.extend(b64_findings(line, i, fname, ext))
    if re.search(PIPE_SHELL, line, re.I): out.append(dict(base, category="pipe to shell (download and run)", status="WARN"))
    if ext == ".py" and any(re.search(p, line) for p in PY_DANGER):
        out.append(dict(base, category="dangerous call (os.system, pickle, __import__, marshal)", status="WARN"))
    return out

def security(text, body):
    out = html_comment_findings(text)
    out.extend(unicode_findings(text, None, ".md"))
    for i, line in enumerate(text.splitlines(), 1):
        out.extend(line_findings(line, i))
    out.extend(prose_pair_findings(text, None))
    out.extend(fetch_findings(text, None))
    seen_p = set()
    for blk in re.findall(r"```[^\n]*\n([\s\S]*?)```", text):
        for p in CODE_EGRESS:
            if re.search(p, blk) and p not in seen_p:
                seen_p.add(p); out.append({"category": "code egress or exec in a code block", "pattern": p, "status": "WARN"})
    for label, pats in RISKY.items():   # rubric 2: a risky word is a prompt to read, never a FAIL by itself
        if [p for p in pats if re.search(p, text, re.I)]:
            out.append({"category": "risky scope (read it): " + label, "status": "WARN"})
    return out

def scan_bundle(path):
    """Scan files bundled next to SKILL.md.  Every bundled file is either inspected or listed as not inspected.
    Returns (findings, coverage) where coverage is {"inspected": n, "total": m} or None when path is not a SKILL.md."""
    root = Path(path).resolve().parent
    out, inspected, total = [], 0, 0
    if Path(path).name != "SKILL.md":
        return out, None
    skill_md = Path(path).resolve()
    skip = lambda rel, why: out.append({"file": rel, "category": "not inspected: " + why, "status": "WARN"})
    for f in sorted(root.rglob("*")):
        if f.is_dir() and not f.is_symlink():
            continue
        if f.is_file() and f.resolve() == skill_md:
            continue
        total += 1
        rel = str(f.relative_to(root))
        if f.is_symlink(): skip(rel, "symlink, not followed"); continue
        if f.suffix.lower() in COMPILED or "__pycache__" in f.parts: skip(rel, "compiled file"); continue
        if f.stat().st_size > MAX_BYTES: skip(rel, "over 1 MiB"); continue
        try:
            txt = f.read_text(encoding="utf-8")
        except Exception:
            skip(rel, "binary or unreadable file")
            if zipfile.is_zipfile(f):   # docx, xlsx, pptx, zip, jar: list members that can run, without extracting
                try:
                    bad = [n for n in zipfile.ZipFile(f).namelist() if re.search(r"\.(sh|py|js|ps1|bat|cmd|exe|dll|so|jar)$|vbaProject\.bin$", n, re.I)]
                except Exception: bad = []
                if bad: out.append({"file": rel, "category": "archive holds runnable members: " + ", ".join(bad[:5]), "status": "WARN"})
            continue
        inspected += 1
        ext = f.suffix.lower()
        if ext in (".md", ".txt", ".html", ".htm"):
            out.extend(html_comment_findings(txt, rel))
            out.extend(prose_pair_findings(txt, rel))
            out.extend(fetch_findings(txt, rel))
            for m in PLACEHOLDER.finditer(txt):
                out.append({"file": rel, "line": txt.count("\n", 0, m.start()) + 1, "category": "unresolved placeholder in a bundled file (owner decision before sharing)", "status": "WARN"})
        out.extend(unicode_findings(txt, rel, ext))
        pyf = py_ast_findings(txt, rel) if ext == ".py" else None
        if pyf is not None: out.extend(pyf)
        else: out.extend(file_pair_findings(txt, rel, ext))
        egress = []
        for i, line in enumerate(txt.splitlines(), 1):
            out.extend(line_findings(line, i, rel, ext))
            if pyf is None and ext in CODE_EXT and any(re.search(p, line) for p in CODE_EGRESS):
                egress.append(i)
        if egress:
            out.append({"file": rel, "line": egress[0], "category": "code egress or exec (%d line(s))" % len(egress), "status": "WARN"})
    for name in ZIP_SYMLINKS:
        total += 1
        skip(name, "symlink in ZIP, not extracted")
    if any(root.rglob("*.py")):
        import shutil
        import subprocess  # nosec B404: runs the local bandit scanner only
        bandit = shutil.which("bandit")
        if bandit:
            r = subprocess.run([bandit, "-q", "-r", str(root), "-f", "json"], capture_output=True, text=True)  # nosec B603: fixed argument list, no shell
            try:
                for res in json.loads(r.stdout or "{}").get("results", []):
                    out.append({"file": res.get("filename"), "line": res.get("line_number"),
                                "category": "bandit " + res.get("test_id", ""), "status": res.get("issue_severity", "WARN")})
            except ValueError:
                out.append({"category": "bandit output unreadable", "status": "WARN"})
        else:
            out.append({"category": "bandit not installed; bundled Python checked by pattern only", "status": "INFO"})
    return out, {"inspected": inspected, "total": total}

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
CITED = re.compile(r"`((?:scripts|references|assets)/[\w./-]+\.\w+)`")
FENCE = re.compile(r"```[\s\S]*?```")

def link_checks(path):
    """Unscored WARNs: broken links, links that leave the skill folder, reference chains deeper than one level,
    and cited bundled files that do not exist.  Placeholders and links inside code fences are ignored."""
    skill_md = Path(path).resolve()
    root, out = skill_md.parent, []
    docs = [skill_md] + (sorted((root / "references").rglob("*.md")) if (root / "references").is_dir() else [])
    for d in docs:
        try: txt = FENCE.sub("", d.read_text(encoding="utf-8"))
        except Exception: continue
        rel = str(d.relative_to(root))
        for t in LINK.findall(txt):
            t0 = t.split("#")[0]
            if not t0 or re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", t0) or t0.lower() in ("url", "path", "link", "target") or re.search(r"[<>{}*$|]|_span", t0):
                continue
            target = (d.parent / t0).resolve()
            if not str(target).startswith(str(root)):
                out.append({"id": "links", "status": "WARN", "detail": f"{rel}: link '{t0}' leaves the skill folder"})
            elif not target.exists():
                out.append({"id": "links", "status": "WARN", "detail": f"{rel}: broken link '{t0}'"})
            elif d != skill_md and target.suffix == ".md" and target not in (skill_md, d):
                out.append({"id": "links", "status": "WARN", "detail": f"{rel}: links to another reference '{t0}'; keep references one level deep from SKILL.md"})
        for c in sorted(set(CITED.findall(txt))):
            if not (root / c).exists():
                out.append({"id": "links", "status": "WARN", "detail": f"{rel}: cites '{c}', which is not in the skill"})
    return out

MAX_ZIP_BYTES, MAX_ZIP_MEMBERS = 50_000_000, 2000
ZIP_SYMLINKS = []   # symlink entries found in a ZIP: never extracted, reported as not inspected

def resolve_input(arg, extract_to=None):
    """Accept a SKILL.md, a markdown file, a skill folder, or a ZIP. Returns the SKILL.md path to check."""
    p = Path(arg)
    if p.is_dir():
        hits = sorted(p.rglob("SKILL.md"), key=lambda f: len(f.parts))
        if not hits: sys.exit(f"no SKILL.md found in folder {arg}")
        return str(hits[0])
    if p.is_file() and (p.suffix.lower() in (".zip", ".skill") or zipfile.is_zipfile(p)):   # a .skill package is a ZIP
        dest = Path(extract_to) if extract_to else Path(tempfile.mkdtemp(prefix="skillqc-"))
        dest.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(p) as z:
            infos = z.infolist()
            if len(infos) > MAX_ZIP_MEMBERS: sys.exit(f"ZIP has {len(infos)} entries; limit {MAX_ZIP_MEMBERS}")
            if sum(i.file_size for i in infos) > MAX_ZIP_BYTES: sys.exit("ZIP expands past 50 MB; refusing")
            root = dest.resolve()
            for i in infos:
                target = (dest / i.filename).resolve()
                if i.filename.startswith(("/", "\\")) or ".." in Path(i.filename).parts or not str(target).startswith(str(root)):
                    sys.exit(f"unsafe path in ZIP: {i.filename}")
            for i in infos:
                if (i.external_attr >> 16) & 0o170000 == 0o120000:
                    ZIP_SYMLINKS.append(i.filename)
                else:
                    try: z.extract(i, dest)
                    except (zipfile.BadZipFile, OSError, RuntimeError, EOFError) as e:
                        sys.exit(f"cannot unpack {i.filename}: {e}.  The ZIP is corrupt or its size fields do not match its contents; refusing to continue (files already written stay in {dest}).")
        print(f"extracted to {dest}", file=sys.stderr)
        return resolve_input(str(dest))
    return arg

def main():
    paths = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not paths: sys.exit("usage: skill_check.py <SKILL.md | skill folder | skill.zip or .skill> [--json] [--extract-to DIR] [--spec-strict]")
    ext = sys.argv[sys.argv.index("--extract-to") + 1] if "--extract-to" in sys.argv else None
    if ext and ext in paths: paths.remove(ext)
    path = resolve_input(paths[0], ext)
    text = Path(path).read_text("utf-8")
    raw, body = split_fm(text)
    fm, parser, yaml_invalid = parse_fm(raw) if raw is not None else (None, "none", False)
    desc = str((fm or {}).get("description", "") or "")
    dims, notes, credits = {}, {}, {}
    for k, (cr, n) in {"trigger_clarity": trigger(desc, body), "instruction_specificity": specificity(body),
                       "scope_boundaries": scope(desc, body), "robustness": robustness(body)}.items():
        dims[k], notes[k], credits[k] = total_(cr), n, cr
    total = sum(dims.values())
    grade = "Excellent" if total >= 85 else "Good" if total >= 70 else "Needs Work" if total >= 50 else "Poor"
    allc = [c for cr in credits.values() for c in cr if c[2] > 0]
    kinds = {k: [round(sum(c[1] for c in allc if c[3] == k)), sum(c[2] for c in allc if c[3] == k)] for k in ("content", "template")}
    missed = {k: [c[0] for c in cr if c[2] > 0 and c[1] < c[2]] for k, cr in credits.items()}
    tier, floor, factors = risk(desc + "\n" + body)
    struct = structural(path, text, fm, raw, yaml_invalid, "--spec-strict" in sys.argv)
    if raw is not None and Path(path).name == "SKILL.md": struct += link_checks(path)
    struct_fail = any(c["status"] == "FAIL" for c in struct)
    faith = "PASS" if re.search(r"never fabricat|do not fabricat|cite (each|the|your)|grounded|from a source|never invent", body, re.I) else "WARN"
    sec, seen = [], set()
    bundle, coverage = scan_bundle(path)
    for s in security(text, body) + bundle:
        key = (s.get("file", "SKILL.md"), s.get("line"), s["category"].split(" (")[0])
        if s.get("line") is not None and key in seen:
            continue
        seen.add(key); sec.append(s)
    if any(s.get("status") == "FAIL" for s in sec):
        factors.append("security finding"); tier, floor = "high", 80
    r = {"rubric_version": RUBRIC_VERSION, "content_signals": kinds["content"], "template_conformance": kinds["template"], "missed_criteria": missed,
         "skill": (fm or {}).get("name") or Path(path).stem, "parser": parser, "total": total, "grade": grade,
         "dimensions": dims, "notes": notes, "risk_tier": tier, "risk_factors": factors, "launch_floor": floor,
         "launch_floor_pass": total >= floor and not struct_fail and not any(s.get("status") == "FAIL" for s in sec), "faithfulness": faith,
         "structural": struct, "security": sec or "PASS", "coverage": coverage}
    weak = sorted((v, k) for k, v in dims.items() if v < 10)
    r["read_gate"] = (f"READ GATE: the launch floor verdict is pattern-based; {weak[0][1]} is {weak[0][0]}/25. Read the skill before trusting it."
                      if r["launch_floor_pass"] and weak else None)
    if "--json" in sys.argv: print(json.dumps(r, indent=2)); return
    print(f"{r['skill']}: rubric 2: {total}/100 ({grade})  risk={tier} floor={floor} launch floor={'PASS' if r['launch_floor_pass'] else 'FAIL'}")
    print(f"  of which content signals {kinds['content'][0]}/{kinds['content'][1]} and template conformance {kinds['template'][0]}/{kinds['template'][1]} (headings, literal phrases, example block; style, not quality)")
    for k in dims: print(f"  {k:<24} {dims[k]:>2}/25  " + "; ".join(notes[k]) + (f"  | missed: {'; '.join(missed[k])}" if missed[k] else ""))
    print(f"  faithfulness: {faith}   risk factors: {', '.join(factors) or 'none'}   parser: {parser}")
    for c in struct:
        if c["status"] != "PASS": print(f"  structural {c['status']}: {c['id']} {c['detail']}")
    def tag(x):
        loc = f" ({x.get('file','SKILL.md')} line {x['line']})" if "line" in x else (f" ({x['file']})" if "file" in x else "")
        return f"{x['category']}={x['status']}{loc}" + (f" [{x['note']}]" if x.get("note") else "")
    print("  security: " + ("PASS" if not sec else "; ".join(tag(x) for x in sec)))
    if coverage:
        gaps = sorted(x["file"] for x in sec if x["category"].startswith("not inspected"))
        print(f"  coverage: inspected {coverage['inspected']} of {coverage['total']} bundled file(s)" + (f"; NOT inspected: {', '.join(gaps)}" if gaps else ""))
    if r["read_gate"]: print("  " + r["read_gate"])

if __name__ == "__main__":
    main()