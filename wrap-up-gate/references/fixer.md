# Fixer

Run fixing as a separate pass from the report that found the issue.

## Scope

The fixer may:

- fix only listed findings
- inspect enough surrounding code or docs to make the listed fix correctly
- add focused proof for the listed fix
- report a finding as blocked when the listed fix cannot be completed safely

The fixer must not:

- add unrelated cleanup
- chase new findings
- broaden the change
- mark the whole gate complete
- skip proof

## Input

Give the fixer:

- pass name
- findings list
- relevant changed files or diff scope
- required validation commands
- repo-specific guardrails or workflow rules, when applicable

## Output

The fixer report must include:

- pass name
- findings fixed
- changed files
- proof commands and results
- findings not fixed, with rationale
- new risk introduced, if any

Do not list a finding under `Fixed` unless the file change has been made and
proof has passed. In dry-run or no-edit contexts, put every unfixed item under
`Unresolved`.

## Report Shape

```text
<pass-name> fixer report:

Fixed:
- <finding id or summary>

Changed files:
- <path>

Proof:
- <command>: <result>

Unresolved:
- <finding id or summary>: <rationale>

Risk:
- <risk or "None">
```
