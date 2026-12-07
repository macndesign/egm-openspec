# Loading the project configuration

Every skill in this plugin starts by loading the project configuration. Follow these steps exactly.
The section "Non-interactive runs" at the end applies to every skill, whatever range of steps it
loads.

## 1. Find the config file

Read `.egm-openspec.yaml` at the project root (the current working directory).

- If it does not exist, tell the user to run `/egm-openspec:init` first and stop. Exception: the
  `triage` skill may continue with the defaults below, and must say that it used defaults.
- Defaults (same as `${CLAUDE_PLUGIN_ROOT}/references/config.template.yaml`):
  `language: en-US`, `chatLanguage` empty, `artifactDir: .egm`, `glossary: openspec/glossary.md`, `writingRules: auto`,
  `contextFiles: [CLAUDE.md]`, lenses as in the template, `triage.log: true`, `triage.extraCriteria: []`.

## 2. Resolve the language

`language` and `chatLanguage` are the only sources of truth for the output language. Do not guess
either from other files.

- **Artifact language** = `language`.
- **Chat language** = `chatLanguage` if it is set and not empty; otherwise `language`.

Apply them as follows:

| Output | Language |
|---|---|
| Messages to the user in chat | chat language |
| Text written into OpenSpec artifacts (proposal, design, specs, tasks) and the glossary | artifact language (`language`) |
| OpenSpec format keywords (`SHALL`, `MUST`, `WHEN`, `THEN`, `## ADDED Requirements`, etc.) | always English, as the OpenSpec format requires |
| Prompts sent to EGM Goldfish subagents | English (the personas are written in English) |
| Goldfish findings saved under `artifactDir` | whatever the Goldfish returns; these files are disposable |
| Working notes the user reads under `artifactDir` (hypothesis, brainstorm summary, resolution list) | chat language |

The EGM personas tell reviewers to write in plain English. That rule applies to their reports only.
When you, the main agent, turn a finding into an edit, write the edit in `language`.

If `openspec/config.yaml` has `rules` that name a language different from `language`, stop and show
the conflict to the user. Do not pick one silently.

## 3. Resolve the writing rules

- `writingRules: auto` -> use `${CLAUDE_PLUGIN_ROOT}/references/writing-rules.<language>.md` if it
  exists. Otherwise use only the glossary rule.
- `writingRules: none` -> use only the glossary rule.
- Any other value -> treat it as a path relative to the project root.

Glossary rule (always on when the glossary file exists): use each domain term only with the meaning
in the glossary. If an artifact needs a term that is not in the glossary, list it to the user as a
candidate entry. Do not add it to the glossary without the user's yes.

## 4. Resolve the artifact directory

`artifactDir` holds disposable files. Create it if needed. Never put OpenSpec artifacts there.
If `artifactDir` is not in `.gitignore`, warn the user once per session; do not edit `.gitignore`
outside `/egm-openspec:init`.

## 5. Check prerequisites (only for skills that need them)

- OpenSpec: run `openspec list --json`. A non-null `root` means the project uses OpenSpec. A null
  root means it does not: stop and tell the user. Never run `openspec init` yourself.
- EGM: the Goldfish subagent types are `egm:<name>` in Claude Code and Copilot CLI (for example
  `egm:egm-zoom-out`), and `<name>` without prefix in Antigravity and opencode (for example
  `egm-zoom-out`). If spawning one fails because the type does not exist, stop and tell the user to
  install the EGM plugin:
  - Claude Code: `claude plugin marketplace add google/elephant-goldfish-model` and
    `claude plugin install egm@egm`.
  - Copilot CLI: `copilot plugin install google/elephant-goldfish-model` (the EGM Copilot adapter is
    experimental; its checkout must stay on disk).
  - Antigravity (`agy`): `agy plugin install https://github.com/google/elephant-goldfish-model` (or
    `/plugin` in Antigravity App / IDE).
  - opencode: run the EGM opencode adapter (`adapters/opencode/install.py` in the EGM checkout) and
    pass its `opencode.json` to this plugin's installer with `--egm-config`. The EGM opencode
    adapter is experimental; see `${CLAUDE_PLUGIN_ROOT}/references/opencode.md`. If the
    `egm-openspec` agent prompt says "EGM bundle root: not configured", Goldfish is unavailable.

## Non-interactive runs (session, not configuration)

This section is about the current session, not about `.egm-openspec.yaml`.

- The run is **non-interactive** when the question tool is not available: `AskUserQuestion` in
  Claude Code, `ask_user` in Copilot CLI, `ask_question` in Antigravity (`agy`), `question` in
  opencode. It is neither in your list of tools nor in the list of deferred tools (the ones tool
  search loads) that the session shows. Look at both lists; you do not need to call tool search.
  (Copilot CLI with `--no-ask-user` removes `ask_user`; `opencode run` may omit `question`.)
- In a non-interactive run, nobody can answer a question. Do not ask; follow the non-interactive
  rule of the skill or reference you are running.
- Checked on Claude Code 2.1.335, where `claude -p` has no `AskUserQuestion`. On Antigravity CLI
  1.5.25, `agy -p` keeps `ask_question` in the tool list, so `ask_question` alone does not mark
  `agy -p` as non-interactive. After a Claude Code upgrade, check again with:
  `claude -p -- "Answer only yes or no: is a tool named AskUserQuestion in your list of available tools right now?"`
