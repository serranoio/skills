---
name: implementation-plan
description: Create a concrete implementation-plan.md from a PRD, scoped feature brief, or reviewed planning artifacts. Use when the user wants a standalone implementation plan artifact with durable architectural decisions, thin vertical slices, acceptance criteria, and execution sequencing, without mixing in project initialization.
---

# Implementation Plan

Use this skill to produce a clean `implementation-plan.md` artifact.

This skill is for plan creation. It is not for diagnosis or project initialization.

Borrow the good parts of PRD-to-plan workflows:
- identify durable architectural decisions first
- break work into thin vertical slices
- prefer end-to-end phases over horizontal layer backlogs
- draw requirements from user scenarios when available
- write acceptance criteria that are concrete enough to execute
- include concrete examples of what the completed plan lets a user or operator
  do, especially when the plan introduces metrics, gates, ledgers, automation,
  state transitions, or operational decisions

Do not create hidden planning directories or `./plans/` by default. Produce an `implementation-plan.md` artifact in the location the surrounding workflow expects.

## Inputs

Start from the strongest available source artifact:
- PRD
- scoped feature brief
- diagnosis artifact
- scope-review artifact
- existing implementation draft that needs rewrite

When the source contains user scenarios, treat those scenarios and their nested acceptance criteria as the primary requirements source. Do not replace them with a separate untraced requirements list.

If the problem is still ambiguous, stop and send the user back to `diagnose` or scope review instead of faking certainty.

## Workflow

1. Read the source requirements and any adjacent repo rules.
2. Extract user scenarios and their nested acceptance criteria when present.
3. Identify durable architectural decisions that are unlikely to change during implementation.
4. Break the work into thin vertical slices that satisfy complete scenario/criteria groups.
5. For each slice, describe end-to-end behavior, scenario coverage, and acceptance criteria.
6. Convert the slice breakdown into a concrete execution sequence.
7. Rewrite the result into a clean implementation spec.
8. Save the artifact as `implementation-plan.md` at the path the parent workflow expects.

## Durable Decisions

Record decisions that later phases should inherit, such as:
- route or entrypoint structure
- schema shape
- key models and entities
- public interfaces and boundaries
- auth or permission model
- external service boundaries
- persistence and namespace-isolation requirements

Do not overload this section with low-level file names that may change during implementation.

## Vertical Slice Rules

Each phase should:
- deliver a narrow but complete path through the required layers
- be demoable or verifiable on its own
- avoid horizontal decomposition like "backend first, UI later"
- stay thin enough that ordering is obvious

If the project has hard boundaries such as persistence, audit trails, ingestion, or namespace isolation, call out when a slice must cross them to be valid.

## Required Output

The final `implementation-plan.md` should use this structure:

```md
# Implementation Plan

## Problem Statement

## Goal And Non-Goals

## Durable Architectural Decisions

## Enabled Workflows And Examples

## Phase Breakdown

## Execution Steps

## Risks And Failure Modes

## Verification Hooks

## Open Questions
```

## Section Requirements

- `Problem Statement`: what is being built and why
- `Goal And Non-Goals`: explicit scope boundaries
- `Durable Architectural Decisions`: stable decisions other phases depend on
- `Enabled Workflows And Examples`: concrete examples of the user/operator
  outcomes the plan enables; required for non-trivial product, operational,
  metric, ledger, gate, automation, or state-transition plans
- `Phase Breakdown`: thin vertical slices with user stories or workflow coverage, what to build, and acceptance criteria
- `Phase Breakdown`: each slice must trace to source user scenarios and acceptance criteria when available
- `Execution Steps`: ordered sequence to implement the slices with dependencies and proof of completion
- `Risks And Failure Modes`: realistic breakpoints and safeguards
- `Verification Hooks`: the scenarios, commands, or observable outcomes later verification work will build on
- `Open Questions`: only real unresolved issues

## Enabled Workflow Examples

For non-trivial plans, include 3-7 concise examples before the phase breakdown.
Examples should make the plan legible from the user's point of view, not merely
from the implementer's point of view.

Prefer this shape:

~~~md
### Example: <operator-visible outcome>

Starting state:
- ...

System action:
- ...

Persisted evidence:
```text
...
```

Operator-visible result:
- ...

Decision enabled:
- ...
~~~

Example quality bar:
- use realistic entities, states, metrics, records, or decisions
- show input -> system action -> persisted evidence -> visible output -> enabled
  decision
- include sample values when metrics, ledgers, gates, or thresholds matter
- tie examples to user scenarios and acceptance criteria where possible
- do not add examples for purely mechanical/internal-only changes unless they
  clarify risk or implementation shape

## Guardrails

- Do not do diagnosis work here if the problem is still fuzzy.
- Do not split verification planning into a separate artifact here.
- Do not turn the artifact into a review transcript.
- Do not create `./plans/` or `.plans/` unless the user explicitly asks for that layout.
- Do not omit acceptance criteria.
- Do not introduce product requirements that cannot be traced to a source user scenario acceptance criterion unless explicitly labeled as an implementation constraint.
- Do not silently expand or reduce scope.
