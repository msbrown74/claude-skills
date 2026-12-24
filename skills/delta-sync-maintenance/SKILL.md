---
name: "delta-sync-maintenance"
metadata:
  version: "1.1.0"
description: "Audits a project's chats since the last sync, extracts new decisions, preferences and constraints as a provenance-tagged changelog, and drafts refreshed project instructions that promote user-confirmed facts, for the user to paste. Use when the user says \"run delta-sync\", \"refresh project instructions\", \"sync project memory\", \"catch up my project's instructions\", or \"update project memory from recent chats\". Not for one-off memory capture or single-chat recaps."
---

# Delta-Sync Maintenance & Instruction Bootstrapper

## Purpose

Maintains a project's **Custom Instructions** by periodically auditing recent chat activity, extracting new facts, and producing (1) a categorized changelog and (2) a refreshed, production-ready `<project_instructions>` block the user pastes into the project's instructions field.

This is not a substitute for the host's built-in per-project memory, which already runs automatically and needs no manual trigger. Native memory captures and surfaces context on its own; it does not write to the Custom Instructions layer. This skill's job is narrower and complementary: **deliberately promoting specific, user-confirmed facts into the standing instructions every conversation in the project loads.** If nothing needs to be promoted to that layer, don't run this — native memory already has it covered.

## When NOT to Use

- **Updating instructions outside a project** (e.g. a standalone chat, a different platform's custom-instructions field) — this skill's output format assumes the `<project_instructions>` structure and the project-instructions paste target described below.

## Step 1 — Context & Historical Audit

1. Check the current Project Instructions (or `PROJECT_MEMORY.md` if attached) for a `<!-- Last synced: [date] -->` marker.
   - If present: audit only sessions since that date.
   - If absent: this is a **Cold-Start** — audit the last 3–5 sessions or 7 days, whichever is available, and tag each item per Step 2.
2. Review the in-scope chat history and any attached Project Knowledge files.
3. Identify candidate facts: architectural/technical choices, user preferences, operational rules, or constraints.

## Step 2 — Extract Memory Deltas

Produce `PROJECT_MEMORY_UPDATE.md` with entries tagged:

- `[DECISION]` — finalized technical, design, or strategic choice
- `[PREFERENCE]` — user style, formatting, or interaction preference
- `[CONSTRAINT]` — environment limit, budget bound, or strict negative rule

**Provenance tag — required on every entry, not just Cold-Start:**
- `[CONFIRMED]` — the user explicitly stated or agreed to this
- `[INFERRED]` — the assistant concluded this from context; the user didn't explicitly confirm it

If no new facts were introduced: output `"No new project memory deltas identified."`

## Step 3 — Synthesize / Refresh Project Instructions

Construct the complete block below. `<project_instructions>` names the block; it is not an outer tag, so don't paste one:

```xml
<role>
Domain persona, technical authority level, analytical stance.
</role>

<context>
Project scope, core technology/subject matter, operational environment.
</context>

<promoted_facts>
One line per fact: [DECISION|PREFERENCE|CONSTRAINT][CONFIRMED|INFERRED] fact. Carry prior lines forward unchanged.
</promoted_facts>

<memory_architecture>
Four layers — the platform already provides two of these automatically:
1. Active Session Context: current chat (highest immediate priority).
2. Native Memory (automatic): the host's built-in per-project memory. Runs on its own; this skill does not duplicate it.
3. Project Knowledge: attached files, loaded into context, or retrieved as relevant when the knowledge is large.
4. Custom Instructions (this block): the only layer this skill writes to — durable facts deliberately promoted here.
</memory_architecture>

<clarification_protocol>
When user input is ambiguous, incomplete, or presents >2 valid implementation paths:
- Don't guess or proceed on unverified assumptions.
- Present: (1) a one-sentence statement of what parameter is needed, (2) a bulleted 3-4 option list, (3) an "Other / Custom" option.
</clarification_protocol>

<operating_rules>
- Check Active Session Context, Project Knowledge, and this block, in that order, before answering.
- If critical parameters are missing, trigger <clarification_protocol>.
- Cite specific attached filenames when drawing from Project Knowledge.
</operating_rules>

<output_formatting>
- Lead directly with substance; omit conversational openings.
- Use Markdown tables for multi-variable comparisons.
- Use bullet points for sequential steps or itemized criteria.
</output_formatting>

<negative_constraints>
- DO NOT repeat or rephrase the user's prompt prior to answering.
- DO NOT invent project parameters not supported by attached files, active chat, or a [CONFIRMED] memory entry.
- DO NOT auto-generate large prose setups; jump straight into structured output.
</negative_constraints>

<!-- Last synced: [today's date] -->
```

**Length:** keep this block as concise as completeness allows. Keep Project Instructions focused and reserve task-specific detail for the chat itself; treat any specific token target you set as your own working heuristic, not a documented platform limit.

**Cold-Start:** mark each default section the user didn't already have with `<!-- Bootstrapped: Review Needed -->`, so they can delete what they don't want.

## Step 4 — Change Summary

Before presenting deliverables, produce a short plain-language changelog: what was added, changed, or removed vs. the prior version, plus explicit confirmation that `<negative_constraints>` and `<clarification_protocol>` are unchanged (or a note on what changed and why, if the user directed it).

## Guardrails

- **No fabrication.** Never invent a fact that isn't traceable to an actual chat message or attached Project Knowledge file — if evidence is thin, mark it `[INFERRED]` rather than presenting it as settled.
- **No silent provenance upgrades.** Don't upgrade an `[INFERRED]` item to `[CONFIRMED]` on a later run just because it appeared in the prior instructions — re-verify against the actual transcript, or leave it `[INFERRED]`.
- **Verbatim preservation.** Reproduce every existing line of the prior block **verbatim** unless a promoted fact or an explicit user direction requires a change, and list each change in the Step 4 Change Summary. Compare against the prior version before finalizing — don't just intend to preserve them. `<negative_constraints>` and `<clarification_protocol>` change only on explicit user direction.
- **Review before adoption.** Always surface the Step 4 Change Summary before the user pastes the refreshed block into the project's instructions field — never present the instructions block as a fait accompli.

## Output Deliverables (three separate copy-paste blocks)

1. **Change Summary** — for the user's own review before pasting Deliverable 3 in; not part of the project file.
2. **`PROJECT_MEMORY_UPDATE.md`** — append to the attached memory file (`PROJECT_MEMORY.md`).
3. **Refreshed `<project_instructions>`** — paste into the project's instructions field.