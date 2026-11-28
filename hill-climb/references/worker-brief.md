# Worker brief

A worker starts with no context. When several run at once, write the shared part once to a file and have each read it, then add its own part in the prompt.

## Shared part

1. **Where and with whom.** The checkout. That others edit it at the same time. "Edit only files in your list. If you need something outside it changed, do not change it: say so in your report."
2. **What not to do.** No commits, no gate runs, no starting or stopping shared servers, no new branches or worktrees, no subagents, unless told otherwise.
3. **The goal and the reference.** The target, and what already is what "good" looks like, with paths to read first.
4. **How to check its own work.** The exact measuring command and how to read its output. That it must look at the result after every round, not only at the number.
5. **Who gives the real score.** "An independent grader scores this, and deducts for anything that measures well and looks or behaves wrong."
6. **No gaming.** Concretely, for this metric: what counts as satisfying the measurement without improving the thing. No removing or hiding information. No changing what tests or other code depend on without searching for it first.
7. **The owner's standing rulings** that bind the work.
8. **Hard rules** the repo's gate enforces, and the checks to run before reporting.
9. **Report format.** Files changed; its own measurement; choices it made that the owner might veto; every test run and every expectation changed; what it could not fix and why; what it needs changed outside its files.

## Per-worker part

- Its files, as an explicit list.
- Its findings, quoted from the grader's report with the named elements and the points at stake.
- A direction for anything that is a judgement call, or an instruction to leave it and report.
- When it is finished: a condition it can check itself.

## After a worker reports

- Read its "could not fix" and "needs changed outside my files" first: they are the next round's work.
- Anything it changed to satisfy the measurement, and every choice the owner did not ask for, goes into the ledger for the final report.
- Run the cross-cutting checks no single worker ran: typecheck, lint, the tests of code that depends on several workers' files.
