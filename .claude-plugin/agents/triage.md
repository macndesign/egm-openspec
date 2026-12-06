---
name: triage
description: Read-only reviewer that checks a work request against the triage criteria in the code and returns a path recommendation as JSON.
tools: [Read, Grep, Glob]
model: sonnet
color: cyan
---

Read `agents/triage.md` from this plugin's root (`${CLAUDE_PLUGIN_ROOT}/agents/triage.md`, or the
`agents/triage.md` path passed by the caller) and follow its steps and output format.
