# Grader brief

A grader starts with no context. Give it everything below, in the prompt. Use a new grader each round; point it at the previous round's report so it uses the same method.

## What the prompt must contain

1. **Role.** "You are an independent grader. You did not build this. Do not edit any file, commit, or start or stop anything beyond the commands given. Be strict and specific."
2. **Where.** The checkout path, the tool to use, a scratch folder for its files.
3. **How to measure.** The exact commands, one unit at a time when units share a machine or a server, with timeouts. Where results land and how to read them. What to clean up afterwards.
4. **What to do when a measurement fails.** Record it as failed with the first error line, use the fallback command if there is one, move on. Never fix.
5. **The criteria.** The full table: each criterion, its points, what it means. The reference that defines "good". What is out of scope, including every state or failure case another test already proves, with that test named: its absence from the unit costs no points. What is known and deliberate, so it is reported once and not double counted.
6. **How to judge.** Start from the measured score. Adjust only on specific evidence, in either direction, naming the evidence. Tell it what a tool cannot see and it can. Tell it how many units to inspect directly and which (the lowest, plus ones that differ).
7. **How to score a unit.** The aggregation from the frame, for example the lowest part.
8. **Output.** The full report as its final message. A subagent may not be allowed to write files: the orchestrator saves the report beside the ledger.

9. **The previous round's findings**, listed, with the instruction to mark each fixed, partly or not, with evidence, and to restore points only for what it saw fixed.
10. **What a worker may have gamed** this round, named concretely, to be checked.

## What the report must contain

- One table: unit, measured score, adjusted score, previous round's score, gate result.
- Overall: units at target, mean, both against the previous round.
- The findings that recur across the most units, each with the named element or location, the criterion, how many units show it and the points at stake. Separate what the tool measured from what only inspection showed.
- Per unit: what was inspected, each adjustment with its evidence, the most valuable fixes.
- Everything in the tool's findings that inspection contradicts.
- Facts only.

## Checks on the grader

- It inspected what it scored. A score with no inspected evidence is the tool's score, and is labelled so.
- Its adjustments name evidence a person could check.
- It did not edit anything: confirm the checkout is clean.
