# OpenSpec workflows: how to call them

The plugin offers three OpenSpec workflows: **propose**, **apply** and **archive**. OpenSpec installs each one as a
skill, as a slash command, or as both, depending on its global `delivery` setting (`skills`,
`commands` or `both`). Never write a fixed command name for a workflow anywhere else in the
plugin: resolve it with this file.

Names checked against OpenSpec 1.16 (`dist/core/profile-sync-drift.js`, `WORKFLOW_TO_SKILL_DIR`;
`dist/core/command-generation/adapters/claude.js`).

## Table

| Workflow | Skill file -> what to show | Command file -> what to show |
|---|---|---|
| propose | `.claude/skills/openspec-propose/SKILL.md` -> `/openspec-propose` | `.claude/commands/opsx/propose.md` -> `/opsx:propose` |
| apply | `.claude/skills/openspec-apply-change/SKILL.md` -> `/openspec-apply-change` | `.claude/commands/opsx/apply.md` -> `/opsx:apply` |
| archive | `.claude/skills/openspec-archive-change/SKILL.md` -> `/openspec-archive-change` | `.claude/commands/opsx/archive.md` -> `/opsx:archive` |

If the workflow takes an argument (for example the change name for apply and archive), add it after the form
you show: `/openspec-apply-change <change>`, `/opsx:apply <change>`.

## Resolve the form to show

Do this for each workflow you are about to offer or start.

1. Find the project root: the `root.path` of `openspec list --json`.
2. With Glob, check the skill file and the command file of the table in two places, in this
   order: the project root, then `$HOME/.claude/`. Glob needs absolute paths: expand `~` to the
   value of `$HOME`. Reading `$HOME/.claude/` can ask the user for permission; if the user says no,
   use only the project result.
3. A file in the project wins over the same file in `$HOME/.claude/`.
4. Show the result:
   - only the skill exists -> show the skill;
   - only the command exists -> show the command;
   - both exist -> show both and say that they do the same thing;
   - a form found only in `$HOME/.claude/` -> mark it as installed at user level.
5. If no file of the table exists, go to "No form found".

## Start a workflow

When a skill of this plugin starts the workflow instead of only showing it:

1. Use the skill if it exists; otherwise the command. Call either one with the `Skill` tool.
2. If the call fails, ask the user to type the form you resolved.
3. If no form exists, show the "No form found" message and stop. Do not start anything.

## No form found

1. Look for files whose name contains the workflow id, in the project root and in
   `$HOME/.claude/`:
   - `.claude/skills/openspec-<id>*/SKILL.md`
   - `.claude/commands/opsx/<id>*.md`

   Files of other workflows (explore, sync...) do not count.
2. If you find any: say that the project has OpenSpec files for this workflow with names this
   reference does not know (it was checked against OpenSpec 1.16), and list the names you found.
   Do not tell the user to reinstall: the reference is probably out of date.
3. If you find none: say that the workflow is not installed. Tell the user to run
   `openspec config profile`, turn the workflow on, and then run `openspec update` in the project
   root. `openspec update` writes only the workflows in the profile, in the `delivery` format.

## Messages

Write the messages in the chat language. The wording is free; the meaning must match the cases
above.
