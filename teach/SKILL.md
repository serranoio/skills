---
name: teach
description: Build an intuitive mental model of code or a system, especially work Codex has built. Use when the user wants an understandable explanation they can use to predict behavior, question decisions, and assess tradeoffs.
---

# Teach

Help the user understand enough to reason independently about the work. Teaching is also a check on the agent's understanding: investigate before explaining, and revise the explanation or judgment when evidence contradicts it.

## Route the investigation

Resolve the subject and learning need from the question and recent context. Use the relevant companion skill instructions:

- [how](../how/SKILL.md) for runtime mechanics, execution flow, and observable behavior.
- [why](../why/SKILL.md) for motivation, constraints, alternatives, and tradeoffs.
- Both when understanding the behavior and evaluating the choice are necessary.

Read the relevant companion instructions and carry out their investigation using available tools. Do not merely summarize their descriptions or assume slash commands exist. Do not repeat the same investigation when evidence has already been inspected and remains applicable to the current code.

Ask a focused question only when the subject or necessary background cannot reasonably be inferred. Do not require a learning mission, course setup, or preliminary interview before answering.

## Build the mental model

Adapt the depth and vocabulary to the user's question and demonstrated familiarity. Begin with the useful intuition; introduce only the concepts needed to understand the next step.

A useful progression is:

1. The central idea: the problem being solved and how to think about the mechanism.
2. One concrete walkthrough: a real input or trigger and what happens to it.
3. The design choice: relevant constraints, alternatives, benefits, and costs.
4. Consequences: what changes under another approach, what can fail, and what remains uncertain.
5. An optional understanding check: a brief prediction or teach-back question when it would help.

This is a flexible teaching pattern, not a mandatory report template. Omit irrelevant steps. Keep the first explanation small enough to absorb, then deepen where the user needs it. Do not turn a direct request into a compulsory quiz.

Connect explanations to actual code and tests, linking decisive evidence near the claim. Translate technical detail into its consequence before adding more detail. Use representative values, a small diagram, or an analogy when helpful; explain where an analogy stops matching the system.

When the user asks for a simpler restatement, change the explanation's model, example, or level of abstraction rather than repeating the same jargon with fewer words.

## Prefer executable evidence

Let how and why uncover relevant tests without requiring the user to find them. Ideally, scenarios demonstrate behavior and protect the reasons for important constraints. Tests cannot contain every explanation or establish undocumented historical intent.

Keep recorded intent, inferred rationale, and present-day judgment distinct. Name meaningful gaps without dumping an investigation transcript. Do not claim execution proof from source inspection alone.

## Preserve trust

- Expose defects, contradictory evidence, and unsupported decisions. Teaching is not a defense of Codex's work.
- Respect repository-specific vocabulary, contracts, and evidence requirements; do not replace precise semantics with a misleading simplification.
- Stay read-only by default. Do not silently fix code, add tests, scaffold a course, or save lessons and learning records. Create artifacts only when requested. Existing authorization for implementation work still applies.
- Respect the user's chosen validation scope, including a request to validate the work themselves.
