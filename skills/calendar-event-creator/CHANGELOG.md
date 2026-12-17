# calendar-event-creator changelog

From v2.0.0 the personal profile is a separate file and this folder holds no personal data. Earlier version history was not recorded; this file starts at v1.0.0.

## v2.0.1 (2026-12-17)

PATCH (editorial).

### Fixed
- Three example values in Core (a flight time pair and a trip date range) are now neutral sample values.
- Changelog wording no longer refers to the owner's folders or private-file list.

## v2.0.0 (2026-12-17)

MAJOR (procedural change).

### Changed
- The personal style profile moved out of SKILL.md into a separate file. It is found from an attached file or the host's user memory, and never read from or written to this folder.
- First Run Setup now ends by printing the profile as a block and trying to save it to the host's user memory. If that fails, the user saves the block wherever the host allows.
- Updating and Packaging no longer talks about markers or merging; the folder can be shared as is after a personal-data search.
- The Claude adapter reads and saves the profile in user memory (`/topics/calendar-style.md`) and no longer uses the skill-save card.

### Added
- `references/profile-template.md`: the profile format (schema 1), an empty profile, and a filled outline.
- A "Finding the Profile" section.

### Removed
- The PERSONAL-PROFILE block and its markers.

## v1.0.0 (2026-11-26)

### Fixed
- **Vendor name in Core.** The Core Location rule gave a vendor example for virtual meetings ("Microsoft Teams Meeting"), but "How This Skill Is Organized" and the Update rules say Core contains no vendor names. The example is removed: virtual locations now use the platform name as the source states it.

### Not changed
- Frontmatter has no `metadata: version`; the version lives in this changelog and the zip name.
