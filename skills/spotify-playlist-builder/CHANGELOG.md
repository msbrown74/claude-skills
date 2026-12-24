# spotify-playlist-builder changelog

Earlier version history was not recorded in the skill folder; this file starts at v8.0.0. The version packaged before that was v7.0.0.

## v8.2.0 (2026-12-24)

Version is MINOR under the project's rule (substantive content). Tested on four sample renders (band, shadow, a long title, no title); readable at 60 px; not run in a full live playlist build.

### Added
- **Title on two cover options.** Options B and E carry the playlist's title, drawn in code (B on a dark strip, E with a shadow). The title is the part after the source prefix, or the whole name when it is 24 characters or fewer. `scripts/cover_art.py` (v1.2.0) gained `--title` and `--text-style band|shadow` and an `add_title` function for other renders.
- **Rename.** If the cover carries the old title, the skill asks whether to make a new cover.

### Changed
- The hard rule on cover text now allows the playlist's own title on B and E.

## v8.1.0 (2026-12-17)

Version is MINOR under the project's rule (substantive content). Not re-tested live.

### Changed
- **Self-managed replacements.** Mirror uses only the ladder's same-recording or same-performers options; Generate may use a same-intent replacement; every substitution is reported; the run stops if a row is still unresolved.
- **Missing first-broadcast date.** A source with an id but no date is written `[Label] [id] (date unverified)`, and the date check accepts it.
- **Site limits.** The run stays on open.spotify.com and the track-list sites the task needs, and asks before going elsewhere.
- **Click-only browsers.** A browser tool without page JavaScript builds one track at a time by clicking and reading, or hands back.
- **Cover question.** Choices are written in plain words a 12-year-old could follow.
- **Wording.** The description says "after asking them first" and is shorter; a spelled-out rename counts as confirmation for playlists not built by the skill; the 200 KB cap is stated as 200,000 bytes; the cover quality ladder is the same in every file; session-specific examples were made generic; the sample CSV row and sample report were removed; the file list names this changelog.

## v8.0.0 (2026-12-17)

Version is MAJOR under the project's rule (procedural change): Mirror mode now asks a new question at step 4 and the Revisiting section gained a rename procedure. Checked in a full live Mirror run on 2026-12-17 (a 37-track playlist from two Echoes programs, built private, in order, with a cover and description, verified after reload) and in three live renames.

### Added
- **Name prefix (Mirror).** Step 4 asks how the playlist name should start so it shows its source: `Source: Title`, `Source - Title`, a short code and a hyphen (for example `HOS - `), or the title alone. Default if unanswered or Self-managed: `Source: Title`. Generate mode skips it. The Metadata name rule and the Self-managed defaults list point to it.
- **Renaming an existing playlist.** The Revisiting section now covers renames and adding a source prefix: work out the source from the playlist's own description (never the title alone), change only the name, Save once, read the new name back from the tab title and sidebar. A rename the user spells out counts as the confirmation; an unclear source is asked first. The skill description now lists "rename" as a trigger.
- **Cover tweaks.** A change to the chosen cover (a darker background, a number of shapes) is applied exactly, with shapes counted in code, and shown before the upload. Echoing a number in the title with a shape count is offered, never forced (`references/cover-pipeline.md`).
- **JPEG size ladder.** A cover over 200,000 bytes is re-saved at quality 86, 84, 82, 80 before the design is changed.
- **Line-art notes.** Thin strokes (about half the spacing), a near-black background, and a modest shape count at 60 px; a code-drawn six-option sheet (Pillow and numpy) as the fallback when no image tool exists.

### Changed
- **`references/web-player-ui.md` (v1.3.0).** Find the cover file input with `find` first and expose it only if none is found; the Edit details name and description fields are found by ref and the name is checked in a screenshot before Save; click by ref, not coordinates, when a menu may have closed; the library's sort setting is the user's and is restored if changed; playlist ids can be read by opening a library entry; recovery from a frozen renderer (new tab, navigate, separate wait of 4 to 7 seconds, short read); blocked output patterns.
- **`references/sources.md` (v1.3.0).** The Spotify search page has no `tracklist-row` rows: start from `a[href^="/track/"]` and climb to a duration. An Echoes post can hold programs outside the series, a series can span several posts, a missing first-broadcast date stays unverified, and neither Hearts of Space nor Echoes publishes a popularity ranking.
- **`references/cover-pipeline.md` (v1.3.0).** New "Tweaks and line art" section (above).

### Not yet tested live
- The control-mode question flows (User-managed and Self-managed), the Generate-mode and duplicate prompts, the taste-file input, and the setlist and best-of inputs.
- Behavior on another browser tool or host.
- The Soundiiz CSV header check in `references/no-browser.md` is still unverified.
