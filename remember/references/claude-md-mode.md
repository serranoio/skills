# CLAUDE.md Mode

Extract learnings and save to CLAUDE.md.

## 1. Analyze the Conversation

Scan for:

- **Corrections**: User said "no, do X instead"
- **Explicit preferences**: "I prefer X over Y", "always use X"
- **Failed approaches**: What didn't work and how it was resolved
- **Discovered patterns**: "Always run X after Y"
- **Project-specific knowledge**: Codebase conventions, API details

## 2. Categorize Learnings

- `[Project]` - Specific to this codebase/project
- `[Preference]` - User's general preferences
- `[Pattern]` - Workflow patterns or rules
- `[Fix]` - Solutions to problems encountered

## 3. Propose to User

```text
I found these learnings from our conversation:

1. [Category] Learning description
2. [Category] Learning description

Save to:
- Project CLAUDE.md: .claude/CLAUDE.md (project-specific)
- Global CLAUDE.md: ~/.claude/CLAUDE.md (applies everywhere)

Which learnings should I save, and where?
```

## 4. Save on Confirmation

1. Append learnings to the chosen CLAUDE.md file(s)
2. Use imperative format (e.g., "Always use bun instead of npm")
3. Group under relevant section headers
