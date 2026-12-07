# Dispatching EGM Goldfish reviewers

This plugin uses the EGM reviewer **subagents** directly. It never calls EGM **skills**: they set
`disable-model-invocation: true`, and reading their `SKILL.md` from the plugin cache ties this plugin
to one EGM version.

## Rules

1. Spawn one subagent per reviewer with the host's subagent tool (`Agent` in Claude Code, `task` in
   Copilot CLI and opencode, `invoke_subagent` in Antigravity).
   - Claude Code and Copilot CLI: the subagent type is `egm:<reviewer>`, for example
     `egm:egm-zoom-out`. On Copilot CLI the EGM adapter agents need the absolute EGM package root
     in the prompt (see "Resolving the EGM plugin root"); add the line
     `EGM package root: <absolute path>` to the template.
   - Antigravity (`agy`): the subagent `TypeName` has no `egm:` prefix — pass `<reviewer>` directly,
     for example `egm-zoom-out`, with a distinct `Role` (2–5 words, e.g. `"Zoom Out Reviewer"`),
     `Model: "inherit"`, `Workspace: "inherit"`, and the template in `Prompt`.
   - opencode: call `task` with `subagent_type: <reviewer>` (no prefix, e.g. `egm-zoom-out`),
     `description`, and `prompt`. Omit `task_id`; a `task` call with `task_id` resumes a reviewer.
2. Spawn all reviewers of one round in a single message (parallel tool calls), so they run in
   parallel.
3. Never fork the conversation into a reviewer and never resume a previous reviewer. Each review
   starts fresh.
4. Pass only: the mode, the target path, the context file paths, the standard (if any), and the
   question. Do not pass your own opinion of the change, the chat history, or the triage verdict.
   A Goldfish that receives your conclusion tends to return it confirmed.
5. Pass **absolute** paths. Reviewers cannot open URLs.
6. Reviewers are read-only. Only you (the main agent) write files.

## Prompt template

Send this text, in English, with the placeholders filled:

```
Mode: <BRAINSTORM | REVIEW>
Target: <absolute path of the file to review>
Context files (read them to learn the project baseline; do not review them):
- <absolute path>
- ...
Standard: <absolute path of the EGM standard (see "Resolving the EGM plugin root"); or the
          absolute path of a project file; or "none">
Scope: <"whole file" or a description>
Notes:
- The project writes its artifacts in <language>. Review the content; do not report the language
  itself as a problem.
- OpenSpec format: requirements use SHALL/MUST and scenarios use WHEN/THEN. Treat that structure as
  intended.
Return your findings in the output format of your persona. If you cannot read the target or a
required standard, say so and stop.
```

## Standards

Paths under `resources/` in the table are relative to the EGM plugin root. Pass the reviewer the
absolute path, resolved as described below. Pass the other paths as absolute paths too.

### Resolving the EGM plugin root

`${CLAUDE_PLUGIN_ROOT}` is the root of this plugin, not of EGM. Resolve the EGM root once per run,
before the first round:

1. Resolve the path by host:
   - Claude Code: run `claude plugin list --json` and take the `installPath` of the enabled entry
     whose `id` starts with `egm@`. If more than one is enabled, take the one with `scope` `local`,
     then `project`, then `user`.
   - Copilot CLI: `copilot plugin list` shows no path. Look in `$HOME/.copilot/installed-plugins/`
     for the folder of the `egm` plugin (a direct install lands in `_direct/google--elephant-goldfish-model-*`),
     or use the `--plugin-dir` path it was loaded from. Take the folder that contains
     `agents/zoom_out.md` and `resources/document_standards/`. A reviewer on Copilot
     CLI cannot continue without this root, so if you cannot resolve it, stop and tell the user.
   - Antigravity (`agy`): run `agy plugin list --json` and take the `path` of the enabled entry
     whose `name` is `"egm"`. If `agy plugin list --json` fails (for example due to sandbox
     restrictions on `~/.gemini/config/`, or in Antigravity App/IDE), check
     `$HOME/.gemini/config/plugins/egm`. Take the folder that contains
     `resources/document_standards/`.
   - opencode: read the `EGM bundle root: <path>` line of the `egm-openspec` agent prompt, or
     `egm_bundle` in the install's `installation.json`. Both are written when this plugin's
     installer gets `--egm-config`. If the line says "not configured", the reviewers are not
     registered: stop and tell the user (see `references/opencode.md`). The opencode reviewers deny
     reads outside the project and the EGM bundle, so `egm-style` cannot read a writing-rules file
     that lives in this plugin or elsewhere; copy the rules into the project (or the EGM bundle)
     before using `egm-style`.
2. Join each standard to it (`<installPath>/resources/document_standards/zoom-out-standard.md`) and
   check that the file exists.
3. If the command fails, no enabled `egm@` entry exists, or the file is missing, pass the table
   value as it is (`resources/document_standards/...`) and write
   `Standard (relative to your own plugin root):` instead of `Standard:`. The reviewer resolves it.

Use the resolved root only to locate the standards. Never read EGM skill files from it.

| Reviewer | Standard |
|---|---|
| `egm-zoom-out` (REVIEW) | `resources/document_standards/zoom-out-standard.md` |
| `egm-design` (REVIEW) | `resources/document_standards/feature-spec-standard.md` |
| `egm-implementation-readiness` | `resources/document_standards/implementation-readiness-standard.md` |
| `egm-codebase-details` (tasks) | `resources/document_standards/implementation-readiness-standard.md` |
| `egm-style` (REVIEW) | the writing rules file resolved in `project-config.md` step 3; none if there is no file |
| `egm-structural` (REVIEW) | none (see below) |
| BRAINSTORM mode, any reviewer | none |

### `egm-style` and `egm-structural`

They are off by default. To use them, add them to `lenses` in `.egm-openspec.yaml`.

- **`egm-style`** checks hyperbole, filler, subjective judgments and claims that go beyond their
  evidence. These checks do not depend on the language. Its examples are in English, so give it the
  project's writing rules as its standard: then it reviews against the project's rules, not its own
  taste. Reject findings that only ask for a phrasing that sounds like English.
- **`egm-structural`** in REVIEW mode compares the document with the section layout of its
  standard. Never give it an EGM standard: OpenSpec files do not follow EGM layouts, and every
  missing EGM section would come back as a finding. With no standard it checks only the heading
  hierarchy and the Markdown. In BRAINSTORM mode it reviews tech debt and coupling, which does not
  depend on the language or the format.

## Saving the findings

Write each reviewer's raw output to `<artifactDir>/<change-or-slug>/<round>-<reviewer>.md`
before you summarize it. The raw file lets the user check your summary against the source.
