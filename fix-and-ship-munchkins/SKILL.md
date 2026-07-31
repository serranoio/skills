---
name: fix-and-ship-munchkins
description: Fix and ship changes to the local Munchkins package, including upstream patching, validation, npm publishing, registry verification, and downstream consumer updates. Use when the user asks to fix, ship, release, publish, verify, or consume `@serranolabs.io/munchkins`, especially after a Munchkins agent/CLI/workflow failure, stdin/prompt regression, GitHub Actions npm trusted-publish failure, package-version bump, or downstream repo dependency update.
---

# Fix And Ship Munchkins

Use this skill to make a Munchkins package fix real: patch the upstream repo, validate it, publish the npm release through the repo's release workflow, prove the registry contains it, then update any consumer repo that needs the new version.

## Repos

- Upstream package repo: `/Users/davidserrano/Documents/dev/ai/munchkins`
- Common consumer repo from recent work: `/Users/davidserrano/Documents/dev/ai/insider-trading`

Always confirm paths from the current request before editing. The active shell may start in a consumer repo, but package fixes belong in the upstream Munchkins repo.

## Workflow

1. Diagnose in the consumer repo only as far as needed to identify the Munchkins failure.
2. Switch to the upstream Munchkins repo for package code, tests, release workflow, and npm publishing fixes.
3. Inspect current state:

```bash
git status --short --branch
git log -5 --oneline
npm view @serranolabs.io/munchkins version
```

4. Patch the smallest upstream code or workflow change that addresses the release blocker.
5. Run focused tests first, then package gates:

```bash
bun test <focused-test-file>
bun run lint
bun run typecheck
```

6. Commit the upstream fix before attempting a release.
7. Release through the repo's existing release mechanism. Do not hand-edit package versions unless the repo's release process requires it.
8. Watch the publish workflow until terminal. If it fails, inspect the failure, patch upstream, commit separately, and retry with a new release version.
9. Verify the registry, not just local git:

```bash
npm view @serranolabs.io/munchkins dist-tags version time.modified --json
```

10. Update consumer repos only after npm shows the new `latest`.
11. In each consumer, install the exact published version, commit that bump separately, and run the minimum check that proves the original failure path works.

## Release Failure Patterns

If GitHub Actions fails during trusted publishing, treat the workflow as part of the package:

- `npm@latest` may fail in Actions with missing `sigstore` or related dependency resolution errors. Pin npm to a known working version in `.github/workflows/publish.yml`, then commit and publish the next patch version.
- A release commit/tag can exist while npm did not publish. Do not claim success until `npm view` shows the new version and `latest` points at it.
- If `bun install` in a consumer cannot see the new version because of cache, retry with `bun install --no-cache` after verifying npm itself shows the version.

## Prompt/Stdin Regression Pattern

For Codex-backed Munchkins agent fixes:

- Preserve prompt delivery through stdin when Codex needs it.
- Suppress noisy stdin preludes or repeated stdin messages in launched agents.
- Validate with focused tests around the agent CLI builder or launch path.
- Launch a real downstream Munchkin command after publishing to verify the package behaves in the consumer repo.

## Consumer Update

In a consumer repo:

```bash
bun install --no-cache
bun pm ls @serranolabs.io/munchkins
git diff -- package.json packages/agents/package.json bun.lock
git commit -m "chore: update munchkins to <version>"
```

Adjust package paths for the repo. If the consumer has dirty unrelated work, do not mix it into the dependency bump. If a Munchkins integration path intentionally commits operator work, report that explicitly.

## Reporting

End with concrete proof:

- Upstream commit(s)
- Published npm version and dist-tag
- Consumer dependency-bump commit(s), if any
- Checks run and their pass/fail result
- Any dirty worktree state left behind

Do not say "published" based only on a local release commit, tag, or passing workflow step. Say "published" only after the npm registry confirms the version.
