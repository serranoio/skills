# Skill Improvement Mode

Extract learnings to improve a skill's SKILL.md.

## 1. Locate the Skill

Search for the skill by name:

1. Check `skills/<skill-name>/SKILL.md`
2. Check `<skill-name>/SKILL.md`
3. If not found, ask user for the path

## 2. Analyze Conversation for Skill-Relevant Learnings

Scan for:

- **New workflows**: Procedures discovered that the skill should document
- **Edge cases**: Scenarios the skill didn't handle well
- **Better approaches**: Improved methods found during usage
- **Missing instructions**: Things Claude had to figure out that should be explicit
- **New scripts needed**: Repetitive code that should become a bundled script
- **Implementation details**: Concrete technical decisions, integration details, or failure handling worth preserving
- **Testing guidance**: Validation steps, scenario coverage, or checks that should become reusable guidance

Prefer concise, specific findings over recap. Distinguish between:

- explicit statements from the conversation
- reasonable inferences from the conversation
- generalized best practices derived from the conversation

Do not invent facts that are not grounded in the conversation.

## 3. Read Current Skill Structure

1. Read the target skill's SKILL.md
2. Identify its structure (workflow-based, task-based, reference-based)
3. Note existing sections and formatting patterns

## 4. Propose Skill Updates

```text
I found these improvements for the `<skill-name>` skill:

1. [New Workflow] Description of workflow to add
2. [Edge Case] Scenario that should be documented
3. [Better Approach] Improved method to replace existing guidance
4. [Missing] Instructions that should be added
5. [Script] Code that should become a bundled script

Target: skills/<skill-name>/SKILL.md

Which improvements should I apply?
```

## 5. Apply on Confirmation

1. Read the full SKILL.md content
2. Insert new content in appropriate sections (matching existing style)
3. For new scripts, create files in `scripts/` directory
4. Show the diff of changes made
