---
name: how
description: Explain how existing code works by tracing runtime mechanics through implementation and tests. Use for execution flow, state changes, subsystem behavior, or failure paths; use why for design motivation.
---

# How

Build a mental model that lets the user predict what the system will do. Ground the explanation in inspected implementation and executable evidence.

## Investigate

- Resolve the subject from the user's question, recent work, and workspace context. Ask only when ambiguity would materially change the investigation.
- Read applicable repository instructions. Locate the real entrypoint and owning implementation; do not infer runtime behavior from names, summaries, or a previous agent's claims.
- Follow one representative input or trigger through calls, transformations, state changes, boundaries, and the observable result. Inspect branches and failure paths that affect the user's question.
- Inspect relevant tests as the preferred executable examples of inputs, transitions, outputs, and failures. Check that their assertions actually support the claim and note meaningful mocked boundaries.
- Distinguish behavior established by reading code from behavior verified by execution. Existing test code is evidence of intended behavior, not proof that the tests currently pass. Run focused, safe checks only when needed and authorized; respect a user's request to handle validation themselves.
- Scale the investigation to the subsystem. Use parallel explorers for independent boundaries only when useful and authorized. Do not require a particular model or connected service. Reconcile findings into one end-to-end trace.

## Explain

Start with the central mechanism in plain language, then walk through the concrete example. Link the relevant implementation and tests near the claims they support. Introduce terms when needed; use exact symbols, fields, units, and transformations where they affect understanding.

Use a small diagram when it clarifies interactions. Show representative values or state before and after a step when that makes the mechanism easier to predict. Avoid a file-by-file tour or exhaustive call dump.

Name the failure conditions, ordering, concurrency, or side effects that materially change the answer. Do not force every explanation into the same report structure; a small question deserves a small answer.

## Evidence and boundaries

- Keep assumptions and unverified paths explicit. If implementation and tests disagree, expose the disagreement rather than choosing the more convenient story.
- Tests should demonstrate behavior and meaningful invariants, not incidental implementation details or explanatory wording. Missing coverage limits confidence; it does not justify inventing behavior.
- Do not invent motivation. If the question also concerns why the design exists, use [why](../why/SKILL.md).
- Teaching is read-only by default. Report defects and consequential evidence gaps; do not silently repair code, add tests, or create lesson files. Existing authorization for implementation work still applies.
