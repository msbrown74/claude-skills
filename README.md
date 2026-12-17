# Claude Skills

A place to store and sync the skills I use in Claude, Claude Code, and the Claude desktop app. They can be adapted for other AI tools.

Each one is a custom [Agent Skill](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview): a folder with a `SKILL.md` file that tells Claude how to handle one kind of task. Use them as they are, or adapt them to your own workflow.

## Skills

| Skill | What it does | Try saying |
|---|---|---|
| [`calendar-event-creator`](skills/calendar-event-creator/SKILL.md) | Turns messy inputs (screenshots, emails, itineraries, confirmations) into correct calendar events: full verbatim details, location-derived time zones, and a read-back check. Your personal style profile is kept outside the skill, in your own memory or a file. | "add this to my calendar" |
| [`delta-sync-maintenance`](skills/delta-sync-maintenance/SKILL.md) | Reviews recent chats in a Claude Project and turns the confirmed facts into a refreshed Project Instructions block. | "run delta-sync" |
| [`memory-dream`](skills/memory-dream/SKILL.md) | Audits Claude's persistent memory for contradictions, stale or duplicate facts, and bloat, then proposes a cleanup plan and applies only what you approve. Scheduled runs are report-only. | "clean up my memory" |
| [`no-bs-buyers-guide`](skills/no-bs-buyers-guide/SKILL.md) | Investigates a durable product like evidence in a durability case file: owner-sentiment forensics, clone and certification checks, recall search, and a scored pick or an e-waste call. Reports what it checked and what it could not. | "what's the most durable robot vacuum?" |
| [`prompt-maestro`](skills/prompt-maestro/SKILL.md) | Writes, fixes, and adapts prompts for a specific AI tool (LLMs, coding agents, image, video, voice, and workflow tools). Based on prompt-master by nidhinjs, MIT. | "write a prompt for Midjourney" |
| [`qc-sweep`](skills/qc-sweep/SKILL.md) | Runs a 12-step quality-control review of an existing document and returns a tabulated fix menu ranked Critical, Major, or Minor. Also checks cross-references, numbering, and defined terms. | "run a QC sweep on this document" |
| [`qc-sweep-xlsx`](skills/qc-sweep-xlsx/SKILL.md) | Runs the same style of 12-step review on a spreadsheet or workbook, covering formulas, hidden content, links, and data integrity. | "run a QC sweep on this workbook" |
| [`reverse-outlining-documents`](skills/reverse-outlining-documents/SKILL.md) | Extracts the heading hierarchy of an existing document into a read-only outline with structural notes. | "reverse outline this" |
| [`skill-qc-review`](skills/skill-qc-review/SKILL.md) | Reviews an existing agent skill and returns one copy-paste QC report: spec check, 0-100 rubric, security, behavioral tests, trigger conflicts, and a fix for each finding. | "QC my skill" |
| [`spotify-playlist-builder`](skills/spotify-playlist-builder/SKILL.md) | Builds a private Spotify playlist in order, with an original cover and a short description, by mirroring a published track list or generating one from a mood, theme, or seed songs. Drives the Spotify web player in your signed-in browser. | "build this playlist on Spotify" |
| [`spreadsheet-onboarding`](skills/spreadsheet-onboarding/SKILL.md) | Surveys a spreadsheet in read-only mode before any edit: sheets, structures, references, rules, context, and a history log, ending in a READY or BLOCKED status. | "onboard this workbook" |
| [`text-humanization`](skills/text-humanization/SKILL.md) | Rewrites AI-drafted or stilted text so it reads as natural, human-written prose. | "humanize this draft" |
| [`thread-archivist`](skills/thread-archivist/SKILL.md) | Packages a conversation into one copy-paste block (background, decisions, open items, next step) for continuing in a new chat. | "archive this thread" |
| [`truth-seeking-panel`](skills/truth-seeking-panel/SKILL.md) | Stress-tests a claim or decision with a panel of fictional expert personas, cross-examination, and a scored resilience report. Offers an optional self-managed mode on request. | "run the truth-seeking panel on this" |
| [`visual-variations`](skills/visual-variations/SKILL.md) | Turns an image idea into six distinct interpretations on one rough contact sheet, then renders the one you pick. | "give me image options" |

## Install

**Claude Code plugin (all fifteen skills at once)**

This repository is also a Claude Code plugin marketplace. In Claude Code on your computer (terminal, desktop app, or VS Code), run:

```
/plugin marketplace add msbrown74/claude-skills
/plugin install core-skills@msbrown74-skills
```

On Claude Code 2.1.275 or later, one command does both:

```
/plugin install core-skills --marketplace msbrown74/claude-skills
```

The skills then appear as `/core-skills:<skill-name>`, for example `/core-skills:text-humanization`.

This plugin has no version number, so every new commit counts as an update. Auto-update is off by default for third-party marketplaces. To turn it on, run `/plugin`, open the **Marketplaces** tab, select `msbrown74-skills`, and choose **Enable auto-update**. To update by hand, run `/plugin marketplace update msbrown74-skills`.

Installing the plugin adds roughly 2,000 tokens of skill descriptions to every session (a Claude Code estimate). If you only need a few skills, use one of the options below instead.

**Claude (web or desktop app), one skill at a time**

1. Download the zip for the skill you want from the [`zips`](zips/) folder.
2. In Claude, open **Customize → Skills**, click **+**, choose **Create skill**, then **Upload a skill**, and select the zip.
3. To update a skill, upload the newer zip.

**Claude Code, one skill at a time**

Copy the skill's folder from [`skills`](skills/) into `~/.claude/skills/` (all projects) or `.claude/skills/` (one project).

Custom skills are managed separately in each place Claude runs them, so install a skill everywhere you plan to use it.

## Repository layout

```
.claude-plugin/                          Plugin and marketplace catalog for Claude Code
skills/<skill-name>/SKILL.md             Source for each skill (a skill folder can also hold references and a LICENSE)
zips/Skill - <skill-name> (vX.Y.Z).zip   Upload-ready package for each skill
```

## Versions

Zip file names carry a version number (`vMAJOR.MINOR.PATCH`), which follows this repository's own convention:

- **MAJOR**: structural, procedural, or technical changes to how the skill works
- **MINOR**: substantive content changes
- **PATCH**: editorial, formatting, or error fixes

## Use with care

Skills steer an AI model, and the model can still make mistakes. Check the output before you rely on it, especially for professional, technical, or high-stakes work.

## License

Released under the [MIT License](LICENSE).

## Feedback

Questions, bug reports, and suggestions are welcome through GitHub Issues.
