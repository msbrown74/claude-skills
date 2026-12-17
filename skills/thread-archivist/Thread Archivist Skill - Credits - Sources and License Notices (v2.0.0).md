# Thread Archivist Skill - Credits - Sources and License Notices (v2.0.0)

Author: msbrown74. License: MIT (see LICENSE).

Scope: the additions made in v2.0.0. Ideas below were paraphrased in new wording; no text was copied from the sources. The text that predates v2.0.0 was not compared line by line against other skills [UNVERIFIED].

## Ideas adapted

| Idea in this skill | Source | License | Use |
|---|---|---|---|
| Staleness caveat in the closing Instructions line (treat the block as accurate as of the handoff date; verify what may have changed) | "handoff" skill by Matt Pocock, https://github.com/mattpocock/skills (skills/productivity/handoff/SKILL.md), retrieved 2026-12-11 (stored copy) | MIT, Copyright (c) 2026 Matt Pocock | Idea only, reworded |
| Only decisions the user made or accepted are Key Decisions; unconfirmed assistant proposals stay open (separate fact from interpretation) | "context-continuity" skill by leegonzales, https://skills.sh/leegonzales/aiskills/context-continuity, retrieved 2026-12-16 (introduction only) | No license found [UNVERIFIED] | General principle, own wording; credited as inspiration |
| Lineage of the handoff block (suggested skills, next-session purpose, reference instead of restating, redaction of secrets) | Same Matt Pocock "handoff" skill | MIT | Courtesy credit; ideas are common to several handoff skills |

## Sources behind specific rules

| Rule | Source |
|---|---|
| Fence longer than any fence inside it | CommonMark 0.31.2, fenced code blocks, https://spec.commonmark.org/0.31.2/ |
| Quoted instruction-like text is labeled untrusted | OWASP GenAI, LLM01 Prompt Injection, https://genai.owasp.org/llmrisk/llm01-prompt-injection/ ; Greshake et al., https://arxiv.org/abs/2302.12173 |
| Redaction marker and secret patterns | OWASP GenAI, LLM02 Sensitive Information Disclosure, https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/ ; GitHub supported secret scanning patterns, https://docs.github.com/en/code-security/reference/secret-security/supported-secret-scanning-patterns ; gitleaks (MIT), https://github.com/gitleaks/gitleaks |
| Frontmatter fields (license, compatibility, metadata) | Agent Skills specification, https://agentskills.io/specification |
| Keep decisions and open items, condense the rest when a block is too large | Anthropic engineering, Effective context engineering for AI agents, https://anthropic.com/engineering/effective-context-engineering-for-ai-agents |

## License note

Ideas and procedures are not protected by copyright (17 U.S.C. 102(b)). The MIT notice is required only for copies or substantial portions of the licensed text.
