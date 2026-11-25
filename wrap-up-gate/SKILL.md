---
name: wrap-up-gate
description: Run the final end-of-work quality gate after implementation and initial validation, before final validation or done status. Use when a change needs terminal review passes with findings-only reports, separate fixer reports, source-of-truth cleanup, architecture/repo review, DRY/refactoring review, or a final wrap-up gate inside an execution plan.
---

# Wrap-Up Gate

Run the final quality gate for completed work.

## Contract

The gate starts only after implementation slices are complete and initial
validation has passed. It ends only after all reports are clean or fixed with
proof, and final validation has passed after the reports.

Required sequence:

```text
initial validation already passed
-> dry/refactoring report
-> dry/refactoring fixer report, if findings exist
-> architecture/repo report
-> architecture/repo fixer report, if findings exist
-> source-of-truth cleanup report
-> source-of-truth cleanup fixer report, if findings exist
-> final validation
-> done/not done decision
```

## Route

1. Confirm the completed change and initial validation result.
2. Read `references/passes.md`.
3. Run the three default findings-only reports.
4. For each report with findings, use `references/fixer.md` to launch or run a
   separate fixing pass.
5. Re-run or verify the affected report after fixes when needed.
6. Run final validation only after the reports are clean or fixed with proof.
7. Report the gate result.

## Report Rules

- Findings only during reviewer passes.
- Order findings by severity.
- Include file and line references where applicable.
- Cite repo guardrail IDs where applicable.
- Say `No findings` explicitly when a pass is clean.
- Do not let a reviewer pass fix its own findings.

## Completion

The gate is complete only when:

- initial validation passed before the gate
- all three reports are clean or have fixer proof
- final validation passed after the report/fix loop
- unresolved or deferred findings are named with rationale

Final handoff must include:

- initial validation result
- report results
- fixer report results
- final validation result
- done/not done decision
- remaining risk, if any
