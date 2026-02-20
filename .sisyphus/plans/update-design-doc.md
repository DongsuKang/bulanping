# Update Design Document: Kai Anxiety Care Agent

## TL;DR

> **Quick Summary**: Replace the outdated Claude Code-based design.md with the revised Antigravity-based design incorporating all interview decisions.
>
> **Deliverables**:
> - Updated `design.md` with complete Antigravity architecture
>
> **Estimated Effort**: Quick
> **Parallel Execution**: NO — single task
> **Critical Path**: Task 1

---

## Context

### Original Request
User asked to review `design.md`, interview for missing details, and update the file with findings.

### Interview Summary
**Key Decisions**:
- Platform changed from Claude Code to Google Antigravity
- Agent named "Kai" with adaptive 3-mode persona
- All conversation in English (natural exposure for learning)
- Self-awareness is the #1 quality priority (over technique completion)
- Session trigger via `/kai` workflow command
- Structured session logs for self-reflection
- Safety features as lightweight placeholders

### What Changed from Original
1. **Entire folder structure**: Claude Code → Antigravity (`.agent/rules/`, `.agent/skills/`)
2. **Sub-agent concept removed**: Replaced with Rule + Skill + Workflow composition
3. **Language**: Korean → English
4. **Added**: Failure paths, loop escape design, adaptive persona, session log format
5. **Added**: Mixed anxiety handling, technique failure cascade
6. **Added**: Persona name (Kai), 3-mode system
7. **Added**: Scenario-based QA verification plan

---

## Work Objectives

### Core Objective
Replace design.md with the revised version from `.sisyphus/drafts/design-updated.md`

### Must Have
- All interview decisions reflected in the document
- Antigravity-correct folder structure
- English as the document and agent language

### Must NOT Have
- Any Claude Code references (CLAUDE.md, .claude/, AGENT.md)
- Korean language in agent responses/prompts specification

---

## TODOs

- [x] 1. Replace design.md with updated version

  **What to do**:
  - Copy content from `.sisyphus/drafts/design-updated.md` to `design.md` (overwrite)
  - Verify the file is complete and properly formatted
  - Delete the draft file `.sisyphus/drafts/design-updated.md` after successful copy
  - Delete the interview draft `.sisyphus/drafts/anxiety-agent-review.md`

  **Recommended Agent Profile**:
  - **Category**: `quick`
  - **Skills**: []

  **Parallelization**:
  - **Can Run In Parallel**: NO
  - **Parallel Group**: Single task
  - **Blocks**: None
  - **Blocked By**: None

  **References**:
  - `.sisyphus/drafts/design-updated.md` — Source content (complete updated design)
  - `design.md` — Target file to overwrite

  **Acceptance Criteria**:
  - [ ] `design.md` contains the updated Antigravity-based design
  - [ ] No references to Claude Code, CLAUDE.md, .claude/, or AGENT.md in the file
  - [ ] Document title reads "Kai — Anxiety Care Agent for Google Antigravity"
  - [ ] All 6 sections present (Context, Workflow, Persona, Implementation, Verification, Future)
  - [ ] Draft files cleaned up

  **Commit**: YES
  - Message: `docs: replace design.md with Antigravity-based Kai agent design`
  - Files: `design.md`

---

## Success Criteria

### Final Checklist
- [ ] design.md reflects Google Antigravity architecture
- [ ] All interview decisions captured in the document
- [ ] No stale Claude Code references
- [ ] Draft files cleaned up
