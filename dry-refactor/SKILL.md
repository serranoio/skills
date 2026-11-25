---
name: dry-refactor
description: Refactor code for DRYness after or during implementation. Use when a feature or bugfix introduces duplicated logic, repeated setup, repeated config transformations, repeated wrappers, repeated try-catch patterns, or repeated test/scenario setup that should be extracted into shared helpers, constants, interfaces, or utilities.
---

# DRY Refactor

Perform a focused duplication pass on the current task's changes.

This skill is usually invoked from `build-feature` or `fix-bug` after the first working implementation exists.

## Goal

Remove duplication that increases maintenance cost without turning the task into a broad stylistic rewrite.

Apply this recognition question:

If changing this logic would require updating multiple places, extract it now.

## High-Value Duplication Targets

Prioritize:
- repeated config object transformations
- repeated setup or initialization sequences
- repeated wrapper functions that differ only slightly
- repeated try-catch or setup-teardown patterns
- repeated literals, constants, or contract shapes
- repeated test or scenario harness setup

## Workflow

### 1. Scan for duplication introduced or exposed by the task

Compare the new code with adjacent code paths and identify repeated logic that now has more than one owner.

If the repository defines `bun run check:duplication` (jscpd), run it first and treat every reported clone as a required target; the gate allows zero.

Focus on:
- code added in this task
- nearby code that should now be consolidated
- test and scenario setup duplicated across files

### 2. Extract one source of truth

Refactor duplicated logic into the smallest shared unit that fits the codebase:
- shared utility
- helper function
- base abstraction
- shared constant
- shared type or interface
- shared scenario/test helper

Prefer local shared modules over over-engineered abstractions.

### 3. Preserve behavior

The purpose is maintainability, not feature expansion.

After refactoring:
- existing behavior must remain the same
- public contracts must remain stable unless the task explicitly changes them
- naming should become clearer, not more abstract for its own sake

### 4. Recheck callers

Verify every caller now uses the shared path consistently. Do not leave partial migrations unless there is a clear reason documented in the task.

### 5. Report what was consolidated

Summarize:
- what duplication was removed
- what shared abstraction now owns it
- any remaining intentional duplication and why it stayed

## Guardrails

- do not perform unrelated cleanup
- do not invent abstractions for single-use code
- do not move code across package boundaries using relative imports in a monorepo
- do not keep duplicate setup in tests or scenarios when it can be extracted cleanly
- do not stop at identifying duplication; refactor it when safe to do so
