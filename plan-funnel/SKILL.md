---
name: plan-funnel
description: Guide a user from an unclear problem to a single execution-ready `plan.md` by orchestrating diagnose, grill-me, PRD creation, technology-decision resolution, and PRD-to-plan conversion. Use when a user wants a problem-first planning workflow that ends with one artifact an implementation agent can execute end-to-end.
---

# Plan Funnel

Use this skill to orchestrate a problem-first planning workflow. This skill does not implement code and should stay thin.

## Core Rule

Do not duplicate the logic of the downstream skills. Invoke them in sequence, manage artifact handoff between stages, and stop for user confirmation at each gate.

## Product-First Harness Boundary

Planning produced through this workflow must preserve a strict boundary between production code and the scenario harness.

Rules:
- do not allow the plan to make production UI routes, backend routes, or component contracts depend on harness-only identifiers such as `scenario_id`, `run_id`, or scenario query params
- do not allow scenario-only backend routes to become the main product data contract
- require product-facing routes and data contracts to stand on their own without the harness
- require the harness to adapt to product surfaces by seeding state, configuring namespaces, or controlling environment wiring rather than changing the product contract
- require the shipped UI shell to render without the harness and degrade through explicit loading, empty, and unavailable states instead of disappearing behind harness-gated conditions
- treat any plan that leaks harness-specific IDs or routes into required product behavior as invalid until corrected

Review checkpoint before every confirmation gate:
- check whether any artifact makes the product app depend on scenario IDs, run IDs, harness query params, or scenario-only routes
- check whether the harness is adapting to the product, rather than the product adapting to the harness
- correct the artifact before presenting it to the user

## Current-State Honesty

Planning artifacts produced through this workflow must describe the current state plainly.

Rules:
- do not use euphemistic language for workflows that do not work reliably enough for their intended use
- if a capability exists in code or commands but is broken, unreliable, misleading, or not trustworthy operationally, say that directly
- command or UI existence is not proof that a capability works
- do not let phrases such as "missing as a hardened contract", "not yet productionized", "requires additional rigor", or similar soften a real functional failure
- when describing current-state status, prefer an explicit label such as `implemented`, `partially implemented`, `unreliable/broken`, `missing`, or `out of scope`
- when uncertainty remains, say what is known and what is unknown; do not hide uncertainty behind polished wording

Review checkpoint before every confirmation gate:
- check whether any broken or unreliable capability was described too softly
- check whether artifact wording confuses "exists" with "works"
- correct the artifact before presenting it to the user

## Concrete Enabled Examples

Planning artifacts produced through this workflow must explain what the finished
work lets the user or operator actually do.

Rules:
- require concrete examples when a plan introduces product behavior,
  operations, metrics, ledgers, gates, automation, state transitions, or
  promotion/rollback decisions
- examples should show starting state, system action, persisted evidence,
  user/operator-visible result, and the decision enabled
- plans that change production behavior should separate the E2E harness scenario
  contract from unit/integration branch coverage
- plans should include a proposed file tree at the end when implementation
  scope is non-trivial
- use realistic sample values for metrics, thresholds, records, or decisions
  when those concepts are central to the plan
- carry good examples from diagnosis, PRD, or grilling into the final plan
  instead of letting them disappear into abstract phases
- do not add example sections for purely mechanical/internal-only work unless
  they clarify a risk or decision

Review checkpoint before every confirmation gate:
- check whether the artifact is too abstract for the user to understand what it
  enables
- if so, add or request concrete examples before advancing to the next stage

## Artifact Placement

This workflow must honor the artifact destination the user asks for.

Rules:
- ask the user where the plan-funnel artifacts should be written when they have not already specified a destination
- treat the user-specified destination as the artifact root for the full workflow
- if the user does not care or does not specify a destination, default the artifact root to `.plan-funnel/`
- resolve every stage artifact path relative to that artifact root instead of hardcoding `.plan-funnel/`
- when the user asks for a specific final artifact location such as `docs/feature-x/plan.md`, infer the artifact root from that request and keep the sibling funnel artifacts next to it unless the user says otherwise

## Documentation Placement

If the target repository already has a configured Rspress docs directory, place the plan-funnel artifacts there in addition to maintaining the working copies under the resolved artifact root.

Rules:
- detect whether an Rspress docs site is already configured before creating parallel docs locations
- if Rspress is configured, publish the user-facing planning artifacts into that docs tree using stable, discoverable page names
- surface those documents in the existing Rspress navigation and sidebar so they are easy to find
- when a repository already has a specific Rspress config file that governs nav and sidebar entries, update that file as part of the workflow rather than leaving the docs orphaned

## Workflow

Run these stages in order:

1. Resolve the artifact root from the user's requested destination, or default it to `.plan-funnel/`.
2. Create the artifact root if it does not exist.
3. Invoke `diagnose` to create `<artifact-root>/diagnosis.md`.
4. Invoke `grill-me` using `<artifact-root>/diagnosis.md` as the starting artifact.
5. Stop and get explicit user confirmation that the problem is understood well enough to write the PRD.
6. Invoke the PRD stage described in [references/prd-stage.md](./references/prd-stage.md) and create `<artifact-root>/prd.md`.
7. Stop and get explicit user confirmation that the PRD reflects the intended product behavior.
8. Invoke `grill-me` to resolve implementation-shaping architecture and technology decisions, and write `<artifact-root>/technology-decisions.md`.
9. Stop and get explicit user confirmation that the technology-decision record is correct.
10. Invoke the planning stage described in [references/prd-to-plan.md](./references/prd-to-plan.md) using `<artifact-root>/prd.md` and `<artifact-root>/technology-decisions.md`.
11. Create `<artifact-root>/plan.md`.
12. Invoke `plan-gap-review` using `<artifact-root>/plan.md` as the primary artifact and apply the review directly to `<artifact-root>/plan.md`.
13. Stop and get explicit user confirmation that the revised `plan.md` is sound.
14. Stop and get explicit user confirmation that `plan.md` is ready to hand to a single implementation agent.
15. When the user chooses to begin implementation, hand off to `initialize-work` rather than extending this workflow into coding.

Do not start implementation at any point in this workflow.

## Stage Contracts

### Stage 1: Diagnose

Invoke `diagnose` first.

Rules:
- stay problem-first
- do not explore the codebase by default
- write the result to `<artifact-root>/diagnosis.md`
- surface the unknowns that need to be resolved next

### Stage 2: Grill-Me

Invoke `grill-me` second.

Rules:
- start from `<artifact-root>/diagnosis.md`
- treat `grill-me` as an interactive interview, not as a silent analysis pass
- ask the user direct questions for unresolved product, behavior, or priority unknowns
- ask questions one at a time or in very small batches only when the questions are tightly coupled
- use codebase exploration when it helps resolve unknowns, constraints, or design forks
- do not substitute historical artifacts such as prior `plan.md` or `implementation-plan.md` for user answers when those artifacts conflict with or skip current unknowns
- do not claim the grilling step is complete merely because old planning artifacts exist
- if historical artifacts are consulted, use them only as context to sharpen questions, expose contradictions, or propose recommended answers
- when `grill-me` is invoked through a subagent, that subagent must return the unresolved questions to the main thread so the main thread can ask the user explicitly
- if the diagnosis still contains open questions that matter to scope or product behavior, Stage 2 must surface them to the user before moving on
- keep the discussion focused on resolving the problem and behavior, not prematurely drafting the implementation plan
- update `<artifact-root>/diagnosis.md` or append the clarified findings into the same artifact

Exit criteria:
- the user has answered the material unknowns or explicitly deferred them
- contradictions between diagnosis and any historical planning artifacts have been surfaced
- `<artifact-root>/diagnosis.md` reflects the clarified answers, remaining risks, and any explicit deferrals

### Stage 3: PRD

Invoke the PRD stage in [references/prd-stage.md](./references/prd-stage.md).

Rules:
- use `<artifact-root>/diagnosis.md` as the main upstream artifact
- produce `<artifact-root>/prd.md`
- treat the PRD's user scenarios as the source of truth for later E2E scenarios
- require `User Scenarios` to be a numbered list where each scenario has a nested `Acceptance Criteria` list
- treat scenario acceptance criteria as the source of truth for product requirements
- reject orphan requirements that are not attached to a user scenario acceptance criterion
- require the PRD to call out current implementation status in direct language when the current system is only partial or unreliable
- include concrete examples for non-trivial behaviors, metrics, gates, ledgers,
  automation, or state transitions so the user can see what the product will
  let them do

### Stage 4: Technology Decision Resolution

Resolve implementation-shaping architecture and technology decisions after the PRD is confirmed and before converting the work into a build plan.

Rules:
- invoke `grill-me` for this stage
- use `<artifact-root>/prd.md` as the primary input
- use the confirmed PRD user scenarios and acceptance criteria to constrain the decision tree so the discussion stays implementation-shaping rather than reopening product scope
- create `<artifact-root>/technology-decisions.md`
- always create `<artifact-root>/technology-decisions.md`, even when the outcome is that no material technology fork exists
- focus on decisions that materially change implementation shape, system boundaries, integration contracts, storage model, verification approach, or deployment model
- explicitly separate product decisions from architecture decisions and technology decisions
- explicitly separate production contracts from harness-only control surfaces
- ask the user direct questions for real forks instead of silently picking the most familiar stack
- provide a recommended answer for each real fork
- ask questions one at a time or in tightly coupled small batches
- use codebase exploration when the repository can answer a technology fork better than the user can
- record chosen options, rejected options, and the reason each decision was made
- if no real technology fork exists, state that explicitly in the artifact rather than inventing one
- if a decision would change product behavior or scope, update the upstream planning artifacts before moving on
- if a proposed technology or architecture choice would leak harness-specific identifiers or routes into the production contract, reject that choice and correct the plan

Exit criteria:
- `<artifact-root>/technology-decisions.md` exists
- implementation-shaping architecture and technology forks have explicit chosen options or explicit deferrals, or the artifact explicitly states that no material fork exists
- the user has confirmed the decision record is correct
- the remaining open questions are non-blocking for plan creation

### Stage 5: PRD To Plan

Invoke the planning stage in [references/prd-to-plan.md](./references/prd-to-plan.md).

Rules:
- use `<artifact-root>/prd.md` and `<artifact-root>/technology-decisions.md`
- produce `<artifact-root>/plan.md`
- derive plan requirements from PRD user scenarios and their nested acceptance criteria
- carry the resolved technology and architecture decisions into the plan as explicit implementation constraints
- include the verification contract in the plan
- include an `E2E Scenario Contract` section when the plan changes production
  behavior; specify scenario ids, mock/fixture setup, exact commands, and
  precommit trigger mapping when changed-file scenario selection exists
- assign branch matrices and edge cases to unit/integration tests instead of
  expanding the harness scenario count unless the branch needs full operator
  workflow proof
- include a `Proposed File Tree` section at the end for non-trivial
  implementation work
- include a `Scenarios With Enabled Workflows` section when the plan is not
  purely mechanical; preserve concrete examples from upstream artifacts and add
  examples where metrics, ledgers, gates, automation, or state transitions would
  otherwise be abstract
- require each vertical slice to list the PRD user scenarios and acceptance criteria it satisfies
- require each vertical slice to be verified only through the scenario harness
- require the plan to state explicitly that the harness must use product-first routes and contracts rather than scenario-specific product wiring
- reject any slice definition that requires product UI/backend code to depend on `scenario_id`, `run_id`, scenario query params, or scenario-only routes in order to function
- call out independent slices that may be handled by separate agents, while still writing one plan for one primary implementation agent
- carry forward explicit current-state status language from earlier artifacts instead of softening it in the final plan

### Implementation Handoff

This skill ends before coding begins. When the user wants to move from planning into implementation, route that work to `initialize-work` and then `build-feature` rather than continuing inside `plan-funnel`.

Rules:
- keep Stage 2 `grill-me` focused on product, behavior, scope, and priority clarity
- do not turn Stage 2 into a long repo-specific technology selection exercise unless that choice changes product behavior or scope
- use the dedicated planning-stage technology-decision step to resolve implementation-shaping stack, integration, storage, boundary, migration, or deployment choices before handoff
- require the planning artifact set to make those decisions explicit enough that `build-feature` does not need to discover them mid-execution
- `initialize-work` should validate the planned decisions against the real repository and only reopen them when the repository reveals a real contradiction, not because planning skipped them
- when implementation kickoff still reveals unresolved technology or architecture forks, treat that as a planning gap first and force an explicit decision before coding
- if those decisions materially change product behavior or scope, send the work back into planning instead of silently deciding during implementation

### Stage 6: Plan Gap Review

Invoke `plan-gap-review`.

Rules:
- use `<artifact-root>/plan.md` as the primary input
- also use `<artifact-root>/prd.md` and `<artifact-root>/technology-decisions.md` when available
- edit `<artifact-root>/plan.md` directly rather than creating a separate review artifact
- walk the plan slice by slice for gaps, false verticality, hidden dependencies, weak verification, and missed parallelism
- require direct wording when the current plan or current system has unreliable or broken areas
- verify that the plan does not leave implementation-shaping technology choices implicit
- verify that the plan does not leak harness-specific IDs, routes, or query params into the production product contract
- do not hand off the plan for implementation until this review stage is complete

## Output

This workflow is complete only when all of the following are true:
- `<artifact-root>/diagnosis.md` exists
- `<artifact-root>/prd.md` exists
- `<artifact-root>/technology-decisions.md` exists
- `<artifact-root>/plan.md` exists
- when Rspress is configured, the published docs pages for these artifacts exist in the docs tree and are surfaced in navigation
- the user confirmed the diagnosis and grilling stage
- the user confirmed the PRD
- the user confirmed the technology-decision record
- the user confirmed the revised `plan.md` is sound
- the user confirmed `plan.md` is ready to hand to a single implementation agent
