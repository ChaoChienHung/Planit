# AGENTS

Root instructions and **repo-wide non-regression invariants** for **Planit** (static HTML/CSS/vanilla JS calendar + Python 3 stdlib CLI). Shared terminology, repository map, everyday workflows, and the only full documentation-ownership map live in `README.md`; `docs/` classification and feature-to-doc routes live in `docs/README.md`.

## Related

- `README.md`: terminology, repository map, everyday workflow, and the full documentation-ownership map.
- `docs/`: contracts, procedures, guides, and implementation notes; enter through `docs/README.md`.
- `skills/`: portable task procedures (none yet); check triggers as described in Documentation & Skills below.

## Commands

There is no test suite or build step. Run the checks for the files you touched:

```bash
python3 -m py_compile cli.py   # Syntax-check the CLI navigator
node --check script.js         # Syntax-check the calendar script
python3 cli.py                 # Manual check: exercise each menu option, then (6) Exit
open index.html                # Manual check: month grid renders, prev/next month works
```

## Boundaries

### Always

- **Enter through the indexes first (unconditional)**: before any non-trivial task, do both steps in Documentation & Skills (`docs/README.md` routes, `skills/` triggers) and read `README.md` (Terminology, Repository Map, Documentation ownership). When resuming work, read `HANDOFF.md` and check `git status --short`.
- Check `docs/design/planit-design.md` before adding features so new work fits the target design (views, tasks, auth, planet background).
- Keep documentation coherent as a whole: when editing any doc, read surrounding sections to prevent contradictions, duplication, or awkward local patches.
- Review your diff and verify user-visible behavior in a browser (desktop and mobile widths when UI changes) before finishing; report what was verified and what was not.
- Update `HANDOFF.md` when in-progress state changes or when no work remains (target <= 2,000 tokens, hard limit 6 KiB UTF-8); never copy the backlog from `TODO.md`.

### Ask first

- Installing new dependencies or adding a build tool, backend, or framework, deleting data, pushing, or deploying (unless already authorized by the task).
- When the target design is ambiguous or a change would restructure the repo toward the planned folder layout: report verified facts and the smallest workable option, then ask for the missing decision.

### Never

- Commit secrets, API keys, tokens, credentials, or URLs containing sensitive parameters.
- Treat unassigned items in `TODO.md` or `REVIEW.md` as active work to resume.
- Describe planned features as implemented in `README.md`; planned work belongs in `docs/design/` and `TODO.md`.

## Documentation & Skills

This file holds no task-to-document routes: they live in one place so they can grow without growing this file. No agent loads these folders automatically, so before any non-trivial task:

1. **`docs/`**: read `docs/README.md` and open every document it routes the task to. To add a route, edit `docs/README.md`, not this file.
2. **`skills/`**: this repo has none yet. Once added, list triggers with `grep -H '^description:' skills/*/SKILL.md`; when a description's `Use when ...` matches, read that `SKILL.md` in full and follow it.

Repo-specific procedures go in `docs/workflows/`; portable, self-contained ones go in `skills/` (placement rules in `docs/README.md`).

## Repo-wide non-regression invariants

- **No build step**: `index.html` must keep working when opened directly from disk (`file://`), with no server, bundler, or network dependency.
- **Minimal toolchain**: `cli.py` runs on the Python 3 standard library only.
- **Plain scripts**: `script.js` is loaded as a classic `<script>` at the end of `<body>` and expects the `#calendarDays`, `#monthYear`, `#prevMonth`, and `#nextMonth` elements in `index.html`; keep IDs and script in sync.

## Engineering discipline & tracking

- **Turn repeated mistakes into executable constraints**: Reproduce recurring bugs, then add an automated check (e.g., a first test suite) rather than another prose rule.
- **Documentation ownership**: `README.md` (Documentation ownership) is the only full map of which file owns what; elsewhere, link to it in one line. Do not duplicate file-by-file maps or backlogs; update `docs/README.md` when routing changes and the `README.md` Repository Map only when a folder's responsibility changes.
