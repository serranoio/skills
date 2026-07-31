---
name: diagnose
description: Diagnose the true problem behind a request before implementation. Use when requirements are vague, a proposed solution may be treating symptoms instead of causes, or you need clarity on the real problem, constraints, unknowns, and the right next step. In interactive/non-autonomous contexts, stop after diagnosis and a high-level action plan unless the user explicitly asks to proceed further.
allowed-tools: AskUserQuestion, Read, Grep, Glob
---

# Diagnose: Problem Clarification Before Planning

## Purpose

This skill is for producing a real diagnosis, not jumping straight to a build plan.

Use it to:
- identify the actual problem being solved
- separate symptoms, causes, constraints, and proposed solutions
- surface critical unknowns and assumptions
- decide what the right next artifact is

The default output of this skill is:
1. a diagnosis
2. a high-level action plan based on that diagnosis

It is **not** primarily an implementation-planning skill.

## Core Rule

Do not turn a request into a file-by-file implementation plan until the problem is clear enough to justify one.

If the problem is still ambiguous, the correct output is:
- a diagnosis of what is known
- a list of open questions or decision points
- the smallest sensible next step

Do not fake certainty by producing detailed implementation steps too early.

## When to Use This Skill

Use this skill when:
- the request may be describing a symptom instead of the root problem
- the user proposed a solution, but the underlying need is unclear
- requirements are vague, underspecified, or contradictory
- there are meaningful product, architecture, or workflow tradeoffs
- you need to prevent building the wrong thing
- the right next step might be questions, a spike, a decision memo, or a high-level plan

## What "Diagnosis" Means

A good diagnosis answers these questions explicitly:

### 1. What problem is actually being claimed?
- What is the user asking for?
- Is the request a problem statement, a solution request, or both?

### 2. Is the request describing a symptom, a cause, a constraint, or a desired outcome?
- Symptom: "Search feels bad"
- Possible cause: "Results are irrelevant" or "Latency is too high"
- Constraint: "Must work for 50k documents"
- Outcome: "Users should find the right result quickly"

### 3. What assumptions are being made?
- About users
- About workflows
- About technical feasibility
- About backwards compatibility
- About performance, security, or accuracy

### 4. What is still unknown?
- Missing requirements
- Ambiguous terminology
- Architectural forks
- Risky dependencies
- Validation gaps

### 5. What is the right next move?
Choose the smallest honest next step:
- ask clarifying questions
- produce a high-level action plan
- recommend an experiment or spike
- recommend a decision between options
- proceed to implementation planning only if the diagnosis is sufficiently clear

## Diagnostic Process

### Phase 1: Frame the Request

Restate the request in neutral terms. Avoid accepting the proposed solution as the problem.

Example:
- User says: "Add AI summaries to meeting notes"
- Better framing: "Users may be struggling to extract decisions and action items from notes efficiently"

### Phase 2: Separate Problem Layers

For each request, classify what you see:
- stated request
- likely underlying problem
- evidence provided
- assumptions being made
- critical unknowns
- constraints

If the user only gave a solution request, say that explicitly.

### Phase 3: Test for Premature Convergence

Before planning, ask:
- Are we solving the right problem?
- Is there enough clarity to choose an approach?
- Would a detailed plan be real, or just decorative certainty?

If the answer is "not enough clarity," do not create a detailed implementation plan.

### Phase 4: Close the Most Important Gaps

Ask only the questions that materially change the recommendation.

Good questions are:
- specific
- high leverage
- decision-shaping

Bad questions are:
- obvious
- already answered by context
- implementation trivia before the problem is clear

### Phase 5: Produce the Output

Default output:
- diagnosis summary
- key unknowns and risks
- recommended next step
- high-level action plan

Only include implementation-level detail if the user explicitly asked for it or the diagnosis is already clear enough.

## Output Format

Use this structure by default:

```markdown
# Diagnosis

## What The User Asked For
[Restate the request]

## Likely Underlying Problem
[What problem this appears to be trying to solve]

## Symptom vs Cause vs Constraint
- Symptom: ...
- Possible cause: ...
- Constraint: ...
- Desired outcome: ...

## Critical Unknowns
- ...

## Risks Of Proceeding Too Quickly
- ...

## Recommended Next Step
[Questions / spike / decision / high-level plan]

# High-Level Action Plan

1. [Clarify or validate the key uncertainty]
2. [Choose approach based on diagnosis]
3. [Only then create implementation plan or code]
```

## If More Information Is Needed

Stop after the diagnosis and ask focused questions.

Use this pattern:

```markdown
# Diagnosis

[diagnosis sections]

## Before Planning Further
I need answers to these questions because they change the recommended path:
1. ...
2. ...
3. ...
```

Do not attach a fake implementation plan underneath unresolved ambiguity.

## If The Problem Is Clear Enough

You may add a high-level action plan, but keep it at the level of stages and decisions, not files and code structure.

Good:
- define the target workflow
- choose the data source
- validate failure handling
- then implement

Too early:
- modify `foo.ts`
- add `bar-service.ts`
- write unit tests for helper `baz()`

## Question Quality Guidelines

### Avoid
- "Do you want this feature?" when they already asked for it
- "Should I use TypeScript?" when the stack is already clear
- questions about code structure before the product problem is understood

### Prefer
- "What user behavior are we trying to change?"
- "Is the pain latency, relevance, discoverability, or trust?"
- "What failure is acceptable, and what failure is not?"
- "Does this need to preserve the current workflow, or can the workflow change?"
- "What would make this a successful outcome for the user?"

## Anti-Patterns

- jumping from request to implementation plan with no explicit diagnosis
- treating the proposed solution as the problem statement
- hiding uncertainty behind detailed planning language
- asking many low-value questions instead of a few decisive ones
- assuming every diagnosis must end in immediate coding
- producing effort estimates in planning output

## Success Criteria

You have successfully used this skill when:
- the real problem is clearer than the initial request
- symptoms, causes, constraints, and outcomes are separated
- major unknowns are explicit
- the next step is justified by the diagnosis
- any action plan is high-level and follows from the diagnosis
- you did not create false certainty with premature implementation detail

## Example

### User Request
"Add AI summaries to meeting notes"

### Weak Output
"I'll add a summary service, a notes endpoint, and a UI button."

This skips diagnosis.

### Strong Output

```markdown
# Diagnosis

## What The User Asked For
Add AI summaries to meeting notes.

## Likely Underlying Problem
Users may not be able to quickly extract decisions and action items from long meeting notes.

## Symptom vs Cause vs Constraint
- Symptom: people are not using or reading the notes effectively
- Possible cause: notes are too long or poorly structured
- Constraint: summaries may need to be accurate enough for action tracking
- Desired outcome: users can understand outcomes from a meeting quickly

## Critical Unknowns
- Is the main problem length, structure, timeliness, or accuracy?
- Should summaries optimize for actions, decisions, or full recap?
- What is the acceptable error rate?

## Risks Of Proceeding Too Quickly
- We may build summarization when the real need is action-item extraction or better note structure.

## Recommended Next Step
Clarify the user outcome and summary format before choosing a technical approach.

# High-Level Action Plan

1. Define the user outcome the summary must serve.
2. Decide what summary format is actually needed.
3. Validate quality expectations and failure tolerance.
4. Only then produce an implementation plan.
```

That is diagnosis first, planning second.
