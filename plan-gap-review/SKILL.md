---
name: plan-gap-review
description: Interactively review an existing implementation plan for gaps, false vertical slices, hidden dependencies, weak verification, and missed parallelism. Use when a user wants to walk a plan slice by slice and pressure-test whether it is sound before handing it to an implementation agent.
allowed-tools:
  - Read
  - Grep
  - Glob
  - AskUserQuestion
---

# Plan Gap Review

Use this skill to pressure-test an existing plan interactively. This skill does not create the initial plan. It reviews whether the plan is actually executable, vertically sliced, dependency-aware, and honest about current-state gaps.

## Purpose

Produce an interactive review that answers:

- are there product or verification gaps in the plan
- is each slice actually vertical
- are dependencies real and correctly ordered
- is any slice accidentally dependent on later work
- where can work safely proceed in parallel
- where does the plan mistake "exists" for "works"

The output of this skill is a review artifact, not implementation.

## Inputs

Start from:

- a plan artifact, preferably `.plan-funnel/plan.md`
- supporting artifacts when available, preferably:
  - `.plan-funnel/prd.md`
  - `.plan-funnel/diagnosis.md`

If the plan does not contain explicit slices, stop and say the plan is not structured enough to review this way.

## Workflow

1. Read the plan and supporting artifacts.
2. Extract the slices and their claimed dependencies.
3. Review the plan in this order:
   - plan integrity
   - slice verticality
   - dependency audit
   - parallelism audit
   - verification audit
4. Walk the user through one slice at a time.
5. For each slice, present findings, open questions, and a keep/split/reorder/parallelize recommendation.
6. Write the review to `.plan-funnel/plan-review.md`.
7. Stop for user confirmation on whether to revise the plan.

## Review Sections

### 1. Plan Integrity

Check for:

- missing product behavior
- missing failure modes
- missing verification
- wording that hides current broken or unreliable behavior
- claims of completeness that are not supported by the plan

### 2. Slice Verticality

For each slice, ask:

- does this slice deliver a real user-visible or operator-visible outcome
- does it include the backend, data, workflow, and verification needed to be real
- is completion defined by a real harness scenario rather than internal code motion
- is the slice too broad, too thin, or internally inconsistent

### 3. Dependency Audit

For each slice, ask:

- what must already exist for this slice to be real
- is the stated ordering actually necessary
- are there hidden dependencies not written down
- does this slice accidentally rely on later work

### 4. Parallelism Audit

For each slice, ask:

- what can start before this slice is fully complete
- what can be split into independently owned work
- what must stay on the critical path
- where is the plan too conservative about concurrency

### 5. Verification Audit

For each slice, ask:

- does the mapped scenario actually prove the slice
- is the scenario too weak, too narrow, or too happy-path
- is browser/live/parity coverage missing where the product requires it
- does the plan confuse command existence with trustworthy verification

## Current-State Honesty

Use direct status language.

Rules:

- prefer `implemented`, `partially implemented`, `unreliable/broken`, `missing`, or `out of scope`
- do not soften real failures with phrases like "needs hardening", "missing rigor", or similar euphemisms
- if a capability exists in code or commands but does not work reliably enough for its intended use, say that directly
- command existence is not proof that a slice or harness capability works

## Required Output

Write `.plan-funnel/plan-review.md` with this structure:

```md
# Plan Review

## Critical Findings

## Slice-By-Slice Review

## Dependency Corrections

## Parallelism Opportunities

## Verification Gaps

## Recommended Plan Changes

## Open Questions
```

## Interaction Rules

- walk the user through the plan slice by slice rather than dumping one large summary
- findings come first; summary comes second
- if a slice is sound, say so explicitly
- if a slice should be split, reordered, or parallelized, say exactly why
- ask direct questions only where the answer would materially change the recommendation

## Guardrails

- no coding
- no rewriting the whole plan silently
- no accepting the plan at face value
- no treating the existence of commands or files as proof that the plan is sound
- before finishing, review whether any broken or unreliable behavior was described too softly and correct it
