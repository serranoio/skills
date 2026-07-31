---
name: init-project
description: Initialize a new engineering project from an implementation-plan.md artifact. Use when Codex needs to take a reviewed implementation plan and turn it into a concrete Turborepo monorepo scaffold, AGENTS.md operating contract, scenario workflow, command registry, docs site, and repo-level quality gates.
---

# Init Project

Initialize a new repository using an `implementation-plan.md` artifact as the implementation requirements source. The planning artifacts for this workflow may live in `.plan-funnel/`, `docs/docs/`, or another user-chosen planning location. Derive verification requirements from the plan's scenario coverage, acceptance criteria, and verification hooks.

Use this skill after planning is complete and the work needs to become a real repo scaffold. Do not use it for fuzzy discovery or scope definition.

## Workflow

Follow these steps in order:

1. Read the reviewed planning artifacts, using `implementation-plan.md` as the implementation source of truth.
2. Extract the verification source of truth from `implementation-plan.md`, including scenario coverage, acceptance criteria, and verification hooks.
3. Run `bunx create-turbo@latest` as the first scaffold command to initialize the Turborepo.
4. Write `AGENTS.md` early so future work inherits the project contract.
5. Create the root command registry in `package.json` and wire package-level workflows through Turborepo.
6. Delete the generated `apps/` directory and use `packages/` for application workspaces.
7. Initialize docs in the top-level `docs/` directory and initialize frontend and backend workspaces in `packages/ui` and `packages/backend` when the plan requires them.
8. Scaffold scenario execution as a dedicated CLI surface that is separate from the UI and backend product code.
9. Wire scenario execution, lint, typecheck, observability artifacts, commit workflow, and quality-gate hook strategy before calling the scaffold complete.

## Core Outputs

Create and configure these as part of the initial scaffold:

- root `package.json` as the single discovery and entry point for every runnable command in the repo
- installed workspace dependencies and generated lockfiles required for the scaffolded commands to run immediately
- `turbo.json` with the initial pipeline graph
- a Turborepo monorepo initialized with `bunx create-turbo@latest` as the first scaffold command
- no `apps/` directory in the final scaffold
- `packages/ui` for the frontend workspace when the plan includes a UI
- `packages/backend` for the backend workspace when the plan includes a backend
- `AGENTS.md` with the required repo rules and workflow instructions
- `docs/` with an initialized Rspress site as a top-level directory
- the planning artifact location preserved when one already exists
- project structure for the implementation described by `implementation-plan.md`
- top-level `scenarios/` containing scenario definitions separate from product code
- a dedicated scenario CLI implementation that is separate from `packages/ui` and `packages/backend`
- a working scenario harness and artifact output locations described by the implementation plan's verification requirements
- at least one deterministic scenario implemented and passing through the real scenario CLI before the scaffold is called complete
- native Codex stop-hook configuration when the installed Codex build exposes documented hook support
- an active `.git/hooks/pre-commit` hook installed as the required fallback and backstop from the beginning

## Required Stack

Enforce these defaults unless the reviewed plan explicitly overrides them:

- repository is a Turborepo monorepo
- bootstrap must execute the required install commands so docs, lint, typecheck, scenario, and E2E entrypoints are runnable immediately
- Python uses `uv`, `ruff`, and `typer`
- JavaScript uses TypeScript and Bun
- prefer Bun APIs where practical
- Bun CLIs use `commander`
- scenario execution is exposed as a dedicated CLI surface separate from product code
- frontend uses Lit and Web Awesome
- browser automation and end-to-end testing use Playwright

Do not scaffold npm, pnpm, Jest, Vitest, or Node-first workflows.

## Repo Contract

Create a repository that follows these rules:

1. The repository is a Turborepo monorepo.
2. Root `package.json` is the single command registry.
3. Every runnable workflow must be exposed through root `package.json` scripts, even when the underlying tool is Python or a workspace-local package.
4. `turbo.json` defines the repo task graph for build, lint, typecheck, docs, and scenario workflows as applicable.
5. `docs/` contains an initialized Rspress site.
6. The final scaffold does not keep an `apps/` directory.
7. UI work lives in `packages/ui` when the plan includes a frontend.
8. Backend work lives in `packages/backend` when the plan includes a backend.
9. Scenario definitions live in top-level `scenarios/`, separate from product code.
10. Scenario execution is implemented as a dedicated CLI surface separate from `packages/ui` and `packages/backend`.
11. The scaffold must include a working scenario harness, not placeholders only.
12. Python tooling is configured through project files and run via `uv`.
13. JavaScript is TypeScript-only.
14. Bun is the only JavaScript runtime and package manager used by the scaffold.
15. Any browser-based automation uses Playwright.

## AGENTS.md Contract

Ensure `AGENTS.md` states these rules explicitly:

- the project is scaffolded from planning artifacts, with `implementation-plan.md` serving as the implementation requirements source
- the project derives verification requirements from `implementation-plan.md` scenario coverage, acceptance criteria, and verification hooks
- the repository is a Turborepo monorepo
- scaffold the Turborepo by running `bunx create-turbo@latest` as the first scaffold command
- root `package.json` is the single discovery and entry point for all commands
- setup must install the repo dependencies and leave the repo runnable immediately after scaffold completion
- `docs/` contains an initialized Rspress site
- the final scaffold does not keep an `apps/` directory
- UI work lives in `packages/ui`
- backend work lives in `packages/backend`
- scenario definitions live in top-level `scenarios/`, separate from product code
- scenario execution is delivered as a dedicated CLI surface, separate from UI and backend implementation code
- the scaffold must ship with a working scenario harness and at least one passing deterministic scenario, not placeholders only
- Python uses `uv`, `ruff`, and `typer`
- JavaScript uses TypeScript, Bun, `commander`, and Bun APIs where practical
- frontend uses Lit and Web Awesome
- browser automation and end-to-end work use Playwright
- no unit tests
- no generic automated tests beyond scenario and end-to-end testing
- a scenario passes when its CLI-driven scenario run or E2E run succeeds
- scenario files and assertions are governed by the repo's scenario policy
- after each passed scenario, create a Git commit
- a pre-commit hook must run lint and typecheck across the repo
- when native Codex stop hooks are supported and documented by the installed Codex build, configure a stop hook that runs lint and typecheck before ending work
- when native Codex stop hooks are not supported or not documented by the installed Codex build, do not claim to configure one; rely on the pre-commit hook instead
- lint and typecheck failures must be fixed before a scenario is considered complete

## Testing Policy

Enforce this testing policy in the scaffold and in `AGENTS.md`:

- do not scaffold unit tests
- do not instruct future agents to add unit tests by default
- allow only scenario testing and end-to-end testing as the automated validation model
- treat a successful CLI-driven scenario run or E2E run as the pass condition for a scenario
- run the install/bootstrap commands during scaffolding, not just document them
- scaffold the harness, commands, and artifact locations needed by the implementation plan's verification requirements
- implement a real CLI-driven scenario harness during scaffold creation; do not leave scenario support as placeholders or TODOs

## Scenario Workflow

Create the initial scenario workflow for the repo based on the implementation plan's scenario coverage, acceptance criteria, and verification hooks.

At minimum:

1. Define where scenario files, assertions, or scenario instructions live.
2. Keep scenario definitions separate from product code, with top-level `scenarios/` as the default location.
3. Implement the scenario harness as a dedicated CLI surface, separate from `packages/ui` and `packages/backend`.
4. Define where scenario-run artifacts live.
5. Provide root `package.json` commands to run one scenario, impacted scenarios, and the full scenario suite when the strategy calls for them.
6. Provide root `package.json` commands to run lint and typecheck.
7. Wire the scenario-related tasks into `turbo.json` when multiple workspaces participate in those flows.
8. Execute the install/bootstrap commands so the root workflows are runnable immediately.
9. Prove the harness works by running at least one deterministic scenario through the real CLI.
10. Configure the repo so a passed scenario leads to a Git commit.

A scenario is complete only when:

1. the scenario run succeeds
2. lint passes
3. typecheck passes
4. at least one deterministic scenario has been executed successfully through the real scenario CLI
5. any required docs and E2E commands for the scaffold execute successfully
6. the resulting change is committed to Git

## Git and Quality Gates

Prefer a native Codex stop hook that runs the full-project lint and typecheck commands, but only when the installed Codex build exposes documented support for configuring that hook.

Always configure a real `.git/hooks/pre-commit` hook that runs the full-project lint and typecheck commands. Do not leave hook activation as a manual follow-up step.

Do not create a duplicate tracked hook under `.githooks/` when the requirement is full out-of-the-box enforcement from the first clone. Install the canonical hook directly in `.git/hooks/pre-commit`.

If lint or typecheck fails:

- do not treat the scenario as complete
- fix the failures
- rerun the checks
- only then allow the commit to proceed

If native Codex stop hooks are unavailable, undocumented, feature-gated off, or otherwise unsupported in the current Codex installation:

- do not invent or imply a native hook configuration
- state that the repo is using `.git/hooks/pre-commit` as the enforced fallback
- keep lint and typecheck commands discoverable at repo root

Prefer simple, discoverable hooks and commands over hidden automation.

## Command Rules

All user-facing commands must be runnable from repo root.

Expose commands in root `package.json` for:

- setup
- docs
- ui
- backend
- lint
- typecheck
- scenario runs
- scenario CLI help or discovery
- scenario artifact inspection if the strategy requires it
- E2E runs
- any Python entrypoints
- any Bun CLI entrypoints
- any Turborepo orchestration commands needed to run workspace tasks coherently

Do not leave important workflows discoverable only through standalone scripts or docs prose.

The skill must run the necessary install commands during initialization, generate the lockfiles, and verify that these root workflows execute successfully before the scaffold is called complete:

- setup
- docs
- lint
- typecheck
- scenario CLI help or equivalent command-surface verification
- one deterministic scenario run through the real scenario CLI
- E2E, or a clearly marked scaffold-safe placeholder E2E command when the plan has not yet implemented real browser scenarios

## Known Blockers And Fixes

Record scaffold-time blockers and fix them before declaring the scaffold complete.

Observed blockers that should now be treated as part of the standard init-project checklist:

- Missing Python tooling dependency for a wired root command, such as `ruff` not being present even though `lint` calls it.
  Fix: add the missing tool to `pyproject.toml`, rerun `uv sync`, then rerun the root command.
- Scaffold declared complete before install/bootstrap commands were actually executed.
  Fix: run `bun install`, `uv sync`, and any workspace-specific bootstrap commands during initialization, then validate the root docs, lint, typecheck, scenario, and E2E workflows before finishing.
- Scenario scaffolding stopped at files or placeholders without a runnable CLI.
  Fix: implement the dedicated scenario CLI surface, wire root commands to it, and prove it works by running at least one deterministic scenario before calling the scaffold complete.
- TypeScript config covering files that need Node types, such as docs config files, without `@types/node` or an aligned `tsconfig` include list.
  Fix: add `@types/node` to the relevant workspace or root dev dependencies and ensure `tsconfig` includes the files that lint and typecheck actually inspect.
- Rspress config API drift, such as assuming `defineConfig` exists when the installed `@rspress/core` version expects a typed config object export.
  Fix: inspect the installed package typings and match the scaffolded config to the real exported API instead of assuming an older example still applies.
- Typer single-command behavior hiding the intended subcommand shape, causing `python -m <pkg> run ...` to fail with an unexpected argument error.
  Fix: add an explicit `@app.callback()` when the harness should behave as a command group, then validate the exact CLI contract from the implementation plan's verification requirements.
- ESLint project-configuration mismatches where `parserOptions.project` excludes files that the lint command traverses.
  Fix: align the linted file set with the `tsconfig` include list or narrow the lint command so every linted TypeScript file belongs to a configured project.
- Native Codex stop-hook support not being clearly documented by the installed build.
  Fix: do not claim a stop-hook setup; install `.git/hooks/pre-commit` as the enforced fallback and state that choice explicitly in the scaffold.

## References

Read the relevant reference files when the plan includes these areas:

- frontend scaffold with Lit and Web Awesome: `references/frontend-lit-webawesome.md`
- docs scaffold with Rspress: `references/rspress.md`

## Guardrails

- Do not start from vague requirements. Require a real `implementation-plan.md` artifact.
- Do not guess the scenario model. Derive it from the implementation plan's scenario coverage, acceptance criteria, and verification hooks.
- Do not scaffold a single-package repo by default; the default is a Turborepo monorepo initialized with `bunx create-turbo@latest` unless the reviewed plan explicitly justifies a different repo topology.
- Do not keep the generated `apps/` directory in the final scaffold.
- Do not place docs under `packages/`; docs stay in the top-level `docs/` directory.
- Do place application workspaces under `packages/`, with `packages/ui` for the frontend and `packages/backend` for the backend when those surfaces exist.
- Do not embed scenario definitions or the scenario harness inside product application code when a separate CLI surface can own them.
- Do not add testing frameworks for unit tests.
- Do not introduce Node-first package management.
- Do not hide commands outside root `package.json`.
- Do not consider placeholder scenario files sufficient for scaffold completion.
- Do not consider the scaffold complete until install/bootstrap commands have been run, docs/lint/typecheck/scenario/E2E workflows execute from the root command surface, a native Codex stop hook is configured only when supported, and a real `.git/hooks/pre-commit` hook is installed as the fallback backstop.
