---
name: why
description: Investigate why existing code or a design choice exists, using recorded decisions, tests, conversation, and history. Use for motivation, constraints, alternatives, and tradeoffs; use how for runtime mechanics.
---

# Why

Explain the reasons behind a design without turning a plausible story into historical fact. Help the user judge whether the choice still makes sense.

## Investigate

- Resolve the decision and comparison from the user's question and context. Read applicable repository instructions and inspect enough implementation to establish what the choice actually is. Use [how](../how/SKILL.md) when runtime mechanics need a separate investigation.
- Begin with available evidence closest to the decision: the current conversation, relevant tests, nearby comments, and durable design records. Do not treat an earlier agent's explanation as independent proof.
- Inspect tests for the constraint being protected and the failure that a different approach would cause. Read assertions and mocked boundaries, not just test names.
- Expand into Git history, PR discussions, tickets, design documents, or other connected sources when needed and available. Prefer relevant primary evidence over a broad search of every service. Do not imply access to sources you cannot consult.
- For a question such as “why are we still doing this?”, distinguish the original reason from evidence that it still applies. Verify time-sensitive external constraints against current authoritative sources when they matter.
- Parallelize independent historical investigations only when useful and authorized. Do not require a particular model or service. Resolve conflicting findings and disclose missing evidence.

## Separate three kinds of answer

- **Recorded intent:** an attributable statement or decision explaining the choice. Cite it and preserve its context; an old decision may no longer describe current constraints.
- **Inferred rationale:** a reason suggested by code, tests, or surrounding constraints. Label the inference and explain what supports it. If original intent is unavailable, say so.
- **Current judgment:** whether the choice appears appropriate now. State the decision criteria, costs, uncertainty, and conditions that would change that judgment.

Do not blur these categories or add empty category headings when the answer is simple. If Codex made the choice in the current session, use the available decision record; do not retroactively claim it considered alternatives that were never considered.

## Explain the tradeoff

Lead with the supported reason. Explain the constraint, the selected approach, and the consequence of choosing a credible alternative. Address the user's proposed alternative directly, representing it fairly rather than inventing a weak comparison.

Use concrete behavior, failure cases, or operational costs where evidence permits. Link decisive sources near the claims they support. Unsupported claims of simplicity, performance, or safety are not evidence.

## Tests as decision evidence

The aspiration is for important constraints to be protected by scenarios that name the invariant and demonstrate what breaks when it is violated. Comments or linked decisions can explain motivation that assertions cannot express.

A passing test does not prove historical intent or that the design is wise. A test that mirrors the implementation does not establish necessity. Missing evidence should produce a bounded uncertainty or concise improvement recommendation, not an invented justification or a mandatory testing project.

## Boundaries

Investigation is read-only by default. Expose defects, contradictions, and obsolete rationale plainly; do not defend the implementation because Codex wrote it. Do not silently change code, add tests, contact people, or save documents. Existing authorization for implementation work still applies. Respect a user's request to handle validation themselves.
