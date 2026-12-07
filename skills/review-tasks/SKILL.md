---
name: review-tasks
description: Review an OpenSpec change's tasks for implementation readiness with EGM Goldfish reviewers (implementation readiness, codebase details), then resolve the findings in the project language.
disable-model-invocation: true
argument-hint: "[change-name]"
---

# Review tasks

**Plugin root.** `${CLAUDE_PLUGIN_ROOT}` below is the folder of this plugin (the one that contains
`skills/`, `agents/` and `references/`). If your host does not replace the variable (Copilot CLI,
Antigravity, opencode), use the folder two levels above this `SKILL.md`; on opencode the command
also passes `Plugin root: <path>`, and `references/opencode.md` in that folder has the specifics.
Always pass absolute paths.

Reviews whether someone (a person or an agent) can implement the change from `tasks.md` without
guessing.

## Setup

1. Load the project configuration (`${CLAUDE_PLUGIN_ROOT}/references/project-config.md`,
   steps 1–5).
2. Pick the change as in `review-spec` (argument, or the only active change, or ask).
3. Run `openspec validate <change>`. If it fails, stop.
4. Build the inputs (absolute paths):
   - Target: `openspec/changes/<change>/tasks.md`. The whole file is the implementation plan. Tell
     the reviewers so: OpenSpec task files have no "Implementation Plan" heading.
   - Change context: `design.md`, `proposal.md`, every `specs/**/spec.md` of the change.
   - Project context: `contextFiles`, the glossary, and, when the change touches a feature area
     that has a similar existing feature, the folder of that feature as a reference for patterns.
     Ask the user which folder if it is not clear. One folder at most.

## Round

Dispatch the reviewers in `lenses.reviewTasks` in parallel, as described in
`${CLAUDE_PLUGIN_ROOT}/references/goldfish-dispatch.md` (`Mode: REVIEW`, standard
implementation-readiness). Add this to the Notes of the prompt:

```
- Check each task against the code: do the files, types, endpoints and patterns it names exist?
- Flag tasks that are too large for one commit, tasks with hidden order dependencies, and spec
  scenarios that no task covers.
```

## Resolve and close

Follow `${CLAUDE_PLUGIN_ROOT}/references/resolve.md`. Then run `openspec validate <change>` and
offer the next step: the OpenSpec apply workflow for `<change>`, in the form resolved with
`${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`. Keep the `<change>` argument on the form
you show.
