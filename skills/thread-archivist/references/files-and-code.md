# Files and code (Step 1 and Step 1b)

Part of the thread-archivist skill. Read this only when the thread produced code that is not saved as a file, or involved files the user uploaded. If you cannot open this file, use the fallback in SKILL.md.

## Step 1 — Check for unsaved generated code

Before drafting the handoff block, check whether this conversation produced code that is NOT already saved as a downloadable file in the host's file-output location — e.g. a Python script that builds a Word doc/PDF/other artifact with specific formatting or styling that only exists inline in the chat. Only scripts or work-in-progress files needed to reproduce a deliverable count; short illustrative snippets stay inline in Key Decisions. If such code exists:
- Save it using the host's file-output capability (for example a workspace outputs directory), then present it to the user as a file alongside the handoff block.
- Before saving, apply the secrets rule to the code: replace any secret, credential or personal identifier with a named placeholder (e.g. `API_KEY_FROM_SECRETS_MANAGER`), and say so in the one-line file mention.
- Reference the filename in the handoff block's Background Context or Key Decisions section so the new thread knows to expect it as an attachment the user brings along.
- If the save fails (permissions, disk, or any other error), say so plainly in the response — do not claim the file was produced when it wasn't, and do not silently drop the code; mention it inline in the handoff block's Key Decisions section instead so it isn't lost.
- If a file of the same name already exists in the host's file-output location, or the host cannot tell, do not silently overwrite it — save under a distinguishing name (e.g. append a version suffix or timestamp) and note the rename in the one-line file mention.
- **This step's file-output mechanics assume a workspace/outputs-directory convention.** On a surface without one, skip the file save and fold the code inline into Key Decisions instead and say so in one plain line (Guardrail 4) — never fail silently.

If no such code exists, skip this step silently — do not mention its absence.

## Step 1b — Files the new thread will need

Applies when the thread involved files the new chat cannot reach on its own: files the user uploaded, or a file packaged in Step 1. For each, give its filename and a one-line description of what it holds. Never paste a whole file into the block; short content that is truly needed may stay inline, verbatim per the retention rule.

Then, before emitting the block, ask the user ONE short question in plain, simple language, using the host's question tool if it has one and a plain-text question otherwise: is there a place where these files are already saved, or a common place where files like these (scripts, Markdown files and similar) can be saved, so the next thread can look them up instead of having them attached again? Offer these options, plus free text: "They are already saved — I will tell you where," "Save them somewhere I will name," "I will attach them again."
- If the user names a location the new chat can reach, record it under Key Decisions as a durable artifact (location and one-line description) and do not tell the new thread to re-attach. Never guess a location. If the host can write to the named place, save a Step 1 file there (applying the secrets rule).
- If the user chooses to attach them again, gives no answer, or cannot be asked (a scheduled or unattended run), do not wait and do not ask again: say in Background Context that the files must be attached to the new thread.
- Ask at most once per handoff. This is the only question this skill asks; it never asks for a purpose.

If there are no such files, skip this step silently.
