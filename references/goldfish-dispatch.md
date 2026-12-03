# Dispatching EGM Goldfish reviewers

This plugin uses the EGM reviewer **subagents** directly. It never calls EGM **skills**: they set
`disable-model-invocation: true`, and reading their `SKILL.md` from the plugin cache ties this plugin
to one EGM version.

## Rules

1. Spawn one subagent per reviewer with the `Agent` tool. The subagent type is `egm:<reviewer>`,
   for example `egm:egm-zoom-out`.
2. Spawn all reviewers of one round in a single message, so they run in parallel.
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
Standard: <path of the EGM standard, relative to your own plugin root; or the absolute path of a
          project file; or "none">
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

Paths under `resources/` are relative to the EGM plugin root; the reviewer resolves them. Pass the
other paths as absolute paths.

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
