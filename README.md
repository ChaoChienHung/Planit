# Planit

Planit is a personal project to build a customizable, space-themed calendar app using a universe-inspired aesthetic that plays on "planet" in its name. It starts as a local-first personal calendar for daily tasks and personalized scheduling tools—with user login, backend, external calendar sync, and the full target design (day/week views, task management, orbiting-planet background) documented in [docs/design/planit-design.md](docs/design/planit-design.md).

Today, the repository contains a static HTML/CSS/JS month-view calendar prototype (with no build step or backend) plus a small Python terminal date navigator.

## Quick start

1. Clone the repository and enter it:

   ```bash
   git clone https://github.com/ChaoChienHung/Planit.git
   cd Planit
   ```

2. Open `index.html` in a browser for the calendar prototype (no server needed).
3. Optional: run the terminal date navigator with Python 3 (standard library only): `python3 cli.py`.

## Terminology

- **Calendar prototype**: The static web calendar (`index.html`, `style.css`, `script.js`) — a month grid with previous/next month navigation, rendered client-side.
- **CLI navigator**: `cli.py`, an interactive terminal loop that moves a "current date" forward/back, jumps to today or a given `YYYY-MM-DD` date, and lists placeholder task dates.
- **Target design**: The planned full-featured app (views, tasks, auth, backend, planet animation) described in `docs/design/planit-design.md`; not yet implemented.

## Repository Map

```text
Planit/
├── index.html        # Calendar prototype page
├── style.css         # Calendar prototype styles
├── script.js         # Month-grid rendering and month navigation
├── cli.py            # Terminal date navigator (Python stdlib)
├── docs/             # Design docs; classification in docs/README.md
│   ├── design/       # Target design and planned architecture
│   └── README.md     # docs/ classification, placement rules, and feature navigation
├── AGENTS.md         # Root agent instructions and repo-wide invariants
├── HANDOFF.md        # Latest stopping point for agent handoff
├── TODO.md           # Unfinished and long-term tasks
├── REVIEW.md         # Completed work awaiting human review
└── README.md         # Project entry point and everyday workflow
```

## Everyday workflow

1. Edit `index.html`, `style.css`, `script.js`, or `cli.py`.
2. Run the syntax checks below.
3. Reload `index.html` in a browser and click through previous/next month; for `cli.py`, run it and try each menu option.

### Common commands

```bash
python3 -m py_compile cli.py   # Syntax-check the CLI navigator
node --check script.js         # Syntax-check the calendar script (needs Node)
python3 cli.py                 # Run the CLI navigator
open index.html                # Open the calendar prototype (macOS)
```

There is no automated test suite yet.

## Documentation ownership

This is the only full map of which file owns what; other files link here in one line instead of copying it. `docs/` internal classification lives in `docs/README.md`.

- **Project and documentation entry points**
  - `README.md`: Shared entry point (quick start, terminology, repository map, everyday workflow, this map).
  - `docs/README.md`: `docs/` classification, placement rules, and feature-to-doc navigation.

- **Agent guidance and detailed docs**
  - `AGENTS.md`: Agent essentials, repo-wide invariants, and entry points.
  - `docs/design/`: Target design, planned architecture, and backend suggestions.

- **Work tracking**
  - `HANDOFF.md`: Latest stopping point.
  - `TODO.md`: Unfinished and long-term tasks.
  - `REVIEW.md`: Completed work awaiting human review.
