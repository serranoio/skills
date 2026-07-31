---
name: milestone-verification
description: Audit trading system milestones M1-M7 by deriving proof checks from reqs.md and the current codebase, running deterministic pytest subsets, and writing docs/Mi-VERIFICATION.md reports with PASS/FAIL/TBD verdicts. Also update docs/Mi-CHECKPOINT.md milestone pages with the latest verification result and report path. When a milestone fails, diagnose root causes and implement the required fixes before re-verification.
---

# Milestone Verification

Produce milestone verification reports with derived checks and minimal ceremony.

Default to audit mode:
- Verify existing behavior and report gaps.
- Do not generate production code unless the milestone verdict is `FAILURE`/`FAIL`.

Use the `diagnose` skill at the start of each milestone audit to structure findings and avoid shallow checklisting.

## Workflow

1. Parse milestone claim from `reqs.md`

- Read the milestone section bounded by:
  - `<!-- MILESTONE:Mi:START -->`
  - `<!-- MILESTONE:Mi:END -->`
- Copy the milestone statement verbatim into the report.

2. Discover implementation and tests

- Discover source files in `src/` and test files in `tests/`.
- Use keyword heuristics and canonical test mapping to identify:
  - relevant modules/files
  - key proof tests expected for the milestone

3. Derive required proof tests

- Load canonical proof definitions from [references/canonical-proof-tests.md](references/canonical-proof-tests.md).
- For each required proof test, evaluate whether an existing test likely covers it.
- Mark each test as `exists` or `missing`.

4. Execute pytest subset

- Identify relevant tests with `rg` using milestone-specific keywords.
- Run only the subset needed to prove the milestone claim.
- Record exact command and result in the report.
- During this step only, extract test-English descriptions from executed tests and include them in the verification output.
- Use:
  - `uv run python skills/milestone-verification/scripts/extract_test_descriptions.py <executed test files...>`

Example flow:

```bash
rg -n "kalshi|ingest|stale|liquidity|weight" tests -S
uv run pytest -q tests/data/test_ingestion.py tests/data/test_feed.py
uv run python skills/milestone-verification/scripts/extract_test_descriptions.py tests/data/test_ingestion.py tests/data/test_feed.py
```

5. Read verdict and gaps

- `PASS`: all required proof tests exist and executed tests pass
- `FAIL`: any required proof test missing, failing, or pytest errors
- `TBD`: execution blocked by environment (treated as fail-closed)
- If verdict is `FAILURE`/`FAIL`, immediately enter remediation mode:
  1. Run `diagnose` on the concrete failure causes and define the minimum coherent fix set.
  2. Implement the code/test/config/doc changes required to resolve those causes.
  3. Re-run the relevant pytest subset and test-description extraction.
  4. Update verification artifacts with both initial failure evidence and post-fix results.
  5. Repeat until verdict is no longer `FAIL` or a hard blocker is identified.

## Output Contract

For each milestone `Mi`, write:

- `docs/Mi-VERIFICATION.md`
- Update `docs/Mi-CHECKPOINT.md` with:
  - latest verification date
  - verdict (`PASS`/`FAIL`/`TBD`)
  - Markdown link to `docs/Mi-VERIFICATION.md` (relative path)

Each report must include:

1. Milestone statement (verbatim)
2. What the code implements (modules, key functions/classes, wiring)
3. Required proof tests (exists/missing)
4. Execution results (commands, summary, failure excerpts)
5. Verified behaviors (parsed from tests)
6. Gaps and next actions

Linking requirements for docs:
- In `docs/Mi-VERIFICATION.md`, include a `Related Docs` section with a Markdown link to `docs/Mi-CHECKPOINT.md`.
- In `docs/Mi-CHECKPOINT.md`, include a `Verification` section with a Markdown link to `docs/Mi-VERIFICATION.md`.
- Use standard Markdown links so docs render with clickable navigation.

Commit rule after successful verification:
- If milestone verification verdict is `PASS`, create a git commit in the same run that includes:
  - `docs/Mi-VERIFICATION.md`
  - updated `docs/Mi-CHECKPOINT.md`
- Stage changes with `git add .` before creating the commit.
- Use a deterministic commit subject format: `docs(verification): Mi PASS verification update`.
- If the run started with `FAIL` and remediation changes were required, include those implementation files in the same commit.

## Live Trading Safety

If verification confirms M7 is `DONE` and `PASS`, notify user before any live enablement using this exact sentence:

`LIVE TRADING READY: M7 is DONE/PASS. Confirm before setting LIVE_TRADING_ENABLED=true.`
