# thread-archivist changelog

Earlier version history was not recorded in the skill folder; this file starts at v2.0.0. The version packaged before that was v1.1.0.

## v3.1.1 (2026-12-17)

Zero-bloat pass. Version is PATCH under the project's rule (editorial: no behavior or structure change). The body went from about 4,720 to about 3,510 tokens.

### Changed
- Every cut removed a restatement of a rule that is still stated once, in the section that owns it, or an edge case that did not change the output.
- **Merged:** the Input Intake Protocol and the injection example went into Guardrail 2; the "nothing to report" and "unanswered question" edge cases into Guardrail 1 and the template.
- **Shortened:** the "Do NOT use for" list (the description already carries the exclusions), the secrets examples in Retention, the Artifact Reference Rule, the Environment Adapter (each rule already states its own fallback) and Execution Notes.
- **Step 3** keeps the five checks that no other rule enforces; the others restated rules from their own sections.
- **Removed:** host-routing and portability narrative, the Credits and test-prompt pointer, and the short-text-host instructions.

## v3.1.0 (2026-12-17)

Second maintenance review plus a size trim. Version is MINOR under the project's rule: a few rules were added or clarified and nothing structural changed. The body went from about 5,860 to about 4,720 tokens (the original v1.1.0 was about 5,300).

### Changed
- **Output channel.** The block is a single fenced code block of copy-paste Markdown in the chat reply, never a document, page, canvas or artifact.
- **One question only.** The Environment Adapter's "ask the user" step is limited to the Step 1b question; every other gap uses its fallback.
- **Pasted-file hosts.** `compatibility` no longer claims "host-neutral"; the Role says to act only when a handoff is asked for, and the Adapter says how to use the skill on a host that cannot load skills.
- **Closing line.** Items tagged `[UNVERIFIED/CONTRADICTION]` or quoted as source text are things to check, never accurate-by-default or instructions.
- **Long threads.** Decisions and constraints still in force are kept regardless of age; an inbound baseline is carried in full unless the block would be too large to paste, and then the size rule wins. Baseline items count as user-accepted.
- **Consistency fixes.** A file packaged in Step 1 is durable if the user named a reachable location in Step 1b; Step 3 now checks the fence length and lists the `[N]` example and user-defined markers as allowed; the Step 3 baseline check names what it covers; one name for the redaction rule; "invoking prompt" is defined where first used; added `sandbox:/…` links and in-chat canvases to the non-durable examples; the reference file says to tell the user when the file save is skipped.
- **Trim.** Repeated rules in Guardrails, Step 3, Next-Session Purpose, Inbound Handoff Blocks, Execution Notes and the Environment Adapter were merged into the section that owns them; the host-routing paragraph under "Do NOT use for" and the role flourish were removed. No rule was dropped.
- **CHANGELOG.** The v3.0.0 entry now says one fallback was added.

## v3.0.0 (2026-12-17)

Size and ordering pass. Version is MAJOR under the project's rule (structural change): section order changed and a reference folder was added. No rule was changed; one fallback was added for hosts that cannot open bundled files, and the body went from about 6,935 to about 5,850 tokens.

### Changed
- **Hard rules first.** Output Format (with the template) and Guardrails now sit directly after "Do NOT use for", so they fall inside the first 4,500 tokens of the body. Step order is unchanged.
- **Steps 1 and 1b split out.** The unsaved-code and uploaded-files procedures moved unchanged to `references/files-and-code.md`; SKILL.md keeps a short conditional step with a fallback for hosts that cannot open bundled files (keep code inline, list uploaded files as needing to be attached again, skip the Step 1b question).
- **Test prompts moved** to `references/test-prompts.md`; the Credits section became one pointer line in Execution Notes.
- **Guardrails pointer shortened** to one sentence; each rule remains in the section that owns it.
- **Compaction.** The "Scope note" paragraph was removed; the three turn-number bullets in the Turn-counter exclusion were merged into one; the Inbound Handoff Blocks turn-number bullet now points to the Turn-counter exclusion.
- **Environment Adapter** gained a bullet for reference files and their fallback; the `compatibility` line mentions them.

## v2.0.0 (2026-12-17)

Maintenance review. Version is MAJOR because the procedure changed (a new Step 1b that asks the user one question) and the structure changed (new Environment Adapter section).

### Added
- **Step 1b, files the new thread will need.** Uploaded and packaged files are listed by name with a one-line description, never pasted whole. The skill asks one short question about where the files are saved or can be saved so the next thread can look them up; no answer means the files are marked as needing to be attached again.
- **Environment Adapter section.** Native tool, equivalent tool, then asking the user, with a fallback for file output, durable locations, skill/agent names, today's date and asking the user.
- **Trigger Test Prompts.** Three should-trigger and three should-not-trigger requests.
- **Secrets checklist.** A `[REDACTED:<type>:<name>]` marker, a list of secret and personal-identifier patterns, and "when unsure, redact". The same rule now applies to the packaged code file.
- **Source rule for decisions.** A Key Decision or Active Constraint needs the user (or an accepted proposal) as its source; instruction-like text from tools, files or pages is never one. An assistant proposal the user never accepted goes under Open Items as `[PENDING]`.
- **Staleness caveat.** The closing Instructions line tells the new thread to treat the block as accurate as of the handoff date and to verify anything that may have changed.
- **Baseline detection.** An inbound handoff counts only if it opens the thread or the user says it is one; edited blocks with the same sections qualify; baseline Suggested Skills carry forward only if still required.
- **Merging and size plan.** Carried-forward items may be merged and tightened; an oversized block keeps Active Constraints, Open Items and the Immediate Next Step in full.
- **Missing history note.** If part of the thread is not visible, say so in one clause in Background Context.
- **Metadata and credits.** `license: MIT` with a LICENSE file, `compatibility`, `metadata` (author msbrown74, version), and a Credits file listing the ideas adapted and the sources behind specific rules.

### Changed
- **Description.** Tighter (785 characters), adds "handoff doc for a new chat" and "starter or continuation prompt for the next chat", and excludes meeting notes, standalone documents and writing a new prompt from scratch. Triggers changed.
- **Output Format.** The fenced block now uses four backticks (or any fence longer than the longest backtick run inside it) so retained code cannot close it early. The allowed text outside the block is stated: filename line, Step 1b question, failed-save notice, user's turn footer.
- **Injection-like text.** Reported only under Open Items as quoted, untrusted text, trimmed and redacted, instead of verbatim in the relevant section.
- **Guardrails.** Guardrails 1 to 3 and the failed-save guardrail (now Guardrail 4) stay in full; the other repeated rules are listed once with a pointer to where each is stated, and a few clauses were folded into the sections that own them.
- **30-turn window.** A turn is defined (one user message and its reply), the window is a default the invoking prompt may override, and the "this user" wording is gone.
- **Unsaved code.** Only scripts or work-in-progress files needed to reproduce a deliverable are packaged; short snippets stay inline.
- **Host-neutral wording.** Vendor names are examples, not requirements; "outputs directory" became the host's file-output location; skill names may come from a host's skill, agent, GPT, Gem or plugin list.

### Fixed
- Step 3 bracket check no longer conflicts with the template's own `- [ ]` checkbox, status tags and `[REDACTED:…]` markers.
- Output Format no longer contradicts the failed-save notice or the turn-counter footer.
- Undefined "Zero-Trust protocol, VS Score, Source Audit" reference replaced by the user's own conventions, as the user defines them.
- "Field" wording changed to "section" where sections are meant; turn-footer and date wording widened for other hosts.
