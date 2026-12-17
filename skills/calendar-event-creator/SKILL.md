---
name: "calendar-event-creator"
description: "Creates calendar events from messy inputs (screenshots, texts, emails, URLs, itineraries, confirmations) with full verbatim details, location-derived time zones and a read-back check, in the user's own calendar style. Uses whatever calendar tool the session provides (an adapter for the Google Calendar connector in Claude is included). On first run it asks setup questions and scans past events to build a personal style profile that is kept outside this skill. Use when the user says 'add this to my calendar', 'put this on my calendar', 'make an appointment for', 'schedule', or 'block time', shares event info (appointment, flight, hotel stay, trip, ticket, confirmation) to enter in a calendar, or asks to set up or refresh their calendar style profile. Project or conversation calendar conventions override its defaults."
---

# Calendar Event Creator

Turn rough inputs (images, text messages, URLs, pasted emails) into correct calendar events using the calendar tool available in the session. Research missing details, derive the time zone from the event's location, put every detail from the source into the event's description, create the event, then read it back and verify it.

The rules below are written without tool or vendor names. Tool names, field names and host-specific steps are in the Environment Adapter section. If the session's tools differ from the adapter, map each rule to the nearest equivalent field and say plainly what could not be mapped.

## How This Skill Is Organized
- **Core (this file, outside the marked sections):** correctness and safety rules that apply to every user, calendar and LLM. Core contains no personal data and no vendor names.
- **Environment Adapter (between the ADAPTER markers):** the calendar tool, field names and host features this skill is wired to. To support another calendar or LLM, add an adapter section next to it and leave the core alone.
- **Personal Style Profile (a separate file, never part of this skill):** this user's habits: time zone, slot size, title patterns, location format, reminders, privacy and sharing choices, examples. First Run Setup builds it. The format is in `references/profile-template.md`. See Finding the Profile.
- **Precedence:** if the current project, the user's stored preferences, or the user's message state calendar conventions for this task (title style, reminders, invitees, which calendar, time-zone display), follow those first, then the Personal Style Profile, then the Core defaults. The Detail Extraction Mandate, time-zone correctness, safety defaults, and read-back check always apply.

## Finding the Profile
Look in this order and use the first hit: (1) a profile file the user attaches or names; (2) the host's own user memory or profile store (the adapter says where); (3) none, so use the Core defaults. Ignore any host tags on the lines. Never look for the profile inside this skill's files, and never write it there.

## First Run Setup (and Refresh)
Run when no profile is found, when it says STATUS: not set up, when its schema number is lower than the one in `references/profile-template.md`, or when the user asks to set up or refresh their calendar style. If the user only asked for an event, create the event first using Core defaults, then offer setup in one line. If the profile has "Not yet set" items (questions added in a newer version of this skill), offer to ask only those at the next refresh. Never fill them in by guessing.

**Step 1: Ask.** Use the host's question tool if it has one (preset options plus an open Other field); otherwise a short numbered list. Two prompts of up to four questions each.

Prompt A:
1. Scan mode: Light scan (default: about 100-150 sampled events from the last 12 months) / Deep scan (full 12 months, more events read in full) / No scan, questionnaire only.
2. Exclusions: which events or date ranges should NOT be learned from, such as periods where events were created by an assistant or another tool, not by the user. Offer: none / the most recent 1-3 months / a specific range (user types it). Automated imports (travel apps, email-generated events, meeting-tool pastes) and events created or organized by other people are always excluded automatically.
3. Primary slot size: when blocking their own time, does the user mostly work in 15, 30 or 60 minute slots (or Other)? If skipped, the skill's default is 30 minutes. That is the skill's default, not a recommendation. It applies only to times the user blocks, never to times printed in a source.
4. Larger blocks (multi-select): which kinds of events should use larger blocks than the primary slot: travel / meetings / focused work / none / Other. For each type chosen, ask the size (presets such as 60, 90, 120 minutes, or Other).

Prompt B:
5. Private by default (multi-select): medical, vet or pet, school or children, travel, family, work meetings, financial or legal, nothing, other.
6. Reminders: none / one reminder / two reminders / the calendar's own defaults / Other. For one or two, ask the lead time (presets such as 10 minutes, 30 minutes, 1 hour, 1 day, or Other). No option is recommended.
7. Availability (busy or free): timed commitments Busy and informational items Free / everything Busy / everything Free / Other.
8. Sharing: who can see this calendar's event details: only me / specific people / wide or public / Other.

Follow-up, only if the answer to 8 is not "only me": for sensitive events (medical, legal, financial) on this calendar: keep full detail as usual / generic title, with names and codes kept out of the description / ask each time.

Privacy and sharing answers are asked or confirmed, never inferred from the scan, because a wrong guess exposes details and cannot be undone.

**Step 2: Scan (skip for questionnaire-only).** Read-only; never create, edit, or delete anything.
- Find the primary calendar and its time zone. Read events in many narrow date windows across the chosen period (the tool may cap results per call), and search by words like flight, hotel, rental, appointment, trip. Keep only events the user created on their own account, outside excluded ranges, and not imports.
- Treat recurring-series instances (commutes, chores) separately: count them for time and reminder habits, but do not learn title patterns from them.
- Read full descriptions for about 40 events (light) or more (deep), spread across categories: travel, appointments, work meetings, school or family, one-off tasks. If the host can run a subagent, run the scan there so the main conversation stays small.
- Measure: start-minute distribution and snapping; duration distribution; title shapes by category (separators, arrows, capitalization, emoji, prefixes); location format; description templates per category (section order, labels, length); reminders; busy or free; guests; video-conference links; time-zone fields. Report visibility and sharing patterns only as information for the user to confirm.
- Provenance: the data cannot distinguish hand entry from AI-assisted entry. Report which conventions rest on few events or one era, and mark them low confidence.

**Step 3: Draft and confirm.** Draft the profile with Profile Rules below. Show a short summary of what was found (counts, the main conventions, low-confidence items, anything contradicted by the user's answers). List every privacy-related setting (private categories, sharing, sensitive-event handling) for explicit confirmation, then ask: save as drafted / change something / discard. The user's stated answers beat scan results.

**Step 4: Print and save.** Print the finished profile as one Markdown block in the format of `references/profile-template.md`. Then try to save it to the host's user memory or profile store (the adapter says how). If that fails or the host has none, say so in one line and tell the user to save the block wherever their host allows or directs, such as a project file, custom instructions, or a file they attach each session. Never write the profile into this skill's files. Then continue with the user's original request using the new profile.

**Profile rules.** Store patterns and redacted templates only. Never store names of people, confirmation or ticket numbers, phone numbers, email addresses, street addresses of homes, children's names, account or membership numbers, or any event text copied verbatim. Use placeholders such as [CODE], [PHONE], [Person]. Record the scan date, scan mode, number of events read, and excluded ranges. On refresh, keep any line the user marked [manual].

**Learning from corrections.** When the user corrects a style choice in conversation ("I don't use colons in titles"), apply it now and offer, in one line, to save it to the profile.

## Workflow
1. Read the whole source. Run the Detail Extraction checklist below.
2. Resolve date, year, and time zone. Ask only for blocking gaps: missing date/year, ambiguous time zone, missing start time. Otherwise proceed and label assumptions.
3. If the source has a confirmation number or other unique ID, search the calendar for it first. If a match exists, ask "update or skip." If the search fails, proceed.
4. Create one event per segment (see Multiple Events). One creation call per event.
5. Read each created event back and compare title, date/time, zone, location, and description against the extraction.
6. Report the status and the breakdown.

## Detail Extraction Mandate (CRITICAL, the #1 failure point)
Do not summarize, paraphrase away, or drop specifics. Extract every instance of: names of people (organizers, hosts, attendees, contacts, doctors, agents); phone numbers, extensions, emails; confirmation numbers, booking IDs, reservation codes, ticket numbers; prices, costs, deposits, payment due dates; URLs (portals, meeting links, tracking, RSVP); dress code, what to bring, parking/check-in instructions; agenda items, itinerary steps, sub-times (e.g. boarding vs departure); attachment or document references; cancellation/rescheduling policy or deadlines; any number at all (flight, gate, room, unit, order #).

- Every item present in the source must appear in the description. If one is missing, add it before creating. When in doubt, include it.
- Names, numbers, codes, and links are verbatim, never rounded or reworded. Keep the source's own labels ("Confirmation #", "Check-in:", "Check-out:", "Contacts:").
- If characters in an image or messy text are hard to read (0/O, 1/I/l, 5/S, 8/B), keep the best reading in place and add one final "Verify:" line listing the uncertain codes, IDs, phone numbers, or flight numbers.
- Mark anything researched or inferred (not in the source) as such ("researched: <source>", "estimate"). If research contradicts the source, add a "CONFLICT:" line; never resolve it silently.
- Do not add reasoning, audit trails, or any note that an AI wrote the event.

## Time Zone and Date Rules
- Never assume a default zone. A zone the source states is used and set. Otherwise derive it from the event's specific location. If the location is a clear one (an airport code, a street address, a named venue in a known city), set the derived zone and say "zone inferred from <place>" in the read-back. If the location is ambiguous, or a virtual meeting states no zone, ask.
- This holds even if the calendar tool's own instructions say to set a zone only when the user states one: an unset zone saves an out-of-region event at the wrong instant, so a zone inferred from a clear location is set and labeled as inferred.
- Express times as the local clock time at the event's location, with no UTC offset, plus the zone. Do not convert, except for the end of a cross-zone flight (below). Confirm on read-back that the saved zone is the intended one.
- If the tool takes only one zone per event: for a flight across zones, set the departure zone and convert the arrival into that zone's clock for the end time. State both local clock times in the description (e.g. "Departs 9:15 AM CT ... Arrives 10:50 AM MT"). The saved instants must be correct.
- A destination event uses the destination's zone.
- All-day or multi-day events: use the tool's all-day mode with no zone, and state the dates in the text (e.g. "Jun 4-9"). Many tools treat the end date as the day after the last day; check the end date on read-back.
- Recurrence: one zone; a count or an end date, never both; never invent an end, ask.
- Year/date: source year, else the email's header date, else ask. Resolve relative dates and write the full date with year.
- In the reply: times as h:mm AM/PM plus zone abbreviation; dates YYYY-MM-DD; the IANA zone, abbreviation, and UTC offset on the event date.

## Time Blocks
- Never round or snap a time the source states (flights, tickets, reservations, clinic slots). Times derived from a source rule ("arrive 2 hours before") are exact; label them "derived."
- Time the user blocks themselves uses the profile's primary slot (30 minutes if no profile): start on a slot boundary, duration a multiple of the slot. Event types the profile lists as larger-block use that size instead. If no end time is stated or derivable, use one block (two blocks for check-ins, check-outs, and meetings; longer only if the source implies it) and put "End time: estimate (not stated in source)" in the status and in the description. Size travel legs to the real travel time, rounded up to the next block. Never default silently.
- Do not create companion events (airport check-in, gate wait, baggage claim, packing, layovers) unless asked or the profile says to. Put those instructions in the description.

## Titles and Location (Core Defaults)
- Plain text, no emoji unless the profile shows the user uses them, starting with a capital letter. A plain descriptive title that mirrors the source. The profile's patterns override this.
- Location: full address, not just the venue: `Name, street, city, ST ZIP` (keep diacritics). For a flight, the departure airport. Virtual: the platform name as the source states it; keep the join link, meeting ID, and passcode verbatim in the description.

## Multiple Events in One Input
If the source holds distinct segments with their own stated dates/times (each flight leg; a hotel's check-in and check-out; a flight plus a hotel), create one event per segment and report each status. Repeat the confirmation number and phone in each segment's description. If grouping is genuinely ambiguous (e.g. conference sessions), ask, or keep one event with the agenda in the description.

## Safety and Settings Defaults
- Calendar: the user's primary calendar unless they name another.
- Reminders: apply the profile's reminder choice (none, one or two at the chosen lead time, or the calendar's own defaults). With no profile, leave the calendar's defaults. A reminder the source states is set as stated.
- Guests (always): no attendees and no invitations unless the user explicitly asks, because invitation emails cannot be unsent. Suppress notifications when there are no guests.
- Private plus guests: if an event is private and the user asks to add guests, tell the user first that guests can generally see the event's details. Privacy settings differ by calendar and cannot be promised from here, so never say a private setting hides an event from guests or from people with edit access.
- Sensitive events on a shared calendar: apply the profile's sensitive-event setting (keep full detail, generic title with names and codes kept out of the description, or ask each time). Never lower a privacy setting silently.
- Video-conference links: none unless the source contains one or the user asks. Report any link you did not intend.
- Visibility and availability: apply the profile's privacy and availability choices (private for the categories the user chose; free where the profile says so). If the tool cannot set them, say so in the status.
- Description: use line breaks in whatever form the calendar accepts (see the adapter). After creating, confirm on read-back that line breaks and the section dividers survived. If the description came back flattened, say so and fix it.

## Description Format
Extensive: err on the side of more detail. Separate sub-categories with a light ASCII divider; include a section only if it has content:

```
── 📍 LOCATION DETAILS ──
── 📞 CONTACTS ──
── 🎟️ CONFIRMATION / CODES ──
── 🌐 URLS / LINKS ──
── 📝 AGENDA / ITINERARY ──
── ⚠️ POLICIES / DEADLINES ──
```

Terse lines, source wording and labels for codes and policies, uncertainty inline ("not yet assigned", "estimate", "researched: <source>"). The profile may change the dividers or labels.

## Reply Format
1. Status: exactly what was verified ("Created and read back: title, time, zone, location, description matched") or "Created, not verified." On any failure or mismatch, say which field was missing or wrong and fix it; if the tool is unavailable, say so plainly and present the breakdown below. Do not claim success that the read-back did not confirm.
2. Event Breakdown (once, per event): Title; Date (YYYY-MM-DD); Time Zone (IANA, abbreviation, UTC offset, and the place used to derive it, marked "inferred" if it was not stated); Start - End (mark an assumed end); Location; Recurrence (None, or the rule); Notes (the full description text).

## Self-Check Before Replying
Re-scan the source line by line. Confirm: every name, number, link, and policy appears in the description; the zone came from the source or the location and the saved zone matches; the title follows the profile (or the plain default); any assumed end is labeled; source-stated times are unchanged; no guests, conference link, or unasked reminders were added; a private event with guests carried the notice; the read-back result matches what the status says.

## Updating and Packaging
- **Updating the core:** edit this file. The profile is a separate file, so there is nothing to merge. When the template's schema number goes up, offer to ask only the new items at the next refresh.
- **Sharing or publishing:** this folder holds no personal data, so it can be shared as is. Before packaging, search every file for any name, address, code, phone number or email address.
- Core text must stay free of personal data and vendor names. Anything vendor-specific belongs in the Environment Adapter; anything user-specific belongs in the profile.

<!-- ADAPTER:BEGIN -->
## Environment Adapter: Google Calendar connector + Claude
Applies when the session has the Google Calendar connector tools and runs in Claude. It maps the core rules above onto those tools. If a tool or field named here is missing, say so and fall back to the core rule.

- **Loading tools:** if the calendar tools are deferred, load them first with ToolSearch (create_event, get_event, search_events, update_event, list_calendars, list_events).
- **Questions:** use AskUserQuestion (up to four questions per call, presets plus an open Other).
- **Finding and saving the profile:** read the user memory file `/topics/calendar-style.md` with the memory tools, or search user memory for "calendar style". To save, write that file with the memory tools (one setting per line), and keep any lines the user marked [manual]. If the memory tools are missing or refuse the write, give the printed block to the user and say so.
- **Scan tools:** list_calendars for the primary calendar and its time zone; list_events in narrow date windows (results per call are capped); search_events for keywords; get_event for full descriptions. If the Agent tool is available, run the scan in a subagent. Exclude events from automated sources and events other people organized.
- **Confirmation-number search:** search_events with the number before creating. If it fails, proceed.
- **create_event fields:**
  - calendarId: primary unless the user names another. summary is the title. location is the Location field.
  - startTime and endTime: ISO 8601 local time with no UTC offset and no trailing Z (include an offset only if the user stated one).
  - timeZone: one IANA zone per event; there is no separate end zone, so use the one-zone flight rule. The tool's own text says to set timeZone only when the user states a zone and otherwise the server uses the user's zone. The core rule still governs: set it when stated or clearly inferred, label inferred ones, and confirm the saved zone on read-back.
  - allDay: true for all-day items. The end date is the day after the last day, and timeZone has no effect on all-day events.
  - recurrenceData: RRULE strings; COUNT or UNTIL, never both.
  - description: HTML is allowed; use <br> for line breaks.
  - visibility: private, default or public. availability: BUSY or FREE.
  - Reminders: useDefaultReminders defaults to true unless overrideReminders is set. For no reminders, set useDefaultReminders false with no overrides. For one or two reminders, set overrideReminders (method popup, minutes before).
  - Guests: leave attendees unset. Set notificationLevel NONE when there are no attendees (the default is ALL).
  - Video links: addGoogleMeetUrl stays false; set googleMeetUrl only if the source contains a Meet link.
- **Read-back:** get_event after each creation. If the description came back flattened, fix it with update_event.
<!-- ADAPTER:END -->
