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

Include only applicable sections; omit empty or unhelpful ones:

- **Diagnosis** *(skip when the problem and path are clear)*: Problem-oriented facts, causes, constraints, out-of-scope boundaries, unknowns, and challenges. Do not restate the user's goal or add a Success Criteria subsection.
- **Guiding Policy** *(skip when no real decision rule follows)*: **Plain English first**, followed by 1 technical line if needed. State the direction, constraints, tradeoffs, and decision rule so actions feel inevitable.
- **Options** *(only when >1 materially different, credible approach remains)*: Present each option separately (**Approach / Pros / Cons**), then end with **Recommendation** and its accepted tradeoff. Do not substitute a table-only summary.
- **Primitive Ontology** *(whenever a solution introduces, renames, or rewires primitives, entities, or boundaries)*: Primitives first, then the diagram.
  1. **Primitives**: list every primitive the solution introduces or changes, and only those. For each, give its name, what it is in one plain sentence, its status (new, extended, renamed or removed) and its home in the project's vocabulary (glossary or domain page › section). This list is the subset of the vocabulary the change touches, not a second glossary. Search the vocabulary before naming anything. Define a new primitive once, in the existing page that owns its neighbours, and list that edit under Documentation Changes.
  2. **Diagram**: one high-level fenced `mermaid` diagram showing how those primitives compose into the outcome the user cares about. Mark each listed primitive with its status. Any other box must be an existing vocabulary term, unmarked. Show no stores, tables, fields or files. Add a detailed diagram only when the user asks.
- **Visuals**: Follow [Visuals](#visuals).
- **Open Decisions**: Follow [Open Decisions](#open-decisions).

Stop here in Draft gear. Do not emit Coherent Actions, File Tree, or Execution Plan until direction is settled, unless the user asks for the final kernel or the path is already clear.

### Final Gear (path is clear or user asks for `final kernel`)

Include everything applicable from Draft, plus:

- **Coherent Actions**: Numbered moves traced to the Guiding Policy. When user scenarios exist, list each scenario with nested acceptance criteria and trace actions to those criteria. When revising, reprint the full numbered list rather than deltas only.
- **File Tree**: Compact `+` (new), `~` (modified), `-` (deleted) tree grouped cleanly by directory with a 1-line role per file.
- **Time / Cost Estimate** *(when compute, backtests, or multi-step runs are involved)*: Realistic expected duration or cost per stage.
- **Execution Plan**:
  - Precede slices with a fenced `mermaid` `flowchart LR`: one subgraph per parallel wave, one node per slice labeled with its ID (`E1`, `E2`, …) and action IDs, edges for real dependencies only. Slices in the same wave must not modify the same file.
  - List each slice (`E1`, `E2`, …) with: action IDs served, proof (command or observable check + expected result), and owner/handoff boundary when known. Do not duplicate the File Tree or restate action rationale.
  - When revising, reprint the plan in full. During implementation, reprint it with each slice's status as slices complete.

## Visuals

Match the medium to what is being shown:

- **Mermaid for structure:** Use fenced `mermaid` by default for the **Primitive Ontology** (core domain primitives, ownership, and relationships whenever a solution adds, renames, or rewires concepts/boundaries), flows, dependencies, architecture (boundaries, data/control flow, integration, failure modes), before/after topology, and Execution Plan waves.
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

Before finalizing Options or Coherent Actions, verify the chain (evidence → Diagnosis → Guiding Policy → Options → Actions) and revise if any decision-relevant challenge breaks it. Show a compact review block (**Strongest objection / Decision impact / Disposition**) only when requested or when a challenge changes, qualifies, or blocks the recommendation.
