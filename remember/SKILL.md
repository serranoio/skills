---
name: remember
description: "Extract concise, reusable learnings from the current conversation and propose saving them. Two modes: (1) /remember with no arguments extracts durable learnings for CLAUDE.md such as preferences, patterns, project knowledge, and engineering lessons. (2) /remember with a skill name extracts improvements for that skill's SKILL.md such as new workflows, edge cases, better approaches, implementation details, and testing guidance. Analyze the full conversation automatically, prefer concrete operational knowledge over summary, and propose changes for user approval."
---

# Remember

Extract learnings from the conversation and propose saving them.

## Mode Detection

- **No arguments** (`/remember`): Extract learnings for CLAUDE.md → See [claude-md-mode.md](references/claude-md-mode.md)
- **With skill name** (`/remember pdf`): Extract learnings to improve that skill → See [skill-mode.md](references/skill-mode.md)

## Core Principle

Both modes follow the same pattern:

1. Analyze the full conversation for relevant learnings
2. Prefer concrete, reusable operational knowledge over narrative summary
3. Categorize and format the findings
4. Propose changes to the user
5. Apply only after user confirmation
