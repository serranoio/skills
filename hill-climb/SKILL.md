---
name: hill-climb
description: "Climb one measurable number toward a target over repeated rounds, unattended, with an independent grader scoring every round. Use when the user asks to hill climb, to get a score, grade, pass rate, speed or other metric to a target, to improve something overnight or until it reaches N, or to keep iterating until a number is met."
---

# Hill Climb

Run a loop that raises one number toward a target without the builder grading its own work.

Three roles, never merged:

- **Orchestrator** (you): frames the climb, ranks findings, briefs workers, looks at results, merges, decides when to stop. Makes no score.
- **Worker** (subagent): changes the product. Reports what it did and what it could not do.
- **Grader** (a different subagent, fresh each round): scores. Never edits.

## The loop

1. **Frame.** Fix the target, the unit scored, the metric and the gate before any change. Follow [references/frame.md](references/frame.md). Start the ledger: [references/ledger.md](references/ledger.md).
2. **Baseline.** Send a grader before the first edit. Brief it with [references/grader-brief.md](references/grader-brief.md). Post the baseline.
3. **Rank.** Order the grader's findings by points at stake times how many units show them. Split them:
   - *needs the owner* (a design choice, a tradeoff, a rule change): ask once, now, with a recommendation; park them and keep going.
   - *open*: assign to workers.
4. **Work.** Brief workers with [references/worker-brief.md](references/worker-brief.md). Parallel workers own disjoint files and separate checkouts. Follow the repo's own rules for branches, worktrees and checks. When one worker finishes first, pass the other every name, string or interface it changed.
5. **Look.** Combine the workers' branches and run the thing once on the combined result: no worker ran against the others' changes. Open the screenshot, read the output. If it plainly is not better, send it back instead of spending a grader on it.
6. **Grade.** Send a new grader, in its own checkout of the combined result so the repo's gate can run beside it. Record its score, not a tool's and not a worker's.
7. **Merge or discard.** A round that gains merges through the repo's own gate. A round that loses is discarded whole. Never leave half a round merged.
8. **Stop or repeat from 3.**

## Stop rules

Stop on the first that holds, and say which:

- the target is met;
- two rounds in a row without gain;
- every remaining finding needs the owner;
- the budget (time, rounds or cost the owner gave) is spent.

Never wait on the owner. Park what needs them and climb the rest.

Before stopping, stop every server and process the climb started and remove its checkouts. Identify a process by its working directory, never by its name: other sessions run the same commands.

## Rules that keep the number honest

- The metric's definition is frozen at the baseline. If the measuring tool is found wrong, fix it between rounds, say so, and mark every score it affected.
- A constraint is a pass/fail gate beside the score, never points inside it. A unit that fails the gate has no score.
- Score the unit the owner cares about, and score it at its worst part. Confirm the unit in the frame: grading the wrong unit wastes a round.
- When a tool and the grader disagree, the grader wins and the gap is reported. A tool score is a list of defects, not a grade.
- A change made only to satisfy the metric (a marker added, a role swapped, information hidden) is named in the report, and reverted if it changes nothing a person would notice.
- A failing check that also fails without the round's changes is named and not chased. Prove it: run that check on the base before merging.
- A state nobody saw scores as absent. A fix nobody reproduced is reported as unproven, however sound its reasoning.
- A state or failure case another test already proves is not staged again in the scored unit to win points, and its absence costs no points. Before a worker adds one, search for that test; if it exists, name it in the frame and leave the case out.
- A worker that finds a product fault behind a finding reports it; it does not reword the measurement around it. The fault becomes the next round's work.
- Reuse a worker across rounds (it keeps the brief and the code in mind); never reuse a grader.

## Report

End with, in this order:

1. The score: target, baseline, each round, final. One table.
2. Why it stopped.
3. What is parked for the owner, each with a recommendation.
4. What merged and what was discarded.
5. What was never proven: scores a grader did not confirm, states nobody saw, checks not run.
6. Every change the owner did not ask for, for veto.
