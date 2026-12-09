# Start, resume and close the day

Use a daily record when you want a view across several cases. The case brief still owns current case state. The daily record links to case sessions and summarizes what changed.

| Say this to the assistant | What gets recorded |
|---|---|
| “Rozpocznij dzień. Przejrzyj mój lokalny inbox i otwarte sprawy.” | One dated day file with focus, priorities, source coverage and the first action |
| “Wracam do dnia. Na czym stanęliśmy?” | The assistant reads the existing day, entries and relevant briefs, then presents or resumes the next step |
| “Dopisz do dzisiejszej sesji: właściciel potwierdził zakres raportu. Wrócę do wariantów jutro.” | A dated entry, with a case session link when known |
| “Zamknij dzień. Zapisz wyniki, blokady i od czego jutro zacząć.” | One closing record with outcomes and next steps, after reconciling affected briefs |

## Terminal commands

```sh
python3 tools/workshop.py day-start --focus "Assess daily reporting"
python3 tools/workshop.py day-status
python3 tools/workshop.py day-log --session SESSION-ID --text "Reviewed current data source. Approval owner still open."
python3 tools/workshop.py day-end --next-step "Confirm the approval owner" --text "First pass complete. Integration decision still pending."
```

Omit `--session` for work spanning several cases and add the relevant links to the text. Use `--file PATH` for a longer entry or closing summary. Use `--date YYYY-MM-DD` on any command when working against a known date on a host set to a different timezone. The default is the computer's local date. Record real deadlines with timezone and source.

## Files and resuming

- `sessions/days/YYYY-MM-DD/day.md` is the current plan. Repeating start preserves it.
- `sessions/days/YYYY-MM-DD/entries/` holds individual entries. Repeat a read any time with `day-status`.
- `sessions/days/YYYY-MM-DD/closing.md` is the close. A second close and ordinary entries after close are rejected. Preserve history. If a correction is needed, describe it as an attributable correction in a later open day or in the relevant case.

In a file-only host, use the same paths and states. Write the day file once, create a uniquely named Markdown entry per meaningful event, and create the close only when requested. A new chat can resume by reading the folder. The assistant logs activity while working in the workshop. Other conversations or offline work require an explicit update from the user or a separate host integration.
