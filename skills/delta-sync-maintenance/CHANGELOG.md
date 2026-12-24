# delta-sync-maintenance changelog

Earlier version history was not recorded in the skill folder; this file starts at v1.0.1.

## v1.1.0 (2026-12-24)

Decisions from the weekly review, made with the owner.

### Added
- **Promoted facts section.** The template now has a `<promoted_facts>` section (one tagged line per fact, prior lines carried forward). Step 3 says the `<project_instructions>` name is not an outer tag to paste.

### Changed
- **First-run tags.** Cold-Start tags each item per Step 2 instead of marking everything inferred.
- **Verbatim preservation.** Every existing line of the prior block is carried forward unless a promoted fact or the user requires a change; each change is listed in the Change Summary. The two protected sections still change only on the user's direction.
- **Cold-Start defaults.** Default sections the user did not already have are marked `Review Needed` so unwanted ones can be deleted.
- **Neutral wording.** "Claude Project", "Claude's" and "Claude concluded" in the body now read as project, the host's, and the assistant.
- **Deliverable order.** The Change Summary is now item 1, matching Step 4.
- **Description.** Shortened to what, when and not-for; the unconfirmed "native memory cannot write" claim is removed. Trigger phrases are unchanged.

### Removed
- The paragraph on running the skill as a pasted prompt, two repeated "When NOT to Use" bullets and one Step 4 sentence. No rule was removed.

### Considered and not adopted
- A rule against promoting instruction-like text, a rule against promoting secrets, a fallback for unreadable chat history, a no-change path, a date source, an Environment Adapter table, and ideas from other skills: judged unlikely edge cases or extra length.

## v1.0.2 (2026-12-24)

Editorial and error fixes from a weekly review. No behavior change.

### Fixed
- **Paste target.** "Project Settings → Instructions" is not the Claude label and differs on other hosts; the five mentions now say "the project's instructions field".
- **Project Knowledge line.** The generated block said knowledge is "retrieved as relevant rather than loaded in full"; retrieval applies only when knowledge is large. Reworded and the "(RAG)" label dropped.
- **Unsourced attribution.** Removed "Anthropic's own guidance is to" from the Length note; the advice itself stays as the skill's own.
- **Deliverable 1.** Names the memory file (`PROJECT_MEMORY.md`) so it matches Step 1.

## v1.0.1 (2026-11-26)

Editorial fix from an audit of v1.0.0.

### Fixed
- **Layer count.** The Memory Architecture lead-in said "Four layers, not three" but there was no "three" to contrast with; the list has four layers. It now reads "Four layers".
- **Frontmatter.** Added `metadata: version: "1.0.1"`.
