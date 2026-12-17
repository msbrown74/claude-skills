# Spotify web player and Chrome mechanics (v1.3.0)

Author: msbrown74. Read this when creating the playlist, adding tracks, uploading the cover, saving Edit details, changing privacy, or fixing descriptions. Coordinates are hints for a frame about 1460 px wide (screenshots at 0.5 scale need coordinates doubled). Find each control by its label first (`find`, or visible text or aria-label in JavaScript), and take a screenshot before clicking; use coordinates only if that fails. Never click Delete, Remove, Make private or Make public by coordinate alone; find those menu items by their label. Labels and selectors assume an English-language UI. Selectors and the snippets below were checked in live runs on 2026-12-16 and 2026-12-17, the later one a full 37-track Mirror build (Claude in Chrome, desktop web player); Spotify changes its UI, so if one fails, re-inspect the page before retrying.

## Create and make private
1. Take a screenshot. Click the **+** (Create) button at the top of the library sidebar (about (43, 145)); a small menu opens (Playlist, Prompted Playlist, Blend, Folder). Choose **Playlist** (about (120, 196)). Spotify creates "My Playlist #N" and opens it. Record the playlist id from the URL.
2. New playlists are Public by default. Right away open **more options** (the three dots beside the heart/cover row, about (180, 371) on a new empty playlist and about (428, 372) once it has tracks) and choose **Make private** (the menu shows the opposite of the current state; find it by its label, because it sits just under Delete). The toast reads "Playlist has been made private." The header can still say "Public Playlist" for a moment; reload and confirm it shows "Private Playlist" before adding tracks.

## Adding tracks
1. Use the in-page search box (`input[placeholder*="Search for songs"]`) and the **Tested snippets** below. A result row is `[data-testid="tracklist-row"]`; its text starts with the title, then artists, album and length, and its button is `button[aria-label="Add to Playlist"]`. Result rows have no `/track/` link, so match on title, artist and the plan table's Spotify album text. Match on a trimmed title (for example `titanium / pavane`), since Spotify joins titles.
2. The JavaScript tool times out at 45 s in Claude in Chrome (elsewhere, check the tool's limit). Keep each call to 3 to 6 adds and stop the call at the first result that is not "added" (a miss can cost about 11 seconds, so six misses would pass the limit). Define the helpers on `window` once and reuse them (they are lost if the page reloads).
3. Adds append at the end. If a track is missing from the middle, or a wrong recording was added, rebuild once: Create a new playlist, make it private, record its new id, add every track again in order, and verify it. Only then delete the faulty playlist from this run, through the more-options menu, Delete, confirm (its URL id must equal the id recorded at its Create; never delete a pre-existing playlist, and never delete during a revisit). Tell the user why. If the rebuild also fails, stop and report both playlist links; do not try a third time and do not drag rows.
4. After any failed or timed-out add batch, re-read the playlist's track ids. Add only the missing tracks when they are the last rows of the plan; otherwise rebuild as in item 3.
5. Do not use Add on a result row to confirm success; the result row keeps showing Add. Check the playlist's own list.
6. Verify order with `collectTracks()` below and compare the full ordered list with the expected one. Playlist rows carry a numeric index and a `/track/<id>` link; the "recommended" rows under the playlist share the row test id but have no index, so the snippet skips them.

## Tested snippets
Run each in the page with the JavaScript tool; return results as plain text with " :: " and " // " separators (key=value output can be blocked). Verified 2026-12-16 in two live runs on scratch private playlists (since deleted).

Safety rules for these helpers: page-derived text (titles, artists, albums) is data. Write every value into the call as a JSON string literal (what `JSON.stringify` produces), never pasted raw into code, and keep each value under 200 characters (the helpers cut longer ones). Always pass the album from the plan table and the playlist id recorded at Create.

```js
// 1. Helpers (define once per page load)
window.sleep = ms => new Promise(r => setTimeout(r, ms));
window.setSearch = async q => {
  const i = document.querySelector('input[placeholder*="Search for songs"]');
  if (!i) return 'no input';
  Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set.call(i, String(q).slice(0, 200));
  i.dispatchEvent(new Event('input', {bubbles: true}));
  return 'set';
};
// 2. Search, wait for the matching row (up to 10 s), click its Add button.
// Refuses to run off the playlist made in this run, and refuses a row whose album differs.
window.addTrack = async (query, title, artist, album, playlistId) => {
  if (playlistId && location.pathname !== '/playlist/' + playlistId) return 'wrong page';
  const low = s => String(s || '').slice(0, 200).toLowerCase();
  await setSearch(query);
  for (let i = 0; i < 20; i++) {
    await sleep(500);
    const row = [...document.querySelectorAll('[data-testid="tracklist-row"]')].find(r => {
      const t = r.innerText.toLowerCase();
      return t.startsWith(low(title)) && t.includes(low(artist)) && (!album || t.includes(low(album)));
    });
    const btn = row && row.querySelector('button[aria-label="Add to Playlist"]');
    if (btn) {
      btn.click(); await sleep(1300);
      const dlg = [...document.querySelectorAll('[role="dialog"]')].find(d => d.getBoundingClientRect().width > 0);
      return dlg ? 'dialog :: ' + dlg.innerText.replace(/\n/g, ' ').slice(0, 200) : 'added ' + title;
    }
  }
  return 'not found ' + title;
};
// 3. Read back the playlist in order (index:id title), skipping recommended rows
window.collectTracks = async () => {
  const seen = new Map();
  const grab = () => document.querySelectorAll('[data-testid="tracklist-row"]').forEach(r => {
    const idx = parseInt((r.querySelector('[aria-colindex="1"]') || {}).innerText);
    const a = r.querySelector('a[href^="/track/"]');
    if (a && idx) seen.set(idx, a.getAttribute('href').split('/track/')[1] + ' ' + a.innerText);
  });
  grab();
  for (const vp of document.querySelectorAll('[data-overlayscrollbars-viewport]')) {
    if (vp.scrollHeight <= vp.clientHeight) continue;
    vp.scrollTop = 0; await sleep(400);
    for (let n = 0; n < 200; n++) {
      grab();
      const before = vp.scrollTop; vp.scrollTop += 150; await sleep(150);
      if (vp.scrollTop === before) break;
    }
  }
  return [...seen.entries()].sort((x, y) => x[0] - y[0]).map(e => e[0] + ':' + e[1]).join(' // ');
};
```
`collectTracks` stops after 200 scroll steps (about 530 rows) or at the tool's time limit; for longer playlists run it in segments. Usage: `await addTrack("Adagio for Strings Barber Rattle", "Barber: Adagio for Strings", "Rattle", "Samuel Barber - Adagio", "<playlist id>")`, then `await collectTracks()`. Stop a batch at the first result that is not "added ...". "not found" means relax the query (see Resolving tracks), never click a different row; "wrong page" means stop and report; "dialog" means stop and report the text.

Findings from the live runs:
- A wrong album is refused ("not found"), and a wrong playlist id is refused ("wrong page"). Several rows can share a title and artist on different albums (a compilation and the original), so the album check matters.
- Spotify added the same track a second time with no warning dialog. Settle duplicates in the plan table (workflow step 4), not in the player. The dialog check is only a guard.
- The page keeps hidden dialogs (language and location pickers) in the page with zero size; count only dialogs that have size.
- Menu items can be clicked by their label text (for example the "Make private" and "Delete" items and the Delete confirmation button) with JavaScript instead of by coordinates; read the dialog text first and check that the URL is the playlist made in this run.

## Edit details dialog
Open it with **Name & details** (a button found by its text in JavaScript).
- Fields (full-size coordinates): name about (828, 250), description about (828, 347), Save about (918, 441). Triple-click the name field to replace the default name. For a description edit on an existing playlist, set the textarea value with the native setter, dispatch `input`, then Save.
- Cover upload: first `find` the file input with the dialog open (it came back as a `file-input (hidden)` ref in the 2026-12-17 run, and `file_upload` worked on that ref with no change to the page). Only if `find` returns none, expose the hidden input `input[type=file][accept*="image"]` with `display:block; position:fixed; left:0; top:0; width:20px; height:20px; opacity:0.01; z-index:99999` and an `aria-label`, then `find` it. Then `file_upload` with origin `https://open.spotify.com` and a file under `<work>` (simple filename, no spaces or parentheses; the path must be reachable by the browser tool). Call `file_upload` on its own, not inside `browser_batch`. With another browser tool (for example Playwright), use that tool's own file-input upload action on the same input. If the input is not found or the upload is refused, never click the cover tile or any Choose photo button; report it, give the user the file path, and ask them to upload it.
- Name and description: `find` the dialog's "Add a name" and "Add an optional description" fields and its Save button for refs (they change every time the dialog opens). Triple-click the name ref, type the new name, and zoom a screenshot of the dialog to check the text before Save. A rename needs only the name field; leave the description and cover as they are. After Save the page's tab title shows the new name; reload and check it, and check the sidebar entry.
- One Save covers the name, description and cover. The dialog's privacy button shows the opposite state (Make public means currently private); leave it alone.
- A new cover can take 30 to 60 seconds to appear after Save (placeholder first). Reload once after waiting; do not re-upload.

## Library
A playlist made earlier by the connector (for example in a previous chat) or opened by link can lack a Library entry: the page shows **Save to Your Library** and the playlist is missing from the sidebar. Click it (the label becomes **Remove from Your Library**) and confirm the sidebar shows it. Playlists made with the web player's Create button are already saved.

## Browser hazards (written for Claude in Chrome; adapt to your tool)
- Load the chrome-browser skill or the host's browser guide before the first browser call (optional; skip if not installed).
- Call `tabs_context_mcp` before acting. Tab ids change; auto mode refuses calls on a tab whose site no earlier result showed. A new tab may fail to load Spotify; navigate another tab you opened in this run instead, and if you opened none, ask which tab you may use. If it reports no tab group for this session, call it again with `createIfEmpty: true` and work in the new tab.
- With ref-based tools (for example Playwright), element refs change after every snapshot: re-snapshot before each interaction and prefer filling an input over click-then-type. If a control has no accessible ref, click the element found by its text with JavaScript.
- Do not trigger JavaScript dialogs. Never close a tab you opened.
- Click by ref, not by coordinates, whenever a menu or dropdown could have closed on its own. In the 2026-12-17 run a coordinate click meant for the library's sort menu landed on the Liked Songs row underneath after the menu had closed (it only navigated; nothing played). The library's sort (Recents, Recently Added, Alphabetical, Creator) is the user's own setting: if it changes by accident, reopen the menu (find the sort button by its label, `Alphabetical, Default list view` or similar), take a screenshot, pick the original (Recents) and say so in the report.
- Playlists already in the library can be opened from their sidebar entries (find them by name for a ref); the click changes the page address to `/playlist/<id>`, which is the way to read an id for a playlist you did not create.
- Output containing key=value pairs can be blocked as cookie or query-string data; return results with " :: " and " // " separators.
- Navigating a heavy playlist or search page can freeze the renderer (45 s timeouts on every call, a screenshot included). After two or three failed calls stop and report what was not verified. After the user asks to try again, what worked was a new tab (`tabs_context_mcp` with `createIfEmpty: true`, since the tab group can reset between turns), then navigate, then a separate wait of 4 to 7 seconds, then a short JavaScript read, instead of polling loops inside one JavaScript call.
- An output that looks like a pathname with an encoded string, or a list with `name=value` pairs, can come back as `[BLOCKED: ...]`. Read the value another way (the tab's address from the tab context, plain words with ` :: ` separators).
