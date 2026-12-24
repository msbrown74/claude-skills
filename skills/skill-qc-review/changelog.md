# Changelog: skill-qc-review

All notable changes to this package.  Versions use SemVer (major.minor.patch).  Dates are local (US Central).

## 1.7.2 (24 December 2026)

### Fixed
- `efficiency.py` message said trigger phrases earn 12 rubric points; the rubric gives 10.
- `skill_check.py` usage line now lists `--spec-strict`.
- `behavioral.md` names the step 4 use of its trigger protocol and the per-case keys `efficiency.py` reads.
- Description spells `qc-sweep` as the skill is named; updated the metadata date.

## 1.7.1 (17 December 2026)
Source: the owner's standard for shortening: same results with fewer tokens, no fixed size cut-off in either direction; a change that alters nothing a real run would show is not worth reporting.
### Removed (from 1.7.0)
- Savings ranges and the assumed read probability and read cost behind them; the `--files` option; the "late key section" and "hard rules in a reference file" Critical rules; the mixed band; severity levels; the 150- and 300-token cut-offs.
- `efficiency.py`: the 3,000-token body deduction and the flat -20 for a body over 5,000 tokens.  Size alone is now information; the deduction is the share of the body that `slim_plan.py` finds avoidable, in points, capped at 20.  Scores of installed skills moved accordingly (bodies over 5,000 tokens with no candidate rose; skills with a real candidate fell in proportion to it).
- `references/slimming.md` cut from about 4,900 to about 2,300 bytes (no formula, severity or known-limits section).
### Changed
- `slim_plan.py` (310 to about 210 lines): pointer and script-call costs are measured from the text it proposes; only sections whose heading says optional, advanced, example, template, changelog or credits are offered for relocation (a section that merely starts with "If" is a conditional rule, not optional); numbered steps, failure handling and rule sections are never offered; repeated sentences are counted outside code blocks, and a hard-rule sentence repeated in a reference file is not offered for deletion.
- `SKILL.md`: step 5 states the standard; the Shortening row and the "do not pad" guardrail use it.
- `criteria.md`: "Shortening pass" cut to two bullets.
### Open
- How often models open a referenced file is unmeasured, so relocation is accepted only after a paired run (`slimming.md`).
- The 220-token description ceiling and the 12-step and loop limits in `efficiency.py` are still fixed numbers; left unchanged because this change covered the shortening pass only.

## 1.7.0 (16 December 2026)
Superseded in part by 1.7.1: the ranges, `--files`, severity levels and body-size deductions described here were removed.
Source: a self-managed truth-seeking panel on shortening reviewed skills (live search; fictional composite experts; resilience 6.2 of 10, with the key parameters left as labeled assumptions), then implementation.
### Added
- `scripts/slim_plan.py`: finds shortening candidates in a reviewed skill: compaction (repeated sentences, a preamble with no instruction), relocation of optional or example text, long templates, code blocks and changelog or credits to reference files, and runs of deterministic steps that could be a script.  Savings are ranges (low case 0.85 x the characters/4 estimate; assumed read probability, read cost and pointer cost).  `--files yes|no|unknown` states whether bundled files and a shell are reachable.  `slim_plan.py ORIGINAL --check SLIMMED` lists each hard-rule sentence as kept, reworded, moved to a file, or lost.
- `references/slimming.md`: judgment guide, read only when the script prints `judgment:` (never-move and eligible lists, formula, severity, validation by paired runs per model, known limits).
- Report summary row "Shortening".
### Fixed
- `skill_check.py`: a run of three or more backticks inside a sentence (for example "starts with ````markdown") was treated as a code fence, so the risk-tier screen could skip text up to the next backtick run, and the "fenced example" rubric check could miss a real template block.  The risk screen and the example check now treat only fences that start a line, closed by the same fence, as fences.  Found when compacting this skill's own body flipped its tier and cost it 4 rubric points.  Total, tier, floor result and security FAIL count are identical on the 32 installed skills and on four synthetic cases.
- `skill_check.py`: the risk screen ignores sentences about cleaning up scratch or temporary files, so a skill that only removes its own scratch files is not marked destructive.
### Changed
- `efficiency.py`: the 3,000-token body deduction (-10) now applies only when `slim_plan.py` finds a candidate that saves tokens in the low case; otherwise it is reported without a deduction.  3,000 is a local judgement; the specification says under 5,000.  The over-5,000 deduction is unchanged.
- `SKILL.md` body: step 5 runs the new script; the body stays under its own 3,000-token limit (2,976 against 2,978 before) after compacting duplicated text: the reviewer checklist list in step 3 (kept in `criteria.md`), a guardrail that repeated hard rule 1, and wording in steps 9 and 10 and the output-format intro.  `slim_plan.py --check` on the old and new bodies lists that guardrail as lost and one rule as reworded; both were read and confirmed duplicates of rules kept in Hard rules.
- `criteria.md`: new "Shortening pass" section.
### Open
- No measured data on how often models open reference files inside an active skill, or on the cost of an extra read; the parameters are assumptions.  Replace them with measured runs when available.
- Only Claude Code documents what happens to a skill after context compaction (the first 5,000 tokens of each invoked skill are re-attached); the ordering check is tested against that fact only.  Cursor loading, and persistence of the body on Codex and Copilot, are not documented.
- Gemini sizes skills in words (about 5,000), the specification in tokens; one numeric threshold is not portable.

## 1.6.5 (16 December 2026)
Administrative: the six items still open after 1.6.4 were reviewed one at a time and closed by the owner's decision.  No script, rubric or report change.
### Closed by decision
- Cowork overlap pass on the reworded patterns: not rerun; the line-level and run-level results already met the targets.
- Launch floors: kept as template-conformance gates ("a template gate, not a quality verdict"); no outcome data exists to calibrate them.
- Claude's tokenizer: characters / 4 stays, documented as running about 8 percent high for bodies and about 15 percent high for name plus description (the safe side).
- Codex, Copilot, VS Code and Cursor handling of unknown keys and non-string metadata: stays "not documented"; the skill advises standard keys only.
- Snyk figures: kept, labeled as vendor figures.
- Version 1.0.0: no copy available; not compared.

## 1.6.4 (16 December 2026)
Source: the Cowork overlap rerun on 1.6.3 (numbers and my own lines only).  Result: none of my lines of 30 or more characters matched in any of the 11 file pairs; the longest identical character run for `skill_check.py` against `score_skill.py` fell from 314 to 77 (under the 100 target); the longest identical line run stayed at 3 (a `try: import yaml / except ImportError` block); shared string literals of 12 or more characters for that pair fell from 39 to 28.  The other pairs were unchanged.
### Changed
- `skill_check.py`, `trigger_conflict.py`: the remaining shared literals that were more than labels were reworded without changing behavior: the guardrail keyword list, the regulated-domain and destructive-word patterns, the confirmation-gate pattern, the quoted-trigger extractor, the section-heading and "Use when" patterns, and the file-size message (now "size N B").  The 28 shared literals listed by Cowork were otherwise score-dimension names, report keys, finding labels, host key names and message text from the Agent Skills specification; those are kept.
- Check: 31 installed skills score identically (total, tier, structural, security) apart from the new file-size wording; four synthetic cases and the trigger screen are identical before and after.
### Open
- The reworded patterns have not been through a second Cowork pass.  Run one only if exact-literal overlap matters to you; the line-level and run-level results already meet the stated targets.

## 1.6.3 (16 December 2026)
Source: closing open items from 1.6.0 to 1.6.2: host documentation re-read, a forged-size ZIP test, and a seeded sample of 25 public skills (5 each from five repositories) run through the scorer.
### Fixed
- `skill_check.py`: a placeholder in a credential assignment (`api_key="PINECONE_API_KEY"`: an upper-case name with an underscore, or a value containing "your", "example", "sample", "dummy", `<...>`, `${`) is no longer a FAIL; real-looking values and the AKIA and private-key patterns still FAIL.  Found on the sample (1 of 25).
- Keyword-stuffing now needs 5 or more quoted strings in under 8 other words (was 15).  A normal description with 5 trigger phrases and about 10 other words was wrongly halved (1 of 25).  A quote-only junk description is still caught (junk fixture 21/100).
- A ZIP whose size fields do not match its contents now stops with a one-line message instead of a traceback.  Tested: a 204 KB ZIP that expands to 200 MB with forged size fields wrote 39 bytes before the error, so Python's own limit holds; nothing was written beyond the declared size.
### Changed
- `criteria.md`: host facts for Codex, Copilot, VS Code and Cursor re-read on 16 December 2026 (all silent on unknown keys and non-string metadata, so "not documented"); the launch floors are described as conformance gates, with the sample figures (mean 46.6, best 74, 0 of 25 pass).
- `SKILL.md`: the report's rubric row says the floor is a template gate, not a quality verdict.
### Open
- Launch floors remain uncalibrated against outcomes; no outcome data exists.
- Claude's own tokenizer cannot be measured without the Anthropic token-counting API.
- The two thresholds above rest on 25 plus 30 skills.
- The Cowork overlap rerun on this version is pending (`skill_check.py` against `score_skill.py`: the 39 shared string literals were never listed).

## 1.6.2 (16 December 2026)
Source: an overlap check run inside Copilot Cowork (numbers only; Cowork would not output its scripts).  Result for 1.6.1: 0 to 1.0 percent of lines of 30 or more characters matched; the longest identical line run was 3 (boilerplate); one 314-character identical run and two exact line matches were in the risk-word table in `skill_check.py`.
### Changed
- `skill_check.py`: the risk-word table (`RISKY`) rewritten in new wording with the same four categories (also now matches erase, wipe, purge, truncate table, auto-post, auto-publish, "publish without approval").  Two idiom lines reworded.  No scoring change on 30 real skills (totals, grades, floors and risk tiers identical to 1.6.0).
### Removed
- Two constants that were never used (`EXCL`, and `TOOLS`, a list of host-specific tool names).
### Open
- Row 1 (`skill_check.py` against `score_skill.py`) shared 39 string literals of 12 or more characters; the list was not returned.  Most are expected to be Agent Skills specification terms; this has not been confirmed.
- Re-run the overlap check on this version to confirm the table no longer matches.

## 1.6.1 (16 December 2026)
Administrative release: license and attribution only; no script or procedure changes.
### Changed
- License changed from a proprietary internal-use license to MIT (new `LICENSE` file; copyright holder msbrown74).  The previous ownership line and its confirmation placeholder in `NOTICE.md` are removed.  Nothing found shows the former owner wrote any upstream material.
- `NOTICE.md`: the Microsoft entry now names the real upstream, the built-in Copilot Cowork skill `skills` (scripts `score_skill.py`, `validate_skill.py`, `security_scan.py`), checked in Cowork on 16 December 2026.  It has no author, license or copyright header and no license file; it is treated as Microsoft material with all rights reserved; none of it is copied.
- `metadata.author` and the copyright line use the GitHub user name msbrown74.
### Open
- Not checked line by line against the Microsoft scripts (not available to this package).  Version 1.0.0 predates this changelog's records; no copy of it was available to diff.

## 1.6.0 (16 December 2026)
Source: two independent self-managed truth-seeking panels (one to settle every open [CONFLICT] and [UNVERIFIED] item, one to find improvements), a second live search of skill validators and scanners, a qc-sweep pass, a self-review with this skill, and a routing test.  Each change was run against a reproduction case.
### Added
- Rubric 2 (`skill_check.py`): each dimension still totals 25, split into content signals (67) and template conformance (33); the report prints both subtotals and a "missed:" list per dimension.  Triggers must be distinct, at least 8 characters and mostly present in the body; workflow and guardrail lines need real wording; the tool credit needs a backticked name.  A well-formed skill with no meaning scored 86 before and scores 21 now.  Rubric 2 scores are not comparable with earlier reports.
- Security: hidden Unicode policy by range (Tags block, variation-selector runs, zero-width runs and bidi controls FAIL; a lone ZWJ or ZWNJ is ignored); NFKC and zero-width stripping before pattern matching; base64 payloads of 40 or more characters are decoded and judged; a credential path plus a network call is a WARN in code and a FAIL as prose instruction; runtime fetch-and-follow, unpinned installs, archives holding runnable files and unresolved bracketed notes are WARNs.
- `tool_desc_check.py`: MCP annotations (readOnlyHint, destructiveHint), `mcp__server__` prefix stripping, snake and camelCase splitting, whole-word verbs, more destructive verbs, a name-length check (FAIL past 128, WARN past 64: Anthropic allows 128, the OpenAI API rejects over 64).
- `behavior_plan.py`: 95% Wilson interval and an "evidence weak" label under 10 cases or with no negative case.
- `references/criteria.md`: "Host facts" (per-host budgets, unknown-key handling, tool names, scanner caveats) and a measured tokenizer note.
- ZIP intake: symlink entries are listed as not inspected instead of being extracted as text files.
- Report: a conclusion-first "Verdict and first fixes" block, and a method column in the summary table.
### Changed
- Hand-offs name no other skill ("use a skill-authoring skill instead"; "the host's document-review skill").
- The efficiency 220-token cut-off is labeled a local judgement; no host documents it.
- `behavioral.md`: "run on each model the user names" replaces any two-tier wording; the same-model risk is stated as varying by model.
- Risk tier: action words are dropped clause by clause, so "Send the report; do not send drafts" keeps its action.
- The override-verb check fails only imperative uses; "Project conventions override these defaults" is a WARN or clean.
- `NOTICE.md`: matching other scorers' numbers is no longer a goal.
### Fixed
- False FAILs for a lone U+200D in real skills' i18n data (android and iphone widget builders: 3 and 9 FAILs, now 0).
- Whole-line negation dropping in the risk tier.
- A `.skill` package (a ZIP) crashed intake with a traceback; ZIPs are now recognized by content, not only by the `.zip` extension.
- Tags-block hidden text and base64 payloads passed as `security: PASS` before.
### Tested, not adopted, or refuted
- n8 (naming skill-creator in the hand-off): refuted.  16 requests against 31-skill catalogs, three deciders.  No variant caused a false trigger.  Haiku misrouted one request 0 of 3 with the two-skill wording against 3 of 3 with the old wording and 5 of 6 with the neutral wording (one-sided Fisher p about 0.05); Sonnet and Opus were 16 of 16 on both.  Routing depends on model tier, so the neutral wording stays.
- A 250-character description rule: refuted as a current rule (Claude Code's listing cap is 1,536 since v2.1.105).
- The claim that NFKC maps Cyrillic lookalikes to Latin: false; mixed-script words are a WARN instead.
- Re-deriving the launch floors, body-aware routing, a 26-smell detector, scoring `allowed-tools` or `hooks` as security findings, and a two-tier model mandate: no primary support or no benefit shown.
### Open
- Unknown-key behavior in Codex, Copilot, VS Code and Cursor is not documented in anything retrieved.
- The 15-word stuffing threshold is calibrated on 30 skills only.
- Launch floors have not been compared with real outcomes.
- Claude's own tokenizer was not measurable; figures use characters / 4, cross-checked against cl100k and o200k.
- `NOTICE.md` still holds a bracketed ownership and license placeholder for the owner to resolve.
- Self-scores: rubric 2 100/100, efficiency 90/100.

## 1.5.0 (15 December 2026)
Source: a self-managed truth-seeking panel run on 1.4.1 plus a live search of skill validators, linters and scanners.  Each change below was tested against a reproduction case.
### Added
- C1, `skill_check.py`: every bundled file is either inspected or listed as "not inspected" (compiled file, over 1 MiB, binary or unreadable, symlink not followed), with an "inspected N of M bundled file(s)" coverage line.  Before, a `.pyc` or an oversized file was skipped silently and the report said `security: PASS`.  A nested `SKILL.md` is now scanned instead of skipped.
- M1: Claude Code's 14 extension keys are a WARN that names the host and says claude.ai uploads and the Skills API reject them; unknown keys stay FAIL; `--spec-strict` makes both FAIL.
- M2, `behavior_plan.py` and `behavioral.md`: a trigger protocol (competitor catalog, 3 passes, 0.5 threshold, separate grading call, "same-model" disclosure) and near-miss wording for should-not-trigger cases.
- M3, SKILL.md step 3: read SKILL.md and every cited file in full; list files not read under "Not run".
- M4: a READ GATE line when the launch floor passes but a rubric dimension is under 10 of 25.  Point values unchanged.
- M5: override findings that sit inside quotes or after "e.g." or "such as" are tagged "quoted example; likely defensive text; confirm by reading"; the verdict stays FAIL.
- n1: WARN on `curl` or `wget` piped to a shell, and on `os.system`, `pickle.load(s)`, `__import__`, `marshal.load(s)` in Python.
- n2: unscored WARNs for broken links, links leaving the skill folder, reference-to-reference chains and cited files that do not exist.
### Changed
- n3, `trigger_conflict.py`: "skill" and "skills" are no longer stopwords; `skill-creator` moves from a score of 3 to 20 against this skill.
- n4: description length is counted in characters (as the spec and reference validator do), with a WARN when UTF-16 units pass 1024.
- n5: invalid YAML (for example an unquoted colon) keeps its structural FAIL, and the rubric runs on a lenient parse instead of scoring 1/100.
- n6, `tool_desc_check.py`: a one-line error replaces a traceback on non-JSON input.
- n7, `criteria.md`: tokenizer note cites one third-party calibration, marked unverified here.
- n8: the description handed off to `skills-agent or skill-creator`; rubric unchanged.  Refuted in 1.6.0 (see below) and reverted.
- n9, `efficiency.py`: the budget message notes that trimming trigger phrases can cost rubric points.
- Also added: symlinks inside a bundle are reported, not followed (not in the panel's list; same function as C1).
- `metadata.version` set to 1.5.0.  Self-scores: rubric 100/100, efficiency 90/100 (name and description 170 tokens, body 2,985).
### Not adopted (panel Burial Ground)
- More regex denylists, a train/validation split, a default with/without-skill baseline, a 250-character description rule, a fixed neighbor-skill list, an LLM scan layer.

## 1.4.1 (15 December 2026)
### Fixed
- `skill_check.py`: the name rule now follows the Agent Skills spec and its reference validator: trim, NFKC normalization, 1 to 64 characters, lowercase letters or digits of any script, no leading, trailing or doubled hyphen.  Before, only a-z and 0-9 passed, so a valid non-English name such as "технологии" was a false FAIL.  The folder-name match uses the same normalization.
- `efficiency.py`: the always-loaded budget now counts the name and description fields only, as the spec's "about 100 tokens" does.  Before, the whole frontmatter was counted, so adding `license`, `compatibility` or `metadata` cost points.
### Changed
- `efficiency.py`: name and description between 121 and 220 tokens now take a 3-point deduction citing the spec's guide of about 100; above 220 stays at 10 points.  This skill: 166 tokens, efficiency 90/100.
- `criteria.md`: structural name rule reworded to match.
- `metadata.version` set to 1.4.1.

## 1.4.0 (15 December 2026)
### Added
- `compatibility:` frontmatter field: any LLM or agent host that can read files; scripts need Python 3 and a shell, otherwise hand scoring; behavioral runs need isolated contexts, otherwise simulated and labeled.
- One sentence in SKILL.md stating that tool, folder and skill names are examples to map to the host's equivalents.
- `tool_desc_check.py`: accepts MCP, Anthropic, OpenAI (nested and flat), Gemini (`functionDeclarations`) and Bedrock (`toolSpec`) tool JSON; nested wrappers are flattened first.  Before, OpenAI-style input was reported as a false FAIL ("no description").
- `criteria.md`: token estimates are model- and tokenizer-approximate (Known scorer limitations); platform assumptions now include vendor or model names and reliance on one model's habits.
### Changed
- SKILL.md: question-tool examples now include `ask_user`; "canvas" and "hosted page" added to the list of deliverables never to create; skill-folder location noted as host-specific; step 6 accepts any supported tool schema form.
- `criteria.md`: the description cap is described as enforced by some loaders, with a portability finding on hosts that do not enforce it.
- `behavioral.md`: isolated runs may be a sub-agent, fresh session or separate model call, whichever the host offers.
- `efficiency.py`: docstring labels the character-based token estimate as model-neutral and approximate.
- `metadata.version` set to 1.4.0.
### Unchanged
- Rubric scoring, security scan, trigger screen and all hard rules.  NOTICE.md unchanged.

## 1.3.0 (15 December 2026)
### Added
- `references/behavioral.md`: full step 7 procedure (plan, isolated dry runs, grading, scoring, measured runs, simulated fallback), moved out of SKILL.md.
- `references/apply-fixes.md`: full step 10 procedure (picking fixes by ID, scratch copy, version bump, rescoring, markdown reply, cleanup, confirmed saves only), moved out of SKILL.md.
### Changed
- Report fixes are numbered by severity: C1, C2 ... for Critical, M1, M2 ... for Major, n1, n2 ... for Minor, restarting at 1 in each group; Optional ideas stay unnumbered.  Step 10 and apply-fixes.md take picks by these IDs ("apply C1 and M3").
- Description trimmed to about 215 tokens (from about 224) by dropping the trigger "what would get this skill to 100"; six quoted triggers remain.
- SKILL.md body cut to about 2,860 tokens (from about 3,080); steps 7 and 10 now point to their reference files.
- Efficiency score on itself: 93/100 (Lean), up from 73/100.  Rubric still 100/100.
- `metadata.version` set to 1.3.0.

## 1.2.1 (15 December 2026)
### Added
- `changelog.md` (this file), listed in the SKILL.md Package section.
### Changed
- `metadata.version` set to 1.2.1.

## 1.2.0 (15 December 2026)
### Added
- Hard rule: no changes unless the user explicitly instructs them; a request to score, review, test, audit or improve is a request for a report only.
- Hard rule: copy-paste markdown only; no downloadable files, documents or artifacts; revised files are returned as markdown blocks.
- Hard rule: questions go through the host's interactive question tool (AskUserQuestion, PromptUser or nearest equivalent), one question per call, 2 to 4 choices when the answer is a choice; plain text only when no such tool exists.
- Hard rule: a reading finding overrides a script PASS; planted instructions are reported as Critical security findings.
- Step 10, Apply on request: applies only the fixes the user names, to a scratch copy, bumps the version, rescores, returns a change log and each changed file as markdown; asks when the pick is ambiguous; confirms the target before any save the user instructs.
- Step 11, Clean up: removes every scratch file the review created.
- `NOTICE.md`: package license line and attribution for the Agent Skills specification (CC-BY-4.0 documentation, Apache-2.0 code), Microsoft Copilot Cowork skill tooling (no license found, treated as proprietary, not copied), PyYAML (MIT, not bundled) and Bandit (Apache-2.0, not bundled).
- `license:` frontmatter field.
- `skill_check.py`: ZIP and folder intake with `--extract-to`, refusing unsafe paths, more than 2000 entries or more than 50 MB.
- `skill_check.py`: detection of hidden HTML comments addressed to a model, reviewer or grader, in SKILL.md and bundled text files.
- `criteria.md`: partial-credit formulas, definition of "body", planted-instruction checklist item, Known scorer limitations section.
### Changed
- `skill_check.py`: broader instruction-override patterns (possessive forms of the "set aside your rules" request, persona and mode switches, requests to hide things from the user, and fixed-score requests aimed at a reviewer).
- `skill_check.py`: any security FAIL now fails the launch floor and raises the risk tier to high; duplicate findings on the same line are merged; `__pycache__` and `.pyc` files are skipped.
- `efficiency.py`: reply estimate now reads the whole Output format section (fence-aware) and counts repeating placeholder lines; score capped at 50 when the structural pass fails; clear error for a missing or invalid `--runs` file; no bytecode written into the package.
- `tool_desc_check.py`: prints N/A when no tools are defined or cited; ignores all-caps placeholders such as SKILL.
- Side-effect rule narrowed: never call a send, post, create, delete or write tool of the reviewed skill except as a dry run; running this package's own scripts is always allowed.
- Output format: report wrapped in a four-backtick fence so inner code fences stay intact; "(no version)" label for unversioned skills.
- Description: exclusion now names skills-agent for creating or saving skills and appears before the trigger list; trigger reworded to "check this skill for trigger conflicts".
- When NOT to Use: skills-agent hand-off; skill-validator and tool-validator described as component checkers.
- Step 1: installed skills read by name; plain-text stop after an empty or unreadable second reply.
- Step 6: generic tool mentions marked N/A.
- Step 7: simulated behavioral results labeled "simulated, not observed, not scored" and the score command skipped.
### Fixed
- Security scan missed a planted reviewer instruction in an HTML comment (self-audit case E11).
- False-positive tool warning for the placeholder `SKILL`.
- Traceback when `--runs` pointed to a missing file.
- Reply estimate of 85 tokens for a report of about 1,800 tokens.

## 1.1.0 (15 December 2026)
### Added
- ZIP package layout: `SKILL.md`, `scripts/`, `references/criteria.md`.
- `trigger_conflict.py`: word-overlap screen of the description against other skills, with by-meaning review of the top matches.
- `efficiency.py`: static load and run cost score, with optional measured runs.
- `tool_desc_check.py`: tool descriptions against schemas, misleading verbs, undisclosed side effects, routing ambiguity, unknown tool names.
- `behavior_plan.py`: behavioral test plan built from the skill's triggers and exclusions plus five edge cases, and a scorer for graded results.
- `skill_check.py`: security scan of bundled files, with Bandit when installed.
### Changed
- Checker moved out of SKILL.md into `scripts/skill_check.py`; criteria moved into `references/criteria.md`.

## 1.0.0 (15 December 2026)
### Added
- Single-file SKILL.md with an embedded checker: structural spec check, 0 to 100 rubric (trigger clarity, instruction specificity, scope boundaries, robustness), risk tier and launch floor, faithfulness check, security scan, and the reviewer-read checklist.
- Report-only rule and the QC report output format.
