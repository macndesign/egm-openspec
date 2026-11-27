---
name: init
description: Set up the egm-openspec plugin in the current project (config file, language, glossary, ignore rule).
disable-model-invocation: true
---

# Init

Set up this project for the egm-openspec flow. Ask before every write. Never run `openspec init`.

## Steps

1. **Check prerequisites.**
   - Run `openspec list --json`. If `root` is null, tell the user that OpenSpec is not set up here
     and stop. Setting it up is the user's decision (`openspec init`).
   - Check that the EGM plugin is available: the subagent types `egm:egm-zoom-out` and the others
     must be listed among the agents you can spawn. If they are not, tell the user how to install
     EGM (see `${CLAUDE_PLUGIN_ROOT}/references/project-config.md`, step 5) and stop.
2. **Existing config.** If `.egm-openspec.yaml` exists, show its content and ask whether to keep it
   or update fields. Do not overwrite it without a yes.
3. **Language.** Read `openspec/config.yaml`. If its `context` or `rules` name a language, propose
   that one. Otherwise propose `en-US`. Ask the user to confirm or give another BCP 47 tag (for
   example `pt-BR`, `es-ES`). Do not decide alone.
4. **Context files.** Look for `CLAUDE.md`, `AGENTS.md`, and project guides at the root. Propose the
   ones that describe architecture and conventions as `contextFiles`. Keep the list short (3 files
   or fewer): every Goldfish reads all of them.
5. **Glossary.** If the glossary path does not exist, offer to create it from
   `${CLAUDE_PLUGIN_ROOT}/references/glossary.template.md`, with the headings translated to the
   project language. Offer to fill in 5–10 candidate terms found in the code and OpenSpec files,
   each marked `<!-- confirm -->` for the user to check.
6. **Writing rules.** Say whether `${CLAUDE_PLUGIN_ROOT}/references/writing-rules.<language>.md`
   exists. If it does not, say that only the glossary rule applies with `writingRules: auto`.
   Offer to show the rules that could go into `openspec/config.yaml` (`rules.specs`,
   `rules.tasks`) so OpenSpec also follows them. Edit `openspec/config.yaml` only with a yes.
7. **Write the config.** Copy `${CLAUDE_PLUGIN_ROOT}/references/config.template.yaml` to
   `.egm-openspec.yaml` with the confirmed values.
8. **Ignore rule.** If `artifactDir` is not in `.gitignore`, offer to add it.
9. **Report.** List the files created or changed. Do not commit. Suggest the next step: describe a
   piece of work and let the `triage` skill classify it, or run `/egm-openspec:triage <request>`.
