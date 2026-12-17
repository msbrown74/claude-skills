# Generating a list (v1.1.0)

Author: msbrown74. Read this at workflow step 2 when there is no published list and the user gives a mood, theme, keywords, lyrics, seed songs or a taste profile.

## Inputs
Any mix of: a mood or theme, keywords, a lyric line or lyric theme, seed songs, a taste profile (artists or tracks the user lists, a playlist link or a Last.fm profile the user gives, read from the page and never from Spotify tokens or Spotify listening history; if a page cannot be read, ask the user to paste the list), text that names artists (a festival line-up, article or review), an era or genre, a track count or length, and a Spotify data-export file the user supplies (see Taste file). A pasted or linked published track list is Mirror mode, not this one. For text that names artists, use strict intent and pick one or two representative tracks per artist, asking how many.

Lyrics are for identifying or matching songs only. Never write lyrics out. To place a lyric line, search the web and confirm title and artist before using the song.

## Taste file
A Spotify data-export file the user gives (from Spotify's own export, never from tokens or an API) can guide choices. Read it from the file; skip entries with very little play time; keep only an aggregated summary (favorite artists, genres, eras, how much of the listening is familiar or new) and never print raw listening history. User-managed: show the summary in one or two lines and ask "does this look right?" with the question tool before using it. Self-managed: use it without asking, to settle the choices the user did not (hits or deep cuts, familiar or new artists, which seeds to expand). It guides and never limits: do not exclude an artist or song because the file lacks it, only because the user excluded it.

## Intent
Classify before choosing tracks.
- Strict: the canonical songs of an artist, film, game, era or event. Official identity beats mood.
- Similar: more songs like the seeds or the mood.
- Hybrid: a strict core first, then a clearly separated expansion, with expansion rows marked in the Note column.

If the intent is unclear, ask (see Questions); when Self-managed, use Similar and say so in the report. Classify each request fresh; do not carry an earlier request's intent over. Group seed songs by style and expand each style on its own. For "X meets Y", describe what each side sounds like and choose tracks in the overlap.

Before choosing, translate the mood words into musical attributes (tempo, energy, brightness, acoustic or electronic, instrumentation, vocals) and state them in one line; for example, "melancholic" can mean slow, low energy and minor-key. Honor limits in the request such as "no vocals", "deep cuts" or "about an hour".

## Questions
Ask with `AskUserQuestion` (or the host's question tool), in one call of at most four questions, skipping anything the request already answers.
1. Track count, single choice: 15, 20, 25 or 40 tracks. A length such as "about an hour" goes under Other; aim for it at about 3.5 minutes a track and check the total after resolving.
2. Exclusions, multi-select: remixes and edits; karaoke and tribute versions; instrumental, piano or 8-bit covers; slowed, sped-up or reverb versions. The user can add others (live, explicit) or artists and songs to avoid under Other.
3. Preferences, multi-select: originals over covers; deep cuts over big hits; include lesser-known artists; keep live and acoustic versions.
4. Intent (strict, similar or hybrid), only when the request leaves it unclear.

If nobody can answer (Self-managed, or the user says to decide), use these defaults and state them in one line: 20 tracks; exclude remixes, karaoke and tribute versions, 8-bit, and slowed, sped-up or reverb versions; originals over covers; a mix of hits and deep cuts.

## Choosing tracks
- Choose only real, released recordings. Recall artist, title and album, and mark anything unsure for checking. Do not invent a track to fill a slot or pad with weak fits to reach the count; a shorter list is correct, and say so.
- Prefer the original recording over a famous cover, including an original in another language when the theme invites it. Prefer deep cuts over obvious hits when the user chose that (skip an artist's signature hits unless asked). When the theme is playful, titles, artist names or cover art that echo it are fair hooks.
- Do not repeat a song within the list. At most two tracks per artist unless the request is about an artist, at most two per album, and no two tracks in a row by the same artist.
- Draft a candidate pool about 30% larger than the target, every pick a strong fit, so that failed lookups do not shorten the list; resolve the pool, then keep the best N in arc order. Never pad with weak fits to reach the count.
- Order for an arc (opening, build, peak, release) rather than a shuffle, balancing tempo and energy and avoiding abrupt drops in quality. A similar-to-seeds list opens with familiar tracks and moves gradually outward. With several seed styles, say whether you interleaved or blocked them.
- Give each row a Note of under 12 words saying why it fits.

## Verifying
Everything recalled is unverified until the Spotify row confirms artist, title and album. Resolve with the Resolving rules in SKILL.md, plus:
- Reject rows that match an exclusion, and covers, remixes or tributes when originals are preferred. When a pick might be a cover, check who recorded it first with a web search (for example SecondHandSongs).
- When a track fails, propose a real alternative of the same intent (or dropping it) at workflow step 4. User-managed: build only after the user approves it. Self-managed: use it and list it in the report. Never keep a wrong version to hit the count.
- If more than a third of the list fails to resolve, stop and tell the user before building.
- State no facts about songs (year, credits, what a lyric means) in the description or report unless you verified them. With no web search, mark lyric matches, cover origins and recalled facts unverified, and do not use a lyric-only match.

## Name and description
- Name: the user's own words if short, otherwise a short title from the theme, in sentence case with no version label. Keep the same title across revisions.
- Description, one line of 300 characters or fewer: `[Short theme blurb]. [N] tracks from [seed songs, a theme request or a taste profile] ([YYYY-MM-DD]).` The date is the day it was built. Example: `Rain-soaked late-night jazz for slow evenings. 22 tracks from a theme request and two seed songs (2026-12-16).`
