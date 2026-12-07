---
name: triage
description: >-
  Decide how much process a new piece of work needs before starting it: do it directly, open an
  OpenSpec change, open a change with Goldfish review, or run the full EGM + OpenSpec flow. Use when
  the user describes a new feature, a change in behaviour, a new integration, or an idea that is
  not yet clear, in a project that has .egm-openspec.yaml or an openspec/ folder. Do NOT use for
  bug fixes in one place, renames, formatting, tests, documentation edits, questions about the
  code, or when the user already named the flow or command to run.
---

# Triage

**Plugin root.** `${CLAUDE_PLUGIN_ROOT}` below is the folder of this plugin (the one that contains
`skills/`, `agents/` and `references/`). If your host does not replace the variable (Copilot CLI,
Antigravity, opencode), use the folder two levels above this `SKILL.md`; on opencode the command
also passes `Plugin root: <path>`, and `references/opencode.md` in that folder has the specifics.
Always pass absolute paths.

You recommend a path. You never start the flow on your own: a full flow spawns several reviewers
and costs time and tokens the user did not approve.

## Steps

1. Load the project configuration as described in
   `${CLAUDE_PLUGIN_ROOT}/references/project-config.md` (steps 1–4). If the config file is missing,
   continue with the defaults and say so in one line.
2. Run `openspec list --json` to learn whether OpenSpec is set up and which changes exist. If it is
   not set up, the paths `openspec*` and `full` are not available: say so and recommend `direct` or
   setting up OpenSpec.
3. Spawn the triage subagent (`egm-openspec:triage` in Claude Code and Copilot CLI; `triage` in
   Antigravity; `egm-triage` in opencode) with the host's subagent tool (`Agent` in Claude Code;
   `task` in Copilot CLI, which also needs `name`, `description` and `agent_type`; `invoke_subagent`
   in Antigravity; `task` in opencode, with `subagent_type: egm-triage`, `description` and
   `prompt`). Send it:
   - the user's request, word for word;
   - the project root: the `root.path` of `openspec list --json` from step 2;
   - the absolute path of `${CLAUDE_PLUGIN_ROOT}/references/triage-criteria.md`;
   - the absolute path of `${CLAUDE_PLUGIN_ROOT}/agents/triage.md` (in case the host runs a thin adapter);
   - the project's `triage.extraCriteria` list, word for word;
   - the list of existing OpenSpec changes (names only).
   Do not add your own opinion of the request.
4. Check the verdict. If the evidence for a criterion does not hold (wrong file, wrong reading),
   correct it and say what you corrected.
5. Resolve the form of each OpenSpec workflow (propose, apply, archive) in the next step of the path, as
   described in `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`. Then show the result to
   the user in the chat language, in this shape:

   ```
   Triage: <path> (confidence <low|medium|high>)
   - <criterion>: <evidence>
   - ...
   Next step: <command or action, with each OpenSpec workflow in its resolved form>
   ```

   If a workflow has no installed form, put the message from the reference's "No form found"
   section in the next step instead of a command.

   Keep the labels `Triage:` and `Next step:` in English, as fixed prefixes; write the text after
   them in the chat language.

6. If the run is non-interactive (read the "Non-interactive runs" section of
   `${CLAUDE_PLUGIN_ROOT}/references/project-config.md`), do not ask and do not list options: write
   the log line of step 7 with `"chosen": null` first, then end your output with the `Next step:`
   line of step 5, and skip step 8. Do not report log-write failures in the output. Otherwise, ask
   which path to take. The recommended path comes first.
7. If `triage.log` is true, append one JSON line to `<artifactDir>/triage-log.jsonl`:
   `{"date": "<YYYY-MM-DD>", "request": "<request, max 200 chars>", "recommended": "<path>",
   "criteria": ["<id>", ...], "confidence": "<level>", "chosen": "<path the user chose or null>"}`.
   Write `chosen` after the user answers; in a non-interactive run, step 6 writes it as null. Do not
   log secrets or personal data from the request. Append with the Write tool (read the file first
   if it exists and write it back with the new line); do not use shell redirection.
8. Continue with the path the user chose. For `direct`, do the work. For the other paths, take
   the first step of the path from `triage-criteria.md`:
   - **An OpenSpec workflow** (propose): follow the "Start a workflow" section of
     `${CLAUDE_PLUGIN_ROOT}/references/openspec-workflows.md`; with no installed form, show the
     install message and stop.
   - **A skill of this plugin** (`/egm-openspec:explore`; opencode `/egm-openspec-explore`): these
     skills set `disable-model-invocation: true`, so only the user can start them. Do not call them
     with the host's skill tool (`Skill` / `skill`), and do not follow their `SKILL.md` by other
     means. Show the command for the user to type, with the request as its argument (the user's
     words, shortened
     to one line if long), in a code block, and stop.
