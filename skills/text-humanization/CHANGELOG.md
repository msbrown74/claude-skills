# text-humanization changelog

Earlier version history of SKILL.md was not recorded in the skill folder; this file starts at v1.0.2. The credits file has its own changelog.

## v1.1.2 (2026-12-17)

### Fixed
- Review notes now show the credits edits as applied and no longer say the credits file is unchanged or the changelog entry is a draft.

## v1.1.1 (2026-12-17)

### Changed
- Credits file updated to v1.2.2 (source accessed dates and the Aboudjem/humanizer-skill reviewed commit); see its own changelog. SKILL.md text is unchanged.

## v1.1.0 (2026-12-15)

Updates from the 2026-12-08 source freshness check of Wikipedia's "Signs of AI writing" page.

### Changed
- **Em dashes (channels 7 and 14).** The page now lists em-dash overuse as a historical sign and says newer models avoid em dashes. For drafts that came from Claude, the rule now keeps em-dash use near human baseline instead of suppressing it below baseline. Channel 7 adds that prose made only of commas and periods is also a tell.
- **Older-model tells (channels 5 and 10).** Section-ending restatements and promotional puffery are marked as mostly older-model tells. They are still removed at Standard and Full, and at Light only when clearly formulaic.
- **Transitions (channel 9).** A transition word used once or twice is not a tell by itself; only repeated or stacked sentence-initial transitions are fixed.

### Added
- **Corrective framings (channel 13).** Boilerplate disclaimers of newer chatbots are now residue: treating a claim as speculative or symbolic rather than definitive, "the available information does not establish...," and an unprompted "should not be confused with..." disambiguation. A real, sourced caveat stays.
- Version metadata is now 1.1.0.

## v1.0.2 (2026-11-26)

Editorial fixes from an audit of v1.0.1.

### Fixed
- **Dash examples.** The punctuation rule says to use en dashes, not hyphens, for ranges and scores, but its own examples "(1990-2000, 3-2)" used hyphens. They now use en dashes. The "(3-5 words)" sentence-length example now uses an en dash too.
- **Frontmatter.** Added `metadata: version: "1.0.2"`.
