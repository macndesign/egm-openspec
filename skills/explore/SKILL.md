---
name: explore
description: Explore an idea with the codebase in hand, then stress-test the agreed hypothesis with EGM Goldfish reviewers in BRAINSTORM mode, before an OpenSpec proposal exists.
disable-model-invocation: true
---

# Explore with Goldfish

**Plugin root.** `${CLAUDE_PLUGIN_ROOT}` below is the folder of this plugin (the one that contains
`skills/`, `agents/` and `references/`). If your host does not replace the variable (Copilot CLI,
Antigravity, opencode), use the folder two levels above this `SKILL.md`; on opencode the command
also passes `Plugin root: <path>`, and `references/opencode.md` in that folder has the specifics.
Always pass absolute paths.

Two phases, in this order. Do not mix them: phase 1 is open and curious; phase 2 is adversarial
and runs without your context.

Load the project configuration first (`${CLAUDE_PLUGIN_ROOT}/references/project-config.md`,
steps 1–5). Talk to the user in the chat language.

## Phase 1 — Explore (you, with full context)

1. Take the stance of OpenSpec explore mode: think with the user, read the code, do not implement.
   If the project has an OpenSpec explore skill or command (for example
   `.claude/skills/openspec-explore/SKILL.md`, `.github/skills/openspec-explore/SKILL.md`, or
   `.agents/skills/openspec-explore/SKILL.md`), read it and follow its stance and guardrails.
2. Ask one focused question at a time. Check facts in the code before you ask the user. Build
   toward these items:
   - the problem and who has it;
   - the expected result, as one or more WHEN/THEN statements;
   - in scope and out of scope;
   - hard constraints (contract, deadline, flag, platform);
   - decisions already made, and alternatives already rejected, with the reason.
3. Keep a running record of confirmed decisions, proposed defaults, and open questions in the chat.
   Silence is not acceptance.

## Readiness gate

4. When the items above are clear, write `<artifactDir>/<slug>/hypothesis.md` in the chat language,
   one page at most, with these sections: Problem, Expected result, Scope, Out of scope,
   Constraints, Decisions, Rejected alternatives, Open questions. `<slug>` is a short kebab-case name.
5. Show the path and ask one question: review the hypothesis with Goldfish now, or keep exploring.
   Do not spawn any reviewer before the user says yes. If the run is non-interactive (read the
   "Non-interactive runs" section of `${CLAUDE_PLUGIN_ROOT}/references/project-config.md`), stop
   here.

## Phase 2 — Goldfish (no context)

6. Spawn the reviewers in `lenses.brainstorm` in parallel, following
   `${CLAUDE_PLUGIN_ROOT}/references/goldfish-dispatch.md`, with `Mode: BRAINSTORM`,
   `Target: <hypothesis.md>`, the `contextFiles`, and `Standard: none`.
7. Save each raw output to `<artifactDir>/<slug>/brainstorm-<reviewer>.md`.
8. Merge the findings. Write `<artifactDir>/<slug>/brainstorm-summary.md` in the chat language with:
   - findings that change scope or a decision (first);
   - risks to carry into `design.md`;
   - reuse opportunities found in the code;
   - findings you reject, with the reason.
9. In chat, show the 3 findings with the most impact and ask how to handle each one (change the
   hypothesis, carry it as a risk, or reject it).

## Close

10. Update `hypothesis.md` with the user's answers. Repeat phase 2 only if the user asks.
11. Offer the next step: create the OpenSpec change from the hypothesis with the OpenSpec propose
    workflow. Resolve its form, and start it if the user agrees, as described in
    `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`. When you run it, give it `hypothesis.md` and
    `brainstorm-summary.md` as input, and tell it to carry the rejected alternatives and the
    risks into `design.md`. The OpenSpec change is the only artifact that goes into the
    repository; the files under `artifactDir` stay disposable.
