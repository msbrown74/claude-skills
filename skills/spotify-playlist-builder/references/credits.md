# Credits (v1.1.0)

Author: msbrown74. Ideas and approaches that shaped this skill, with thanks to their authors. No code or wording was copied from the pages read for this list; each idea was rewritten for this skill's own method (the Spotify web player, driven through the browser).

| Project (author) | Link | What shaped this skill |
|---|---|---|
| mixtape (m1nga) | https://github.com/m1nga/mixtape | The three Generate inputs (a mood or theme, seed songs, a taste profile); checking every title and artist pair and rejecting wrong covers, remixes and DJ-mix versions; blocking the build and showing evidence when a track fails; re-checking the list if it changes after review; a stable playlist title across revisions |
| music-curator (neqq3) | https://clawhub.ai/neqq3/music-curator | Strict, similar and hybrid intent, classified fresh for each request; one short question when intent is unclear; the default exclusion list; never padding with weak fits; a strict core before any expansion; a candidate pool larger than the target |
| mixtape (ai-ecoverse) | https://tessl.io/registry/ai-ecoverse/skills/0.2.2/files/skills/mixtape/SKILL.md | Choosing originals over covers, deep cuts over hits and foreign-language originals; a 15 to 25 track default; a Note per track; theme hooks; checking cover genealogy; anchoring a taste profile to a Last.fm profile |
| spotify-playlist-curator (rachel-howell) | https://github.com/rachel-howell/spotify-playlist-curator | Translating mood words into musical attributes; handling limits such as "about an hour"; "X meets Y" blends; explaining how seeds were read |
| spotify-skills (gvenk, Million Pieces) | https://github.com/gvenk/spotify-skills | Building a playlist from text that names artists, with a choice of tracks per artist (text-to-playlist); merging playlists as a union, an overlap, or tracks shared by at least N (playlist-vennify); checking a parsed list (row count, first and last rows, gaps) before building, and copying long lists rather than retyping (ranked-list-to-playlist) |
| spotify-skill (fabioc-aloha) | https://github.com/fabioc-aloha/spotify-skill | Building by artist, theme or mood, lyrics, song list or recommendation; deduplication and batch adds as part of playlist creation; a cover designed from the playlist's theme |
| spotify-playlist-building (jcrabapple) | https://www.skills.sh/jcrabapple/hermes-skills/spotify-playlist-building | One sign-in attempt, never handling credentials, and falling back to an ordered list of track links |
| playlist-builder skill (Fred Benenson; author name taken from the web address, not the page) | https://fredbenenson.com/blog/2026/03/02/repurposing-claude-code-for-better-spotify-recommendations/ | Describing the vibe in plain language |
| spoti-cli (crafter-station) | https://skills.sh/crafter-station/skills/spoti-cli | Turning a mood or activity into musical traits before choosing songs |
| spotify-agent (cdmichaelb) | https://clawhub.ai/cdmichaelb/spotify-agent | Interleaving seed songs with related tracks |
| minimax-music-playlist (MiniMax-AI) | https://github.com/MiniMax-AI/skills (the whole repo; the playlist skill is listed in its README) | A cover that feels like album art, evocative rather than literal; building a taste profile before choosing tracks; showing a short summary of it for the user to confirm |
| music-to-spotify-playlist (Electro-Dig) | https://github.com/Electro-Dig/music-to-spotify-playlist | Accepting several input types (screenshots, DJ-set descriptions, charts) and treating unidentified entries as unmatched rather than guessing |
| music-skills, cover-art-director (Vocaler-AI) | https://github.com/Vocaler-AI/music-skills | Checking that a cover still reads at about 60 px and avoiding a genre's obvious image |
| apple-music-dj (and3rn3t) | https://openskillindex.com/skills/openclaw-skills-apple-music-dj | Letting the user name artists or songs to avoid; limiting songs per album and avoiding back-to-back tracks by one artist |
| setlistify (emarkou) | https://github.com/emarkou/setlistify | Building a playlist from a concert setlist |
| setlist-mcp (chrischall) | https://clawhub.ai/skills/setlist-mcp | Setlist details that change what to look up: pre-recorded entries, covers, guests and notes such as acoustic |
