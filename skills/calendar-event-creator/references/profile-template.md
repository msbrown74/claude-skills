# Calendar style profile: format (schema 1)

The profile is a separate Markdown file. It is never stored in this skill. Keep it wherever the host allows (user memory, a project file, custom instructions, or a file the user attaches). Host tags on its lines are ignored.

Rules: one setting per line. Patterns and redacted placeholders only, such as [CODE], [PHONE], [Person]. No names of people, confirmation or ticket numbers, phone numbers, emails, home addresses, children's names, account numbers, or copied event text. A line the user marks [manual] is kept on refresh. The user's own answers beat scan results.

## Empty profile

```
Calendar style profile (schema 1)
STATUS: not set up
```

## Filled profile

```
Calendar style profile (schema 1)
STATUS: set up <YYYY-MM-DD>. Scan: <mode>, <number> events read. Excluded: <ranges or none>.
Not yet set (ask at next refresh): <items or none>
Home time zone: <IANA zone>
Block size: <15|30|60> minutes; start and duration rules; larger blocks by event type
Titles: case, emoji, prefixes, separators
Title patterns: ground legs, hotel stays, flights, medical visits, trips and all-day items
Location format: <pattern>
Companion events: <created or not>
Description: sections, labels, level of detail
Reminders: <none | one | two | calendar defaults> and lead times
Visibility and availability: private categories; busy or free rules
Sharing: <only me | specific people | wide> and sensitive-event handling
Guests and video links: <rule>
Examples: one or two redacted examples (placeholders only)
```

Items the user has not answered are written as "Not yet set" and asked at the next refresh. They are never guessed.
