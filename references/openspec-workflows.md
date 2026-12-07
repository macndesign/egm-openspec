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

### Other tool folders

The table lists the Claude Code paths. OpenSpec writes the same skills to the folder of each tool
the project uses; the plugin must look in all of them, because a user on Copilot CLI has no
`.claude/`. In every row below, `<skills>` replaces `.claude/skills` in the skill file column.

| Tool | Skill folder | Command file | Form to show |
|---|---|---|---|
| Claude Code | `.claude/skills/` | `.claude/commands/opsx/<id>.md` | `/opsx:<id>` |
| GitHub Copilot | `.github/skills/` (also `.agents/skills/`) | `.github/prompts/opsx-<id>.prompt.md` | `/opsx-<id>` |
| Antigravity | `.agents/skills/` (legacy `.agent/skills/`) | `.agents/workflows/opsx-<id>.md` | `/opsx-<id>` |
| opencode | `.claude/skills/` or `.agents/skills/` | none (opencode does not read `.claude/commands/opsx`) | skill id: `openspec-<name>` |

The skill name is the same everywhere (`openspec-propose`, `openspec-apply-change`,
`openspec-archive-change`), so `/openspec-<name>` stays valid. The Copilot command form is
unchecked on Copilot CLI: show it as "prompt file `opsx-<id>`" if the user cannot run it. The user-level
folders are `$HOME/.claude/`, `$HOME/.copilot/` (Copilot CLI does not read `$HOME/.claude/`), and
`$HOME/.gemini/config/` (Antigravity). opencode reads skills from `.claude/skills/` and
`.agents/skills/` in the project and in the home folder; show the skill form as `@openspec-<name>`
(for example `@openspec-propose`).

## Resolve the form to show

Do this for each workflow you are about to offer or start.

1. Find the project root: the `root.path` of `openspec list --json`.
2. Check the skill file and the command file of the tables (with Glob or file search) in two places,
   in this order: the project root, then the user folder (`$HOME/.claude/`, `$HOME/.copilot/`, and
   `$HOME/.gemini/config/`). Expand `~` to the value of `$HOME` for absolute paths. Reading the
   user folder can ask the user for permission; if the user says no, use only the project result.
3. A file in the project wins over the same file in the user folder.
4. Show the result:
   - only the skill exists -> show the skill;
   - only the command exists -> show the command;
   - both exist -> show both and say that they do the same thing;
   - a form found only in the user folder -> mark it as installed at user level.
5. If no file of the table exists, go to "No form found".

## Start a workflow

When a skill of this plugin starts the workflow instead of only showing it:

1. Use the skill if it exists; otherwise the command.
   - Claude Code and Copilot CLI: call either one with the host's skill tool (`Skill` in Claude
     Code, `skill` in Copilot CLI).
   - Antigravity (`agy`): there is no skill tool; read the resolved `SKILL.md` or workflow file with
     `read_file` and follow its instructions.
   - opencode: call the `skill` tool with the skill ID (`openspec-<name>`); if it is not available,
     read the resolved `SKILL.md` and follow it.
2. If the call or read fails, ask the user to type the form you resolved.
3. If no form exists, show the "No form found" message and stop. Do not start anything.

## No form found

1. Look for files whose name contains the workflow id, in the project root and in the user folders
   (`$HOME/.claude/`, `$HOME/.copilot/`, `$HOME/.gemini/config/`):
   - `.claude/skills/openspec-<id>*/SKILL.md`, `.github/skills/openspec-<id>*/SKILL.md`,
     `.agents/skills/openspec-<id>*/SKILL.md`, and `.agent/skills/openspec-<id>*/SKILL.md`
   - `.claude/commands/opsx/<id>*.md`, `.github/prompts/opsx-<id>*.prompt.md`, and
     `.agents/workflows/opsx-<id>*.md`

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
