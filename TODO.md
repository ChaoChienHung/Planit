# TODO

## Task rules

- Write one task per checkbox with a clear outcome and acceptance criteria.
- Record scope and dependencies only when they affect implementation.
- Keep long-term ideas here until they are accepted, rejected, or completed.
- Planned features already specified in [docs/design/planit-design.md](docs/design/planit-design.md) are not repeated here; add a task when one is scheduled.

## Task classification

- `P0..P4` describe importance and impact, not implementation cost.
- `Agent-friendly`: clear rules and acceptance; can be delegated with little confirmation.
- `Author-driven`: depends on the owner's judgment, taste, naming, direction, or writing intent.
- Quick test: if the core is "build it", it leans Agent-friendly; if the core is "decide what it should be or say", it leans Author-driven. High priority does not imply Author-driven.

## Agent-friendly

- [ ] Replace the placeholder task dates in `cli.py` option (3)
  - **Context:** "Check your todo dates" prints three hard-coded offsets from today instead of real tasks.
  - **Scope:** `cli.py`.
  - **Acceptance:** Option (3) lists stored tasks (or says there are none); `python3 -m py_compile cli.py` passes.

## Author-driven

- [ ] Choose the first target-design feature to build
  - **Decision needed:** Which item from [docs/design/planit-design.md](docs/design/planit-design.md) comes next (e.g., day/week views, task management with `localStorage`, planet background, login), and whether to adopt the target folder structure now.
  - **Acceptance:** A scoped Agent-friendly task is added here.

## Discussion

Future enhancements (not yet approved tasks):

- Recurring tasks/events.
- Drag-and-drop task management.
- Notifications/reminders.
- User profile customization.
- Integration with external calendar APIs (Google Calendar, Outlook).
- Rename the page title/header/footer from "My Calendar" to "Planit"?
