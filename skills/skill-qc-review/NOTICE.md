# NOTICE: skill-qc-review

## Package license
Copyright (c) 2026 msbrown74.  Released under the MIT License; the full text is in `LICENSE`.  The MIT License covers only the original work in this package.  Third-party material is listed below with its own terms, and the MIT License gives no rights to it.

## Source material and third-party notices

### Agent Skills specification
- Source: https://agentskills.io/specification and https://github.com/agentskills/agentskills
- Copyright: the Agent Skills contributors.  The project README states the format was originally developed by Anthropic and released as an open standard.
- License: documentation under Creative Commons Attribution 4.0 International (CC-BY-4.0), https://creativecommons.org/licenses/by/4.0/ ; code in that repository under Apache License 2.0.
- Use here: the structural rules in `scripts/skill_check.py` and `references/criteria.md` (allowed frontmatter keys, the name rule, the description and compatibility limits, the folder layout) restate requirements from the specification documentation.  Changes were made: the rules were summarized, reworded and turned into automated checks; no specification text is reproduced verbatim.  No endorsement by the Agent Skills project is implied.

### Microsoft Copilot Cowork built-in skill "skills" (scoring, validation and security-scan scripts)
- Source: the built-in Copilot Cowork skill named `skills`, which holds `score_skill.py`, `validate_skill.py` and `security_scan.py` (checked in Cowork on 16 December 2026).  No skill named skill-qc-review exists in Cowork.
- Author and license: none found.  The skill folder has no README, NOTICE or LICENSE file, the frontmatter has no author, license or version field, and the three scripts have no copyright or license header.  Microsoft documentation found says nothing about reusing built-in skills.  Other built-in skills (docx, pptx, xlsx, pdf) carry their own `LICENSE.txt` (Apache-2.0 for docx); nothing found says those cover this skill, so it is treated as Microsoft material with all rights reserved.
- Use here: none of its text or code is included.  The four rubric dimensions, the 100-point scale, the risk tiers, launch floors and risky-scope categories were first modeled on how those tools behave and on their documented criteria.  This package's scripts are independent implementations, and version 1.6.0 changed the scoring.  Matching Microsoft's scores is not a goal of this package.  Cowork would not output the Microsoft scripts, so on 16 December 2026 an overlap check was run inside Cowork against this package (version 1.6.1) instead, reporting numbers only: across 11 file pairs, 0 to 1.0 percent of my lines of 30 or more characters matched exactly and no run of identical lines was longer than 3.  Two exact line matches and one long identical character run were in a table of risk words, which was rewritten in version 1.6.2.  The check was rerun on version 1.6.3: no line of 30 or more characters matched in any pair, the longest identical character run was 77, and the 28 remaining shared string literals (rubric dimension names, report keys, finding labels, specification key names) were reviewed, with the pattern strings among them reworded in version 1.6.4.  The check is not a legal opinion.
- "Microsoft", "Copilot" and "Cowork" are trademarks of Microsoft Corporation.  No endorsement by Microsoft is implied.

### PyYAML (optional, not bundled)
- Source: https://github.com/yaml/pyyaml
- Copyright: Kirill Simonov and the PyYAML contributors.
- License: MIT License.
- Use here: imported at run time when installed, to parse frontmatter.  Not distributed with this package.

### Bandit (optional, not bundled)
- Source: https://github.com/PyCQA/bandit
- Copyright: the Bandit contributors (originally the OpenStack Security Project, now PyCQA).
- License: Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0
- Use here: run as an external program when installed, to scan bundled Python.  Not distributed with this package, and no Bandit code is included.

### Ideas consulted for version 1.5.0 (no code or text copied)
- Claude Code skills documentation (https://code.claude.com/docs/en/skills): the list of 14 extension frontmatter fields in `skill_check.py`, a factual list retrieved 15 December 2026.
- Agent Skills reference validator (`skills-ref`) and its Rust port `skref`: the name rule (NFKC, Unicode letters and digits).
- `skillcheck`, `skillscore`, NVIDIA SkillSpector, Anthropic skill-creator and the agentskills.io description-testing guide: the ideas behind the coverage, link, trigger-protocol and read-gate changes.  All code here is an independent implementation.

### Ideas consulted for version 1.6.0 (no code or text copied)
- agentskills.io specification and description-testing guide, and Anthropic's skill-creator scripts: the query, run-count, threshold and split figures cited in `references/behavioral.md`.
- `skillscore` (calibration against the Anthropic `count_tokens` API) and Cisco's skill scanner: the ideas behind the content-versus-template split, the Unicode and encoded-payload checks and the scanner-coverage caveat.  Matching their scores is not a goal of this package.
- Claude Code, Codex and Gemini CLI skill documentation and loader source, the MCP specification, and the Anthropic and OpenAI tool-definition documentation: the per-host figures in `references/criteria.md` ("Host facts"), retrieved 15 and 16 December 2026.
- arXiv 2604.22891 (judge self-preference varies by model): the same-model caution in `references/behavioral.md`.
All code here is an independent implementation.

### Ideas consulted for versions 1.7.0 and 1.7.1 (no code or text copied)
- Agent Skills specification and best-practices pages (agentskills.io) and Anthropic's Agent Skills documentation: size guidance, progressive disclosure, scripts run without being read.  Claude Code documentation: what is re-attached after context compaction.
- SkillReducer (arXiv 2603.29919, a preprint): the idea of keeping core rules in the body and moving examples and background to files, with a check that rules survive.  No code or text used.
- Signal or Noise (arXiv 2608.23067), a progressive-disclosure study (arXiv 2607.17598) and Lost in the Middle (TACL 2024): read for risks of long skills and of nested references.  Vendor blogs were treated as weak evidence.

## Disclaimer
This notice records sources and licenses as found on 15 December 2026.  It is not legal advice.
