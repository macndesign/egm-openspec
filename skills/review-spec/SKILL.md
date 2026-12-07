---
name: review-spec
description: Review an OpenSpec change's design and specs with EGM Goldfish reviewers (zoom-out, inventive catalyst, comprehension, design critic), then resolve the findings in the project language.
disable-model-invocation: true
argument-hint: "[change-name] [quick|full]"
---

# Review spec

**Plugin root.** `${CLAUDE_PLUGIN_ROOT}` below is the folder of this plugin (the one that contains
`skills/`, `agents/` and `references/`). If your host does not replace the variable (Copilot CLI,
Antigravity, opencode), use the folder two levels above this `SKILL.md`; on opencode the command
also passes `Plugin root: <path>`, and `references/opencode.md` in that folder has the specifics.
Always pass absolute paths.

Reviews whether the change describes the right thing. Implementation readiness is a separate
step (`/egm-openspec:review-tasks`).

## Setup

1. Load the project configuration (`${CLAUDE_PLUGIN_ROOT}/references/project-config.md`,
   steps 1–5).
2. Pick the change: use the argument if given; otherwise run `openspec list --json`. If there is
   exactly one active change, use it; if there are several, ask which one.
3. Pick the mode: the argument `quick` or `full`; default `quick`.
4. Run `openspec validate <change>`. If it fails, stop: fix the format first.
5. Build the inputs (absolute paths):
   - Target: `openspec/changes/<change>/design.md`. If the change has no `design.md`, use
     `proposal.md` and say so.
   - Change context: `proposal.md` and every `specs/**/spec.md` of the change.
   - Project context: `contextFiles` and the glossary (if it exists).

## Rounds

Dispatch reviewers as described in `${CLAUDE_PLUGIN_ROOT}/references/goldfish-dispatch.md`
(`Mode: REVIEW`). Use only reviewers listed in `lenses.reviewSpec`.

| Round | Reviewers | Context | Standard |
|---|---|---|---|
| A. Zoom out | `egm-zoom-out`, `egm-inventive-catalyst` | change + project | zoom-out (catalyst: none) |
| B. Comprehension | `egm-comprehension` | **none** — it reads the target alone on purpose | none |
| C. Design critic | `egm-design` | change + project | feature-spec |
| D. Writing | `egm-style`, `egm-structural` | change + project | style: writing rules; structural: none |

Round D runs only if at least one of its reviewers is in `lenses.reviewSpec` (they are off by
default). See `goldfish-dispatch.md` for why each one gets that standard.

- **quick** (default): run A, B, C and D in one parallel message, then resolve once. Cheaper, but a
  reviewer may flag something that another round's fix would have removed.
- **full**: run A -> resolve -> B -> resolve -> C -> resolve -> a second zoom-out round (A with
  `egm-zoom-out` only) -> resolve -> D -> resolve. D comes last because wording changes after every
  other round. Use it for changes with high risk.

Round B tests whether `design.md` explains itself. Findings such as "term X is not defined" are
the point: answer them with the glossary or with a sentence in the file, not by passing context.

## Resolve

After each resolve point, follow `${CLAUDE_PLUGIN_ROOT}/references/resolve.md`. Save the raw
outputs and the resolution files under `<artifactDir>/<change>/`, with the round letter as prefix.

## Close

Report the totals, run `openspec validate <change>`, and offer the next step:
`/egm-openspec:review-tasks <change>` (opencode: `/egm-openspec-review-tasks <change>`).
