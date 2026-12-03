# Resolving Goldfish findings

Use this procedure after every review round. You are the Elephant: you have the context the
Goldfish lack, so you judge each finding. You do not accept findings by default.

## 1. Merge and classify

1. Read every raw findings file of the round.
2. Merge findings that point at the same problem. Keep the reviewer names of each merged item.
3. Drop findings that only ask for EGM's own document template (sections the OpenSpec format does
   not have). Count them and say how many you dropped and why.
4. Classify each remaining finding:
   - **FIX**: real problem, you can write the edit.
   - **ASK**: real problem, but only the user can decide (business rule, scope, product choice).
   - **REJECT**: wrong, out of scope, or conflicts with the project rules. Give the reason.
5. Sort by severity (Blocker, Major, Nit).

## 2. Show the list to the user

Write the merged list to `<artifactDir>/<change>/<round>-resolution.md`, then show a short numbered
summary in chat in the chat language:

```
<n>. [<Severity>] <one-line problem> — <FIX | ASK | REJECT> — <file:section>
```

For each FIX, show the proposed edit (old text -> new text) in the resolution file, not in chat.

Ask the user which items to apply. Accept answers such as "all FIX", "1, 3, 5", "none". Silence is
not a yes. If the run is non-interactive (read the "Non-interactive runs" section of
`${CLAUDE_PLUGIN_ROOT}/references/project-config.md`), apply nothing and stop after writing the
resolution file.

## 3. Apply

1. Edit only the files of the change (`openspec/changes/<change>/...`) and, with an explicit yes,
   the glossary.
2. Write every edit in `language` and follow the writing rules (see `project-config.md`).
3. Keep OpenSpec keywords in English.
4. When an edit changes a decision in `design.md`, check the specs and tasks that depend on it and
   list the ones that now disagree. Fix them only with the user's yes.
5. For each REJECT or ASK the user decided against, add one line to the `Risks / Trade-offs` or
   `Open Questions` section of `design.md` (use the section names already in the file), in
   `language`, if the user agrees. This keeps the reason in the repository.
6. Run `openspec validate <change>` and show the result. If it fails, fix the format problem and run
   it again.

## 4. Report

Say in two or three lines: how many items were applied, rejected, and left open, and which files
changed. Do not commit. Suggest a commit message that follows the project's commit convention.
