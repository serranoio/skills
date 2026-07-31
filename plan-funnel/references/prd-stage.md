# PRD Stage

Use this stage after `diagnose` and `grill-me` have clarified the problem well enough to describe the product behavior concretely.

This stage adapts the general "write a PRD" pattern to the local plan funnel:
- the output is `<artifact-root>/prd.md`
- user scenarios are the core artifact
- those user scenarios must later map directly into E2E scenarios
- requirements are derived from user scenarios, not maintained as a separate untraced list

## Workflow

1. Read `<artifact-root>/diagnosis.md`.
2. If material unknowns remain, go back to `grill-me` instead of forcing the PRD.
3. Explore the codebase as needed to validate feasibility, current constraints, and likely implementation decisions.
4. Identify the major modules, interfaces, and architectural decisions likely required.
5. Confirm any remaining product-shaping assumptions with the user.
6. Write `<artifact-root>/prd.md`.

## Rules

- Keep the PRD user-centered.
- Do not let the current file structure define the product requirement.
- Include implementation and testing decisions, but do not include file paths or code snippets.
- Make the user scenarios extensive, numbered, and concrete.
- Structure `User Scenarios` as a numbered list of scenarios, and put a nested `Acceptance Criteria` list under each scenario.
- Treat each scenario's acceptance criteria as the authoritative requirements for that scenario.
- Write acceptance criteria as observable outcomes, constraints, or side effects that can be verified by a later E2E scenario.
- Write each user scenario so a later stage can create one E2E scenario from it.
- If a scenario is too vague to test, it is too vague for the PRD.
- Do not create orphan requirements that are not tied to a user scenario and acceptance criterion.
- When the PRD refers to current implementation status, use explicit status language such as `implemented`, `partially implemented`, `unreliable/broken`, `missing`, or `out of scope`.
- Do not use softened phrasing for real failures. If a current workflow does not work reliably enough for its intended use, say that directly.
- Command or UI existence is not proof that a capability works.

## Required Structure

```md
# PRD

## Problem Statement

## Solution

## User Scenarios

1. `<Scenario name>`

   `<Short description of the actor, trigger, workflow, and expected user-visible result.>`

   Acceptance Criteria:
   - `<Observable criterion>`
   - `<Observable criterion>`

## Implementation Decisions

## Testing Decisions

## Out Of Scope

## Further Notes
```

When current-state status matters, include it plainly inside the relevant sections rather than implying that all described behavior already exists.
