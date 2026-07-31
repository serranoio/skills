# Architecture

Use architecture when the user requests architecture, or when coherent actions require creating or materially changing architecture.

Before defining architecture, use `grill-me` and follow the `Grill Rule` in `SKILL.md`.

## Resolve

Resolve the architecture decisions needed to support the guiding policy and coherent actions:

- Boundaries and ownership.
- Data flow and control flow.
- Integration points and dependencies.
- Migration or rollout constraints.
- Failure modes and validation.

Keep the architecture as small as the diagnosis allows. Avoid implementation work unless the user explicitly asks to implement, apply, patch, commit, or otherwise perform the change.
