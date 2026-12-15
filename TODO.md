# TODO

## Task rules

- Write one task per checkbox with a clear outcome and acceptance criteria.
- Record scope and dependencies only when they affect implementation.
- Keep long-term ideas here until they are accepted, rejected, or completed.
- Planned features already specified in [docs/design/planit-design.md](docs/design/planit-design.md) are not repeated here; add a task when one is scheduled.
- A task may be a broad direction with optional sub-items nested two spaces under it (`  - [ ]`). Put acceptance on the parent when the sub-items are steps toward it, or on each sub-item when they ship separately.
- Check a parent only after every sub-item is checked or removed; `python3 tools/check_docs.py` flags a checked item with an unchecked sub-item.

## Task classification

- `P0..P4` describe importance and impact, not implementation cost.
- `Agent-friendly`: clear rules and acceptance; can be delegated with little confirmation.
- `Author-driven`: depends on the owner's judgment, taste, naming, direction, or writing intent.
- Quick test: if the core is "build it", it leans Agent-friendly; if the core is "decide what it should be or say", it leans Author-driven. High priority does not imply Author-driven.

## Agent-friendly

- [ ] Replace the placeholder task dates in `cli.py` option (3)
  - **Context:** "Check your todo dates" prints three hard-coded offsets from today instead of real tasks; `cli.py` stays as a companion date calculator and should read/write the same JSON task format as the web app.
  - **Scope:** `cli.py`.
  - **Acceptance:** Option (3) lists stored tasks (or says there are none); `python3 -m py_compile cli.py` passes.

## Author-driven

- [ ] Lock the Phase 1 personal MVP spec
  - **Decision needed:** Direction is set to a local-first personal MVP (no login/backend yet, no revision tasks, keep `cli.py`). Finalize the shared JSON task schema for web + `cli.py`, the Planit space-theme visual baseline, and the initial daily-task interactions.
  - **Acceptance:** Scoped Agent-friendly tasks for Phase 1 are added above.

## Discussion

Future enhancements (not yet approved tasks):

- Recurring tasks/events.
- Drag-and-drop task management.
- Notifications/reminders.
- User profile customization.
- Integration with external calendar APIs (Google Calendar, Outlook), including using Google Calendar as a sync intermediary with Mentorion or direct Mentorion–Planit sync.
- Rename the page title/header/footer from "My Calendar" to "Planit"?
