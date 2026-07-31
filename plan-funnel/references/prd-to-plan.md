# PRD To Plan

Use this stage after `<artifact-root>/prd.md` and `<artifact-root>/technology-decisions.md` are confirmed.

This stage adapts the general "PRD to plan" pattern to the local plan funnel:
- the output is one `<artifact-root>/plan.md` artifact
- the verification contract is part of the plan, not a side note
- resolved implementation-shaping technology decisions are part of the plan, not deferred implementation trivia
- requirements are drawn from PRD user scenarios and their acceptance criteria
- vertical slices are only done when verified by invoking the harness
- the harness must adapt to product-first routes and contracts rather than forcing harness-specific product wiring

## Workflow

1. Read `<artifact-root>/prd.md`.
2. Read `<artifact-root>/technology-decisions.md`.
3. Carry the chosen architecture and technology decisions into the plan as explicit implementation constraints.
4. Extract the PRD `User Scenarios` and each scenario's nested `Acceptance Criteria`.
5. Identify the thinnest useful vertical slices that satisfy complete scenario/criteria groups.
6. Tie each slice to the relevant PRD user scenarios and acceptance criteria.
7. Define completion for each slice in terms of harness or E2E execution.
8. Identify slices that are independent enough for separate agents to own in parallel.
9. Write `<artifact-root>/plan.md`.

## Rules

- Put the verification contract near the top of the plan.
- Put the resolved technology and architecture decisions near the top of the plan.
- Every requirement in the plan must trace to a PRD user scenario and one or more acceptance criteria.
- Do not introduce free-floating requirements that cannot be traced to scenario acceptance criteria unless they are explicitly marked as implementation constraints from the technology-decision record.
- Each vertical slice must include a `Scenario Coverage` subsection listing the scenario IDs/names and acceptance criteria it satisfies.
- Treat the harness as the only verification mechanism referenced by slice completion.
- Do not define slice completion in a way that bypasses the harness.
- Do not let the plan require product UI or backend code to depend on `scenario_id`, `run_id`, scenario query params, or scenario-only routes in order to function.
- Require the harness to seed or select state while still exercising normal product routes and product contracts.
- Do not leave implementation-shaping stack, storage, integration, boundary, or deployment choices implicit if they were resolved in the decision record.
- If the technology-decision artifact concludes that no material technology fork exists, carry that conclusion into the plan explicitly rather than omitting the section.
- Keep slices thin, user-visible, and dependency-aware.
- Mark independent slices as parallelizable when that is actually true.
- Even when slices are parallelizable, write the artifact so one primary agent can still execute the whole plan end-to-end.

## Required Structure

```md
# Plan

## Problem Summary

## Goal And Non-Goals

## Verification Contract

## Resolved Technology Decisions

## Vertical Slices

For each slice, include:

- `Scenario Coverage`: the PRD user scenario IDs/names and acceptance criteria covered by the slice
- `Build`: the thin end-to-end implementation work
- `Completion`: the scenario harness invocation that proves the covered acceptance criteria

## Slice Order And Dependencies

## Parallelizable Work

## Risks And Failure Modes

## Execution Notes
```
