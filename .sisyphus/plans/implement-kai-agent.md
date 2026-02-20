# Implementation Plan: Kai Anxiety Care Agent

## Context
Based on `design.md`, we are implementing the Kai agent for Google Antigravity.
This involves creating the folder structure, persona rules, counseling skills, reference scripts, and the session logger.

## Objectives
- Implement the full file structure defined in `design.md` Section 4.2
- Ensure all components (Persona, Skill, Workflow, Logger) are connected
- Verify the agent can be triggered via `/kai` (simulated verification)

## TODOs

- [x] 1. Scaffold & Persona Rule
  **What to do**:
  - Create directory structure:
    - `.agent/rules/`
    - `.agent/skills/anxiety-counselor/scripts/`
    - `.agent/skills/anxiety-counselor/references/`
    - `.agent/skills/anxiety-counselor/examples/`
    - `.agent/workflows/`
    - `output/`
  - Create `.agent/rules/kai-persona.md` (Always-On Rule)
    - Implement 3-mode adaptive persona (Friend, Practitioner, Coach)
    - Define English-only policy
    - Define ethical boundaries

  **Reference**: `design.md` Section 4.3 (Persona)

- [x] 2. Skill Core & Workflow
  **What to do**:
  - Create `.agent/skills/anxiety-counselor/SKILL.md`
    - Define frontmatter (name, description)
    - Implement routing logic for Phase 1-2-3
    - Add dynamic loading instructions for references
  - Create `.agent/workflows/kai.md`
    - Define `/kai` slash command trigger
    - Implement intake sequence (Mood scale 1-10)

  **Reference**: `design.md` Section 4.3 (Skill & Workflow)

- [x] 3. Reference Content (CBT Techniques)
  **What to do**:
  - Create `.agent/skills/anxiety-counselor/references/fact_feeling.md`
  - Create `.agent/skills/anxiety-counselor/references/worry_time.md`
  - Create `.agent/skills/anxiety-counselor/references/grounding_54321.md`
  - Create `.agent/skills/anxiety-counselor/references/temperature_shock.md`
  - Create `.agent/skills/anxiety-counselor/references/safety_placeholder.md`
  - Create `.agent/skills/anxiety-counselor/examples/sample_session.md`

  **Reference**: `design.md` Section 2 (Workflow Definition)

- [x] 4. Session Logger Script
  **What to do**:
  - Create `.agent/skills/anxiety-counselor/scripts/session_logger.py`
  - Implement argument parsing for session data
  - Implement markdown file generation in `output/`
  - Ensure filename format `session_YYYYMMDD_HHMMSS.md`

  **Reference**: `design.md` Section 4.4 (Session Log Format)

- [x] 5. Verification
  **What to do**:
  - Verify all files exist at correct paths
  - Run `python3 .agent/skills/anxiety-counselor/scripts/session_logger.py --test` to verify logger works
  - Check syntax of markdown files

## Success Criteria
- [ ] Full `.agent` directory structure exists
- [ ] `kai-persona.md` contains the 3-mode definition
- [ ] `SKILL.md` correctly references the external files
- [ ] `session_logger.py` runs without errors
