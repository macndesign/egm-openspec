# Triage criteria

The triage decides how much process a request needs. It recommends; it never starts the flow.

## Generic criteria

Check each criterion **in the code and the OpenSpec folder**, not only in the prompt text. A
criterion counts only when you can name the evidence (a file, a folder, a missing endpoint, a
missing definition).

| Id | Criterion | How to check |
|---|---|---|
| `rules` | One rule with several variants (per customer type, status, region, plan, role...) | The prompt or the related code has branches by variant; or the request names variants |
| `contract` | External contract new or undefined (API, event, schema) | Search for the client, endpoint, factory or type. Missing or marked as mock counts |
| `breadth` | More than one screen, flow or module changes | Count the top-level feature folders the change would touch |
| `shared` | Shared code changes (layout, navigation, global store, design system, base classes) | The files to touch are imported by many modules |
| `vague` | The expected result is not clear | You cannot write one testable WHEN/THEN scenario from the prompt |

Add the project criteria from `triage.extraCriteria` in `.egm-openspec.yaml`. Treat them like the
generic ones: each needs evidence.

## Paths

| Path | Id | When |
|---|---|---|
| Direct | `direct` | Bug fix in one place, rename, visual tweak, test, docs, question. No new behaviour |
| OpenSpec | `openspec` | New or changed behaviour with 0–1 criteria |
| OpenSpec + review | `openspec-review` | 2 criteria |
| Full flow | `full` | 3 or more criteria, or `vague` is true |

Tie-break: when the evidence is not clear between two paths, recommend the heavier one and say why.
A false "direct" costs more than one extra review.

An OpenSpec change for this work may already exist (`openspec list --json`). If it does, recommend
the next step for that change instead of a new path (for example "run review-spec on
`<change>`"). If that next step is an OpenSpec workflow (propose, apply or archive), resolve its form as
below.

## Next step for each path

| Path | Next step |
|---|---|
| `direct` | Do the work in the normal way |
| `openspec` | propose, then apply, then archive |
| `openspec-review` | propose -> `/egm-openspec:review-spec` -> `/egm-openspec:review-tasks` -> apply -> archive |
| `full` | `/egm-openspec:explore` -> propose -> `/egm-openspec:review-spec` -> `/egm-openspec:review-tasks` -> apply -> archive |

`propose`, `apply` and `archive` are OpenSpec workflows, not command names. Before you show or start one,
resolve its form with `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`.

On opencode, the plugin commands use hyphens (`/egm-openspec-explore`,
`/egm-openspec-review-spec`, `/egm-openspec-review-tasks`), and the OpenSpec workflows are skills
(`openspec-propose`, `openspec-apply-change`, `openspec-archive-change`).
