---
name: create-architecture-guardrail
description: Design, draft, and place concise architecture guardrails through an interactive draft-first workflow. Use when the user wants to create or update architecture guardrails, decide whether they belong in the canonical guardrails doc or a subguardrail doc, and enforce stable IDs, review-fail criteria, proof requirements, and allowed exceptions.
---

# Create Architecture Guardrail

## Goal

Produce a small, reviewable guardrail that captures an enforceable architecture
invariant. The guardrail should help builders and reviewers decide whether a
change is shippable without adding process noise.

## Workflow

Use a draft-first workflow. Do not edit files until the user has approved the
draft or explicitly asked you to apply it.

1. Inspect the existing guardrail structure and nearby project guidance.
2. Ask the user for the high-level direction of the guardrail.
3. Decide where the guardrail belongs.
4. Draft the proposed guardrail in final notation.
5. Discuss and revise the draft with the user.
6. Apply the approved draft and validate placement, IDs, and notation.

The direction question should be short and strategic, not a long requirements
interview. Ask what architecture boundary the guardrail should protect or what
failure mode it should prevent.

## Placement

Find the repo's existing guardrail system before proposing text. Common entry
points:

- `docs/docs/architecture/guardrails.md`
- `docs/architecture/guardrails.md`
- `architecture/guardrails.md`

Decide whether the guardrail belongs in:

- the canonical guardrails doc
- an existing topic-specific guardrail doc
- a new subguardrail doc linked from the canonical doc

Use the canonical doc when the invariant is short, broad, or foundational. Use a
subguardrail doc when the invariant has enough detailed rules, examples,
domain-specific cases, or review mechanics that putting everything in the
canonical doc would make it noisy. In that case, keep the canonical doc as the
index and add a concise top-level guardrail that links to the subguardrail doc.

If the repo explicitly says there must be exactly one architecture guardrail
doc, obey that rule unless the user explicitly chooses to change the guardrail
system itself.

## Before Writing

Before drafting, inspect:

- current notation and section shape
- existing `ARCH-GR-###` IDs
- related guardrails that may already cover the issue
- repo-specific wording about review gates, proof, and exceptions

Deleting, moving, renumbering or reusing IDs is allowed only when the user
directs it; the same change updates every citation to an affected ID across
docs, skills, code comments and tests. Draft new top-level guardrails with the
next available `ARCH-GR-###` ID unless the user directs a renumbering. For subguardrail docs,
match any local sub-ID convention if one exists; otherwise propose a compact
scheme in the draft and get user approval before applying it.

## Draft Shape

Enforce the local notation. When no local notation exists, use:

```markdown
## ARCH-GR-###: Short Title

**Rule**: The invariant that must hold.

**Fail if**:

- concrete approval blocker
- concrete approval blocker

**Proof**: Expected test, scenario, command, or code-inspection evidence.

**Exceptions**: Sanctioned bypasses only, or `none`.
```

For a new subguardrail doc, use the same notation unless the canonical doc
clearly uses another subdocument shape.

Keep each part purposeful:

- **Rule** names the invariant, not the implementation plan.
- **Fail if** lists concrete patterns a reviewer can block.
- **Proof** names observable evidence, not vague confidence.
- **Exceptions** are narrow and explicit. Use `none` when there is no sanctioned bypass.

## Writing Standard

Be clear and terse. Remove throat-clearing, rationale that belongs in a PRD,
and broad policy language that does not change a review decision.

Every proposed guardrail, including revisions and sub-guardrails, must be at
most 120 words, excluding the title and structural labels. This is a ceiling,
not a target. Keep the rule, concrete review blockers, observable proof, and
exceptions; each usually needs only one or two sentences. Use bullets only
when they shorten the text.

Link existing contracts instead of repeating them. Keep investigation and
implementation plans outside the guardrail. Do not evade the limit by moving
enforceable clauses into surrounding prose or splitting one invariant across
multiple guardrails. Count words before presenting or applying a proposal.

Avoid:

- duplicated labels or alternate notation
- long background sections inside a guardrail
- multiple active names for the same invariant
- advisory language such as "should consider" for a hard guardrail
- guardrails that encode a temporary task instead of a durable architecture
  invariant

## Draft Response

When presenting the first draft, include:

- recommended placement and why
- the proposed Markdown guardrail
- any open questions that affect the rule, proof, or exceptions

Keep the draft ready to paste into the doc, but do not apply it until the user
approves or asks for edits.

## Validation

After applying approved changes, search the touched guardrail docs for duplicate
IDs and notation drift. For docs-only changes, a targeted diff review is usually
enough unless the repo has a documented docs validation command.
