# Lit + Web Awesome

Use this reference when the reviewed plan includes a frontend.

Initialize the Turborepo first with `bunx create-turbo@latest`. In the final scaffold, do not keep `apps/`; place the frontend workspace in `packages/ui`.

## Required Frontend Stack

- Use Lit for application components.
- Use TypeScript for all frontend code.
- Use Web Awesome for UI primitives.
- Use Bun for dependency management and command execution.

## Baseline Frontend Pattern

Follow this structure:

- create a frontend entry file that imports Web Awesome CSS first
- call `setBasePath(...)` for Web Awesome assets
- register Web Awesome components through a dedicated module such as `webawesome-all.ts`
- import app components and pages from the entry file
- keep each Lit element's styles in a separate `*.styles.ts` file

Representative pattern from `vagus-3`:

- `src/ui/main.ts` imports `@awesome.me/webawesome/dist/styles/webawesome.css`
- `src/ui/main.ts` calls `setBasePath("/app/webawesome")`
- `src/ui/main.ts` imports `./webawesome-all`
- elements use `static styles = [styles]`
- styles live in sibling `*.styles.ts` files

## Lit Element Rules

- Extend `LitElement`.
- Use `@state()` for reactive internal state.
- Use `@query()` for DOM access instead of `shadowRoot?.querySelector(...)`.
- Define custom elements explicitly with `customElements.define(...)`.
- Keep render logic in the element and move nontrivial styling into separate style modules.

Representative pattern:

```ts
import { LitElement, html } from "lit";
import { query, state } from "lit/decorators.js";
import styles from "./config-page.styles";

export class ConfigPageElement extends LitElement {
  static styles = [styles];

  @state()
  private errors: string[] = [];

  @query(".config-input")
  private _configInputElement!: HTMLTextAreaElement;

  render() {
    return html`...`;
  }
}
```

## Web Awesome Usage Rules

- Prefer Web Awesome components over custom controls when an appropriate primitive exists.
- Use event handlers such as `@wa-input` and `@wa-change` for form primitives.
- Use components like `wa-button`, `wa-input`, `wa-select`, `wa-option`, `wa-textarea`, `wa-card`, `wa-tab-group`, `wa-tab`, and `wa-tab-panel` before building custom equivalents.
- Keep Web Awesome registration centralized in a dedicated module.

Representative form pattern:

```ts
html`
  <wa-select label="Status" @wa-change=${this.onStatusChange}>
    <wa-option value="">All</wa-option>
    <wa-option value="running">Running</wa-option>
  </wa-select>
  <wa-input label="Search" @wa-input=${this.onSearch}></wa-input>
  <wa-button variant="brand" @click=${this.onSubmit}>Run</wa-button>
`;
```

## Styling Rules

- Keep element styles in separate files.
- Define clear CSS variables at the host level for color, spacing, radius, and typography.
- Use responsive layouts directly in the style module with media queries.
- Preserve the project's existing visual language if one exists.

## Scaffold Guidance

When bootstrapping the frontend:

1. After the Turborepo exists, scaffold the frontend inside `packages/ui`.
2. Add `lit` and `@awesome.me/webawesome` dependencies.
3. Create the frontend entry file and import Web Awesome CSS.
4. Create a centralized Web Awesome registration module.
5. Create at least one shell element and one representative page or component with separated styles.
6. Expose any frontend build or dev commands through root `package.json`.
