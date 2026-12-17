# Shortening guide (step 5)

Read only when `slim_plan.py` prints `judgment:`.

## Standard
Same results with fewer tokens.  There is no right size: 5 tokens that give the results of 20 are the efficient 5, and 20 tokens that lose results when one is cut are the efficient 20.  For each candidate ask: does taking it change what a real run does, costs or risks?  If not, take it.  If so, leave it.  A reword that keeps the meaning, a tidy-up, or a rule for a case that has not happened is not a finding.

## Never move out of SKILL.md
Triggers and exclusions; safety, no-edit and confirmation rules; the output-format skeleton; failure handling; step order; gotchas; pointers; any definition a hard rule depends on.

## Eligible when needed on few runs
Sections headed optional, advanced, example or template; changelog and credits; a run of deterministic steps (count, compare, sort, validate) as a script, which needs a shell.  Repeated sentences and a preamble with no instruction are compaction, not relocation.

## Validate before accepting
1. `python3 scripts/slim_plan.py ORIGINAL --check SLIMMED`: every hard-rule sentence is kept, reworded, moved to a file or lost.  Read both sides of each reworded one; a moved one needs a pointer in SKILL.md; a lost one is not accepted.
2. Where behavior could differ (a relocated block, a rewritten step), run one case per named model with and without the change (`references/behavioral.md`) and accept only if the results match.  How often a model opens a referenced file is unmeasured, so relocation is never accepted on reading alone.

## No candidate
Over the specification's 5,000 tokens or 500 lines with no candidate is not a defect if every token earns its place.  Look only for a mode or task section needed on few runs.
