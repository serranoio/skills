# Ledger

One file per climb, in a folder the repo ignores (or the session's scratch folder). It lets a long run survive a context reset: reread it before every round. It is a run log, not a plan.

```markdown
# Hill climb: <what> to <target>

## Frame
Target: …  Unit: …  Aggregation: …
Metric: <criteria and points, or a path>
Gate: …
Out of scope: …
Measure with: <commands>
Merge with: <the repo's gate and branch rule>
Budget: …

## Rounds
| Round | Score (grader) | Units at target | Gate | Merged as | Grader report |
| --- | --- | --- | --- | --- | --- |
| baseline | … | … | … | n/a | <path> |
| 1 | … | … | … | <commit> or discarded | <path> |

## Parked for the owner
- <finding>: blocks <n units>. Recommend: … Asked: <when>.

## Unasked changes, for veto
- <change>: <why it was made>.

## Measuring-tool faults
- <fault>: found round <n>, fixed round <n>, scores affected: …

## Not proven
- <what no grader or check confirmed>.
```

Update it at the end of each step of the loop, not only at the end of a round.
