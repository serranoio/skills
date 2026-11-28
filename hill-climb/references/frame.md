# Frame

Answer these before the first change. Find each answer in the request, the repo or its docs first; ask the owner only for what is theirs to decide. Write the answers at the top of the ledger.

| Question | Example |
| --- | --- |
| **Target.** What number, by when or within what budget? | 90 of 100; tonight |
| **Unit.** What exactly is scored? | each user journey, not each page |
| **Aggregation.** How do parts roll up? | a journey scores as its worst screen; the climb reports the mean and the count at target |
| **Metric.** What makes up the number, with weights? | nine criteria, points each, summing to 100 |
| **Where the metric comes from.** | the owner's stated philosophy, clause by clause |
| **Gate.** What may never be traded for points? | usability: contrast, text size, keyboard focus, no layout shift |
| **Out of scope.** What is not judged or not touched? | chart internals; the homepage's typeface |
| **Reference.** What already is what "good" looks like? | one existing page |
| **How a round is measured.** The exact commands. | a capture command, a test run repeated N times, a benchmark |
| **How a round merges.** The repo's gate and branch rules. | read them from the repo's agent instructions |
| **Standing preferences.** What the owner has already ruled. | nothing is deleted from this screen |

## Decisions to surface now

Look for anything that could cap the score no matter how much work is done, and ask about it before round one:

- a constraint the gate will fail on by design;
- a part with no way to satisfy a criterion (a view with no headline number);
- behaviour pinned by tests that the target needs changed;
- a metric criterion that contradicts a written rule.

For each: say what it blocks, how many units, and recommend an answer.

## When there is no metric yet

Derive one with the owner before starting: list criteria from what they say they want, give each a weight, and state for each what can be measured. Show the table and get it agreed. Do not start a climb on a metric the owner has not seen.
