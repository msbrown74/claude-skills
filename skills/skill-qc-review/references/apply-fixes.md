# Apply on request (step 10, full procedure)

Read this file only when the user explicitly asks to apply fixes after a report has been shown.

1. Identify the picks.  The user names fixes by ID ("apply C1 and M3", "apply all Critical", "apply M1 to M4").  If the pick is ambiguous ("apply the important ones"), ask one question with the question tool, with 2 to 4 choices, and apply nothing until it is answered.
2. Copy the skill to a scratch folder.  Never touch the original.
3. Apply only the named fixes, using the exact text from the report.  Where a fix only names a section, draw its content from the skill's own rules and say so in the change log.
4. Bump the version: patch when only minor (n) fixes were applied, minor otherwise; set `metadata.version: "1.0.0"` when the skill has none.  Update `metadata.date`.  If the skill has a changelog, add an entry listing the applied fix IDs.
5. Rerun step 2 on the copy.  A name_matches_folder WARN on a scratch copy is expected; ignore it.
6. Reply in copy-paste markdown only, in one four-backtick block: a change log (fix IDs applied, fix IDs not applied, old and new score per dimension), then each changed file in full in its own fenced block headed by its path.
7. Remove the scratch copy.  Saving or installing the files is the user's step.  Only if the user explicitly instructs a save, overwrite or install, confirm the exact target with the question tool, then make that one change and nothing else.
