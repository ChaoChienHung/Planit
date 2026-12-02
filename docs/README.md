# Docs

This page maps `docs/` by purpose and routes each feature to its starting documents. Terminology, folder responsibilities, and what each root file owns live in the root [README.md](../README.md) (Documentation ownership). This page is not a file-by-file index.

## Find by task

- Before editing project docs: read the surrounding context of affected docs and the placement rules below.
- After a change that affects behavior, files, or planned features: update the docs that describe it (`README.md` for what exists, `design/` for what is planned, `TODO.md` for open work).
- Before adding a feature: read [design/planit-design.md](design/planit-design.md).

## Feature navigation

| Feature / scope | Main folders | Start reading |
| --- | --- | --- |
| Calendar web prototype | `index.html`, `style.css`, `script.js` | Root `README.md` (Terminology), [design/planit-design.md](design/planit-design.md) (Calendar Views) |
| CLI date navigator | `cli.py` | Root `README.md` (Terminology) |
| Planned features: auth, tasks, planet background, backend | (not yet created) | [design/planit-design.md](design/planit-design.md) |

## Classification & placement rules

`docs/` is classified by the question a document answers and whether readers must follow it, never by author or audience. Only `design/` exists today; create other folders when they get content.

| Folder | Answers | Binding | Examples |
| --- | --- | --- | --- |
| `specs/` | How the system works exactly: architecture, schema, data flow, behavior | Descriptive; authoritative | task data model, API spec |
| `rules/` | What must not regress; what to verify before delivery | Must follow | non-regression and verification rules |
| `workflows/` | How to do one repo task end to end, in order | Follow the steps | backend setup, release |
| `guide/` | Knowledge for judgment: principles, impact maps, troubleshooting | Apply with judgment | theming guide |
| `templates/` | Fill-in templates used inside this repo | Optional | — |
| `design/` | Why it was designed this way: target design, trade-offs, decisions | Explains; not binding | `planit-design.md` |
| `tech/` | Which technologies are used and how they are implemented now | Descriptive | tech stack |
| `agents/` | Portable agent guardrails, Evals, workflows, failure log | Per file | the one exception folder |
| `miscellaneous/` | Reference material that fits nowhere else yet | Not binding | asset sources |

Placement rules:

- **Procedure vs knowledge vs condition**: a fixed end-to-end sequence goes to `workflows/`; judgment principles go to `guide/`; conditions the result must satisfy go to `specs/` or `rules/`.
- **Spec vs rules**: definitions live only in `specs/`; rules state what must not regress and link to the spec.
- **Requirement vs origin**: the requirement lives in `rules/` or `guide/`; how it came about lives in `design/`, linked both ways.
- **Planned vs implemented**: planned features stay in `design/` (and `TODO.md`) until built; once implemented, describe current behavior in `specs/` or the root `README.md`.

## Maintenance

- Update only documents actually affected; do not maintain a file-by-file index.
- Update this page when routing or classification changes; update the root `README.md` Repository Map only when a folder's responsibility changes.
- Use kebab-case. File names carry their category suffix (`README.md` excepted): `-spec.md`, `-rules.md`, `-workflow.md`, `-guide.md`, `-templates.md`, `-design.md`. `tech/` and `miscellaneous/` have no suffix; `agents/` names follow the template pack.
