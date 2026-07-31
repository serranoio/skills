---
name: invoke-impeccable
description: "Build or refine beautiful user interfaces by orchestrating the locally installed Impeccable-style design skills. Use when a feature includes user-facing UI, visual polish, interaction design, responsive adaptation, UX copy, onboarding, or final aesthetic refinement. This skill should route work through the existing design skills already installed instead of duplicating their guidance."
---

# Invoke Impeccable

Use this skill when the task has meaningful UI or UX surface area and the result should feel intentionally designed rather than merely functional.

This skill is an orchestration layer over the already installed design skills. It does not replace them. It selects and sequences them.

## Primary role

Drive UI work through a deliberate flow:
1. establish project design context if needed
2. create or update the core UI with strong visual direction
3. improve the result with targeted design passes
4. finish with review and polish passes

## Installed skills this flow can invoke

Core foundation:
- `teach-impeccable`
- `frontend-design`

Review and correction:
- `audit`
- `critique`
- `normalize`
- `polish`
- `distill`

Targeted refinement:
- `clarify`
- `optimize`
- `harden`
- `animate`
- `colorize`
- `bolder`
- `quieter`
- `delight`
- `extract`
- `adapt`
- `onboard`

Use the minimal set that matches the task. Do not invoke every skill mechanically.

## Flow

### 1. Establish design context

If the project has not yet captured stable design guidance, invoke `teach-impeccable` first.

Use it to:
- gather user, brand, and aesthetic context
- record design principles in project guidance
- prevent UI work from drifting into generic patterns

If strong design context already exists in the repo, reuse it instead of re-running setup.

### 2. Build the core interface

Invoke `frontend-design` for the main implementation pass.

Use it to:
- choose a clear aesthetic direction
- build distinctive production-grade UI
- avoid known generic AI design patterns
- deliver working code, not just concepts

This is the primary build step for UI.

### 3. Run targeted passes based on the problem

Choose only the skills that match the actual weakness in the current UI:

- `clarify` for labels, empty states, and error copy
- `animate` for purposeful motion and state transitions
- `adapt` for mobile, tablet, and context-specific layouts
- `colorize` when the design lacks strategic color
- `bolder` when the design is too safe
- `quieter` when the design is too aggressive
- `delight` for personality and memorable touches
- `onboard` for first-run, setup, and empty-state flows
- `harden` for resilience, overflow, i18n, and edge cases
- `optimize` for performance-sensitive UI changes
- `extract` when repeated UI patterns should become reusable components or tokens
- `normalize` when the result drifts from an established design system
- `distill` when the interface is overbuilt or cluttered

### 4. Review the result

Use:
- `critique` for UX and design effectiveness review
- `audit` for accessibility, performance, theming, and responsive quality

Apply these when the task needs a review pass before shipping or when the design still feels uncertain.

### 5. Finish with polish

Invoke `polish` near the end for spacing, alignment, consistency, and finishing detail.

This should usually be the last design pass before final validation.

## Recommended sequencing patterns

### New UI feature

`teach-impeccable` if needed -> `frontend-design` -> selected targeted passes -> `audit` or `critique` -> `polish`

### Existing UI cleanup

`critique` or `audit` -> selected targeted passes -> `polish`

### Design system extraction

`frontend-design` or existing implementation -> `extract` -> `normalize` -> `polish`

### Onboarding or empty-state work

`frontend-design` -> `onboard` -> `clarify` -> `polish`

## Guardrails

- do not invoke every design skill by default
- do not skip `frontend-design` when actual UI implementation is required
- do not use `invoke-impeccable` for backend-only work
- do not confuse review skills with implementation skills
- do not let aesthetic refinement override product clarity or accessibility

## Output Shape

Use a short summary with:
- selected design flow
- skills invoked
- visual direction chosen
- remaining risks or review findings
