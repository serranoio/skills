---
name: red-button-maintanence
description: Pause and resume this repository's automation for database maintenance. Use when the user asks for "red button maintenance", "red-button-maintanence", "red-button-maintenance", a maintenance window, pausing Munchkins, stopping live/backtest writers, clearing ingestion/backfill/baseline blockers, or safely resuming `bun run munchkins daemon`, `bun run live:supervised`, backtests, ingestion, or other SQLite writers.
---

# Red Button Maintenance

Use this skill to create a controlled maintenance window around the shared
Kalshi SQLite database and the repository automation loops.

## Core Rule

Do not run bulk DB maintenance while uncontrolled writers are active. The common
writers are:

- `bun run munchkins daemon`
- `bun run live:supervised`
- `bun run cli live`
- `bun run cli ingest`
- `bun run cli backfill-market-meta`
- `bun run cli baseline record`
- `bun run cli baseline compare`
- `bun run cli backtest run`
- `bun run scenario:all` or scenarios that run live/backtest paths

SQLite WAL allows concurrent readers, but these commands can still contend as
writers. A non-empty `sync_status.ingest_event_cursor` means ingestion was
interrupted before completion; live supervision may make maintenance harder, but
it does not create that cursor by itself.

## Pause Procedure

1. Inspect current automation state:

```bash
bun run munchkins status
bun run cli live-health
bun run cli status
```

2. Ask the user to stop foreground long-running terminals when they are
running, especially:

```bash
bun run munchkins daemon
bun run live:supervised
bun run cli backtest run ...
```

Prefer Ctrl+C in the owning terminal. Do not kill processes unless the user
explicitly approves it.

3. Explain the distinction:

- `bun run munchkins daemon` restarts the scheduled loop.
- `bun run munchkins resume <run-id>` resumes one interrupted persisted run.

If a daemon run is interrupted, check `bun run munchkins status` after stopping
the daemon and resume specific runs only when status shows a run id worth
resuming.

## Maintenance Window

Run the requested maintenance with focused commands. For market-validity
maintenance, the normal sequence is:

```bash
bun run cli ingest
bun run cli backfill-market-meta
bun run cli status
```

Treat `bun run cli status` as the proof point. The ingest maintenance window is
not complete until the incomplete-ingestion warning is gone.

If a command fails with `database is locked` or another SQLite busy error after
the known writers are stopped, report that as a real blocker and capture the
failing command/output.

## Resume Procedure

Restart long-running services in this order unless the user directs otherwise:

```bash
bun run live:supervised
bun run munchkins daemon
```

Then verify:

```bash
bun run cli live-health
bun run munchkins status
```

If `munchkins status` shows interrupted persisted runs, resume the specific run:

```bash
bun run munchkins resume <run-id>
```

Do not assume `bun run munchkins daemon` resumes a specific interrupted run; it
only restarts scheduled operation.

## Documentation

When this procedure changes repository state or resolves a blocker, document:

- which writers were paused
- which maintenance commands ran
- whether `bun run cli status` cleared the ingest cursor
- which services were restarted
- any run ids resumed with `bun run munchkins resume <run-id>`

For this repository, put durable operational evidence under
`docs/docs/operations/` when it is part of the System Profit Loop.
