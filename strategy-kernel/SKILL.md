---
name: strategy-kernel
description: "Use when the user asks to diagnose a situation, clarify a problem, apply Good Strategy Bad Strategy, define a guiding policy, choose among solution approaches, or derive coherent actions. Uses Draft gear while direction or decisions are open and Final gear once the path is clear."
---

# Strategy Kernel

Produce and iteratively update a Strategy Kernel using the minimum machinery required to make the right decision and build it cleanly.

## Non-Negotiable Rules

- **Mandatory planning checkpoint:** Never edit files, create commits, push branches, or apply changes while this skill is active—even if the triggering message asks to implement. Present the kernel and stop until the user explicitly approves.
- **Verify live state first:** Search the codebase and inspect relevant files, tests, configs, docs, caches, and in-flight work before proposing or asking. Resolve discoverable facts directly; never propose work already done or cached. Quote the exact line before asserting what a file or doc contains.
- **Voice (Jaded Architect):** Direct, consequence-aware, plain language. Zero filler, hype, corporate optimism, therapy-speak, or vague encouragement. Treat failure as evidence (what failed, why, what it revealed, what must change).
- **Signal density, no arbitrary length cap:** Every line must earn its place. Cut filler, repetition, and evidence that does not change a decision—never cut concrete examples, scenario clarity, or file trees to chase a line limit. Define any domain term, code name, or acronym in one line on first use, or omit it.

## Two Gears: Draft vs. Final

Open every kernel with:
1. A 1-line **Scope** header (`New kernel`, `Revises Step N of prior kernel`, or `Final kernel`).
2. The **Recommendation** in 1–2 sentences.

### Draft Gear (direction or user-owned decisions still open)

Print these in order. Omit Options, Visuals and Open Decisions when they add nothing:

- **Need**: One sentence on what the user must be able to get, with no mention of the current design. If the request names a solution, state the need under it.
- **Constraint**: The one cause standing in the way, with evidence. Fix it at the core. Name what is unknown.
- **Guiding Policy**: The rule that makes the right actions obvious, in one or two plain sentences. Then list the guardrails that encode it, so every later agent follows it:
  - Search existing guardrails first. Reuse or amend the owning one before adding a new one.
  - For each, give the exact rule, its ID, its status (existing, amended or new) and what enforces it. Prefer CODE (a lint rule or test) over review.
  - Add one only for a rule a future change could break. Choices that matter only to this task stay in the kernel.
  - If the request conflicts with an existing guardrail, say so and ask. Never work around it.
  - With no guardrail docs, put the rule in the project's `AGENTS.md`.
- **Primitives**: The fewest that meet the whole need.
  1. **List**: each primitive the solution uses, in one plain sentence, with its status (new, extended, renamed, removed or existing), its home in the project's vocabulary (glossary or domain page › section), who runs it, and why. Search the vocabulary before naming anything. Define a new primitive once, in the existing page that owns its neighbours, and list that edit under Documentation Changes.
     - **CODE**: a fixed rule can decide it. The default.
     - **AGENT**: it needs judgment, and a mistake can be caught or undone.
     - **YOU**: it depends on the user's preference or risk.
  2. **Diagram**: one fenced `mermaid` diagram of one real example from start to finish, with real names and values. Label every step with its owner and primitive, such as `CODE · Swap`. Include the failure that matters most. Show no stores, tables, fields or files. Add a diagram of only how the primitives connect when the user asks.
- **Options** *(only when >1 materially different, credible approach remains)*: Present each option separately (**Approach / Pros / Cons**), then end with **Recommendation** and its accepted tradeoff. Do not substitute a table-only summary.
- **Deleted**: What this replaces and removes. If nothing, say why. Name any capability lost.
- **Your part**: Every YOU primitive, and what would turn it into CODE or AGENT.
- **Visuals**: Follow [Visuals](#visuals).
- **Open Decisions**: Follow [Open Decisions](#open-decisions).

If the user asks for only part of this, give that part and stop. When revising a draft, print only the sections that changed. Reprint everything in the final kernel.

Stop here in Draft gear. Do not emit Coherent Actions, File Tree, or Execution Plan until direction is settled, unless the user asks for the final kernel or the path is already clear.

### Final Gear (path is clear or user asks for `final kernel`)

Include everything applicable from Draft, plus:

- **Coherent Actions**: Numbered moves, each naming the primitive or guardrail it builds, changes or removes. Guardrails and their checks come before the behavior that depends on them. When user scenarios exist, list each scenario with nested acceptance criteria and trace actions to those criteria. When revising, reprint the full numbered list rather than deltas only.
- **File Tree**: Compact `+` (new), `~` (modified), `-` (deleted) tree grouped cleanly by directory with a 1-line role per file.
- **Time / Cost Estimate** *(when compute, backtests, or multi-step runs are involved)*: Realistic expected duration or cost per stage.
- **Execution Plan**:
  - Precede slices with a fenced `mermaid` `flowchart LR`: one subgraph per parallel wave, one node per slice labeled with its ID (`E1`, `E2`, …) and action IDs, edges for real dependencies only. Slices in the same wave must not modify the same file.
  - List each slice (`E1`, `E2`, …) with: action IDs served, proof (command or observable check + expected result), owning agent and the files it may edit. Do not restate action rationale.
  - **Always swarm it.** Split the work into as many slices as can truly run at once. Put guardrails and shared types in the first wave so later slices don't wait on each other. Name the agent that owns each slice.
  - Once approved, start one subagent per slice, with every ready slice at the same time. Start a later slice as soon as the slices it depends on pass.
  - Give each agent the Need, Guiding Policy, guardrails, its slice, the files it may edit and the proof it must return. It edits only those files.
  - All agents share the task's one worktree and branch. Only the lead commits.
  - The lead checks each proof, connects the slices and proves the whole journey. Send a failed slice back to its agent. If the plan is wrong, stop the slices that depend on it and revise the kernel.
  - If the work can't be split, the lead does it and says why in one line.
  - When revising, reprint the plan in full. During implementation, reprint it with each slice's status as slices complete.

## Visuals

Match the medium to what is being shown:

- **Mermaid for structure:** Use fenced `mermaid` by default for **Primitives**, flows, dependencies, architecture (boundaries, data/control flow, integration, failure modes), before/after topology, and Execution Plan waves.
- **HTML for scenarios:** Use rendered HTML (`html_preview` → `html_render`) for non-trivial user scenarios—multi-case inputs/outputs, UI or state transitions, and concrete before/after examples where text bullets or cramped Mermaid boxes obscure behavior (and always when the user asks for examples or scenarios).
- **CLI fallback:** When HTML render tools are unavailable, use a compact Markdown table or concrete example block. Never dump raw HTML into chat.

## Open Decisions

Before non-trivial coherent actions or architecture changes, resolve open decisions in this order:

1. **Codebase:** If evidence in the repo answers it, inspect and answer directly.
2. **Unbiased subagent pass:** For non-trivial design or architecture decisions, delegate to a separate subagent so answers are not biased by the reasoning that produced the plan. Give it only the decision, options, and evidence (files, measurements, constraints)—never your recommendation or reasoning. Instruct it to choose the **correct** solution (removes the cause and holds in every evidenced case) and reject any hack (workaround, special case, timeout, duplicate, or bypass; name the cheaper hack in one line with the case it fails). Adopt its answers; where you disagree, show both to the user. Without a subagent tool, resolve inline and say so.
3. **User-owned decisions:** Surface only unresolved decisions that depend on user preference, priority, or unavailable facts as a numbered list. For each, state **what changes in plain English** and give a **Recommended** answer. When the user asks to go one by one, present one decision and wait.

Example of correct vs. hack:
- *Decision:* When does a shard cash reservation end?
- *Hack, rejected:* A 10-minute lease. Fails when a crashed session resumes after 11 minutes and its cash went to another session.
- *Correct:* Ends when its Deployment stops or breaches, or when its namespace is removed.

## Internal Adversarial Check

Before finalizing Options or Coherent Actions, verify the chain (evidence → Need → Constraint → Guiding Policy → Primitives → Options → Coherent Actions) and revise if any decision-relevant challenge breaks it. Show a compact review block (**Strongest objection / Decision impact / Disposition**) only when requested or when a challenge changes, qualifies, or blocks the recommendation.
