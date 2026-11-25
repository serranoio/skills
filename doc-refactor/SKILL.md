---
name: doc-refactor
description: Refactor existing documentation around its purpose and authoritative sources. Use to shorten, consolidate, or reorganize technical references and plans while preserving contracts, decisions, operational safeguards, evidence qualifications, and navigation.
---

# Doc Refactor

Refactor existing documentation around the reader's task. Give each concept one
authoritative home; reduce prose without losing requirements or consequences.
Do not treat this as drafting from scratch.

## Workflow

1. Identify the reader, the question the page answers, and its purpose:
   orientation, reference, operations, evidence, or planning.
2. Inspect nearby docs and relevant code, types, schemas, CLI help, or execution
   records. Identify the authoritative owner of each claim and distinguish
   implemented behavior from proposals and historical observations.
3. Decide what to retain, delete, merge, move, or replace with a link. Preserve
   necessary unique content at its owner before removing the original.
4. Reorganize around the reader's task using the guidance below.
5. Review the diff for lost meaning, stale copies, and broken navigation; run
   the repository's required documentation validation.

## Shape The Document

- **References:** lead with orientation and the minimum useful model. Put
  execution and concurrency advice after the concepts needed to understand it.
  Add contents when readers need navigation.
- **Operations:** retain the shortest usable workflow and its safeguards. Link
  repeated options and implementation mechanics to maintained CLI help or code.
  Keep a command example when it materially helps complete the task.
- **Evidence:** keep a concise interpretation and qualifications; consolidate
  detailed commands, environment, measurements, and records at their existing
  evidence owner.
- **Plans:** condense around the problem, concrete contracts, decisions,
  unresolved checks, scenarios, and execution slices. Preserve the reasoning
  needed to understand consequential choices. Do not silently resolve unknowns
  or turn proposed behavior into a statement of current behavior.

Prefer deletion over rewriting, links over duplicated explanations, and concrete
rules over vague guidance. Keep examples only when they clarify a rule or task;
one short example usually suffices. Do not create a page when an existing owner
can hold the content.

## Preserve Meaning

- Retain requirements, contract ownership, operational safeguards, destructive
  effects, prerequisites, recovery limits, and existing approval requirements.
- Preserve evidence source identity, relevant measurement boundaries, failures,
  incomplete workloads, and synthetic-versus-real qualifications. Completed
  execution does not establish successful qualification; shorter elapsed time
  does not establish a speedup when workloads differ.
- Verify changed technical claims against their owners. Resolve contradictions
  from authoritative evidence; do not guess when evidence is unavailable.
- Keep enforceable invariants in their owning guardrail document. Link to them
  instead of creating competing rules elsewhere.
- Complete moves: update callers and links, remove stale copies, and preserve
  incoming anchors or provide redirects when renaming concepts or sections.

## Adding New Docs

Before creating a new doc, decide whether the concept already has a home. If it
does, update that doc instead.

Follow the repository's established taxonomy. Where these categories exist, use
these homes:

- `Overview`: project entry points, orientation, backlog, and reader starting
  pages.
- `Learning`: educational material, explanations, and topic walkthroughs that
  are not maintained product contracts.
- `Glossary`: terms, domain concepts, system maps, source domains, runtime
  domains, and narrow definitions.
- `Architecture`: guardrails, technical standards, testing standards, stack
  choices, and cross-cutting engineering rules.

For an Arcana docsite page:

1. Create the page in the owning folder.
2. Add it to that folder's `_meta.json`.
3. If a new folder is needed, add that folder to `docsite/docs/_meta.json`.
4. Add top nav in `docsite/docs/_nav.json` only for major reader entry points.
5. Link to existing canonical docs instead of redefining their concepts.
6. Run the docs build when available.

## Validation

Run the repository's required documentation checks. Inspect changed links,
contents targets, preserved anchors, and stale references; check rendered output
when navigation or layout changed. Review the diff for lost requirements,
safeguards, decisions, and evidence qualifications. A successful build does not
prove factual accuracy or semantic preservation.

## Output

When reporting the result, name:

- what was removed
- what was merged
- what moved
- what became the canonical home
- what validation ran
- any intentional duplication that remains and why
