# Passes

Run these default passes in order. Each pass produces a report only.

## Pass 1: Dry/Refactoring

Find:

- duplicated logic
- repeated setup
- repeated config transforms
- repeated wrappers
- repeated literals or contract shapes
- shallow abstractions
- extraction boundaries made worse by the change

Report:

- severity
- finding
- file and line reference where applicable
- consequence
- required fix

## Pass 2: Architecture/Repo

Find:

- violated repo architecture guardrails
- missing required guardrail citations
- broken ownership boundaries
- workflow or execution-plan drift
- missing proof obligations
- tests in the wrong location or at the wrong level
- command, docs, config, source-domain, or database boundary mistakes

Report:

- severity
- finding
- file and line reference where applicable
- applicable guardrail IDs where known
- consequence
- required fix

## Pass 3: Source-Of-Truth Cleanup

Find:

- obsolete planning or specification docs
- duplicated behavioral specs
- docs acting as the only source of truth after implementation
- missing cleanup, collapse, deletion, or promotion decision
- implementation notes that should be removed or promoted into durable context
- stale execution-plan status
- completed execution plans that still read like pre-implementation work
  orders, including detailed vertical slice bodies, `Work:`, `Proof:`,
  `Commit boundary:`, `Outcome:`, or `Supports:` sections that restate behavior
  now owned by code, tests, schemas, generated contracts, commands, or durable
  docs
- completed child execution plans that are not collapsed to the repository's
  completed-plan shape: purpose, execution rules, context, implemented slices,
  validation plan, durable documentation updates, final status, validation
  checklist, wrap-up result, and `ARCH-GR-009` cleanup decision

Report:

- severity
- finding
- file and line reference where applicable
- consequence
- required fix

For Arcana work, this pass must include the `ARCH-GR-009` cleanup decision.
For completed Arcana child plans, compare against a nearby completed child plan
when one exists, such as a sibling plan under the same parent. If the completed
plan still contains implementation sequencing detail instead of a compact proof
record, report a finding even when status checkboxes are marked done.

## Clean Report Shape

```text
<pass-name>: No findings.
```

## Findings Report Shape

```text
<pass-name> findings:

1. Severity: <blocking|high|medium|low>
   Finding: <specific problem>
   Location: <file:line>
   Consequence: <what breaks or drifts>
   Required fix: <bounded fix>
```
