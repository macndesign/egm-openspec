# Writing rules (en-US)

A subset of rules inspired by ASD-STE100 (Simplified Technical English). This is **not** STE100
compliance: there is no approved-word dictionary here. The project glossary takes its place for
domain terms. Check the ASD-STE100 specification before you claim compliance.

Apply these rules to OpenSpec artifacts. Strength depends on the file:

| File | Rules that apply |
|---|---|
| `specs/**/spec.md` | All rules |
| `tasks.md` | R1, R2, R3, R5, R6 |
| `proposal.md`, `design.md` | R1 and R6 only (these files explain reasons; long sentences are allowed) |

## Rules

- **R1. One term, one meaning.** Use domain terms only as the glossary defines them. Do not use
  synonyms for the same thing.
- **R2. One idea per sentence.** In procedures and scenarios, use one instruction or one condition
  per sentence. Aim for 20 words or fewer.
- **R3. Active voice with an explicit actor.** Write "The system shows the plan" or "The user
  selects the plan", not "The plan is shown".
- **R4. No vague words in requirements.** Do not use "appropriate", "as needed", "etc.", "and/or",
  "some", "fast", "user-friendly". Name the value or the condition.
- **R5. Imperative in tasks.** Start each task with a verb: "Add", "Create", "Remove", "Test".
- **R6. Keep OpenSpec keywords.** `SHALL`, `MUST`, `WHEN`, `THEN` stay as the format defines them.

## Rules for openspec/config.yaml

Snippet that `/egm-openspec:init` offers to merge into `openspec/config.yaml`, so the OpenSpec
commands follow the same rules when they write artifacts:

```yaml
rules:
  specs:
    - Use domain terms only as defined in the glossary (openspec/glossary.md); one term, one meaning
    - One idea per sentence; active voice with an explicit actor (system, API, user)
    - "Do not use vague words: appropriate, as needed, etc., and/or, some, fast"
  tasks:
    - One instruction per item, starting with an imperative verb
```
