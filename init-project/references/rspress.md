# Rspress

Use this reference when the reviewed plan includes project documentation.

## Initialization Rule

Initialize the Turborepo first with:

```bash
bunx create-turbo@latest
```

Then initialize the docs site with:

```bash
bun create rspress@latest
```

Place the generated site in `docs/`.

After initialization, keep docs as a dedicated Bun package under `docs/` and expose all user-facing docs commands from the root `package.json`.

## Required Docs Pattern

Follow this structure:

- `docs/package.json`
- `docs/rspress.config.ts`
- `docs/docs/index.md`
- `docs/docs/` for documentation pages
- `docs/docs/public/` for static assets when needed

Representative pattern from `vagus-3`:

- the docs site is its own Bun package in `docs/`
- `docs/rspress.config.ts` sets `root` to the nested docs content directory
- root commands delegate into `docs/` with `bun run --cwd docs ...`

## Root Command Wiring

Expose root `package.json` scripts for docs workflows. Prefer commands like:

- `dev:docs` -> `bun run --cwd docs dev`
- `build:docs` -> `bun run --cwd docs build`

Do not make users change directories to discover the docs workflow.

## Rspress Config Pattern

Use a config shaped like this:

```ts
import * as path from "node:path";
import { defineConfig } from "@rspress/core";

export default defineConfig({
  root: path.join(__dirname, "docs"),
  title: "Project Docs",
});
```

Keep the config small and explicit. Add sidebar or theme config only when the reviewed plan requires it.

## Home Page Pattern

Use `docs/docs/index.md` as the canonical landing page. Rspress home frontmatter is appropriate for a docs portal that points to plans, runbooks, or test artifacts.

Representative structure:

```md
---
pageType: home

hero:
  name: Project Docs
  text: Project documentation powered by Rspress
---
```

## Scaffold Guidance

When bootstrapping docs:

1. Run `bunx create-turbo@latest` first to initialize the Turborepo.
2. Run `bun create rspress@latest` and place the site in `docs/`.
3. Keep the generated docs package self-contained as a top-level directory, not under `packages/`.
4. Wire docs commands into the root `package.json`.
5. Add the initial landing page and any plan or runbook pages required by the reviewed plan.
6. Ensure `AGENTS.md` and `README.md` reference the root docs commands instead of local `docs/` commands only.
