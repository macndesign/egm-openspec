---
name: init
description: Set up the egm-openspec plugin in the current project (config file, languages, glossary, ignore rule).
disable-model-invocation: true
---

# Init

**Plugin root.** `${CLAUDE_PLUGIN_ROOT}` below is the folder of this plugin (the one that contains
`skills/`, `agents/` and `references/`). If your host does not replace the variable (Copilot CLI,
Antigravity, opencode), use the folder two levels above this `SKILL.md`; on opencode the command
also passes `Plugin root: <path>`, and `references/opencode.md` in that folder has the specifics.
Always pass absolute paths.

Set up this project for the egm-openspec flow. Ask before every write. Never run `openspec init`.

## Steps

1. **Check prerequisites.**
   - Run `openspec list --json`. If `root` is null, tell the user that OpenSpec is not set up here
     and stop. Setting it up is the user's decision (`openspec init`).
   - Check that the EGM plugin is available: the subagent types `egm:egm-zoom-out` (Claude Code,
     Copilot CLI) or `egm-zoom-out` (Antigravity, opencode) and the others must be listed among the
     agents you can spawn. If they are not, tell the user how to install EGM (see
     `${CLAUDE_PLUGIN_ROOT}/references/project-config.md`, step 5) and stop.
2. **Existing config.** If `.egm-openspec.yaml` exists, show its content and ask whether to keep it
   or update fields. Do not overwrite it without a yes.
3. **Language.** Read `openspec/config.yaml`. If its `context` or `rules` name a language, propose
   that one. Otherwise propose `en-US`. Ask the user to confirm or give another BCP 47 tag (for
   example `pt-BR`, `es-ES`). Do not decide alone. Then ask whether chat messages use the same
   language. If the project instructions show that the team talks in another language (for
   example instructions written in Portuguese, artifacts in English), propose that one as
   `chatLanguage`. Leave `chatLanguage` empty when it is the same as `language`.
4. **Context files.** Look for `CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, and project guides at the root. Propose the
   ones that describe architecture and conventions as `contextFiles`. Keep the list short (3 files
   or fewer): every Goldfish reads all of them.
5. **Glossary.** If the glossary path does not exist, offer to create it from
   `${CLAUDE_PLUGIN_ROOT}/references/glossary.template.md`, with the headings translated to the
   project language. Offer to fill in 5–10 candidate terms found in the code, the UI texts and the
   OpenSpec files, each with Status `to confirm` (translated). Point out pairs of terms that people
   are likely to mix up (for example two words for the same concept in the UI texts).
6. **Writing rules.** Say whether `${CLAUDE_PLUGIN_ROOT}/references/writing-rules.<language>.md`
   exists. If it does not, say that only the glossary rule applies with `writingRules: auto`.
   If it exists, show its section "Rules for openspec/config.yaml" as a YAML snippet and ask
   whether to add it to `openspec/config.yaml`, merged with the rules already there (keep existing
   rules, do not add duplicates). Edit `openspec/config.yaml` only with a yes.
7. **Project triage criteria.** Look for signals of project-specific complexity and propose 1–3
   entries for `triage.extraCriteria`, each one checkable in the code. Sources: the project
   instructions (external API layer, feature flag conventions, multi-tenant or multi-brand
   switches), the folder structure, and existing OpenSpec changes (what made them complex). For
   each proposal, show the evidence (file or pattern). Write only the entries the user confirms;
   an empty list is a valid answer.
8. **Write the config.** Copy `${CLAUDE_PLUGIN_ROOT}/references/config.template.yaml` to
   `.egm-openspec.yaml` with the confirmed values. Translate the template comments to the chat
   language; keep the keys and values as they are.
9. **Ignore rule.** If `artifactDir` is not in `.gitignore`, offer to add it.
10. **Report.** List the files created or changed. Do not commit. Suggest the next step: describe a
   piece of work and let the `triage` skill classify it, or run `/egm-openspec:triage <request>`.
