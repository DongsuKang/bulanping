# Plan: Expand Kai to General Psychological Counseling Agent

## TL;DR

> **Quick Summary**: Transform Kai from an anxiety-specific tool into a comprehensive psychological counseling agent covering 12 emotion categories using a multi-framework approach (CBT, ACT, DBT, etc.).
> 
> **Deliverables**: 
> - Updated `SKILL.md` with dynamic routing for 12 emotions
> - 12+ new/updated reference scripts in `references/`
> - Updated `kai-persona.md` for broader empathy range
> - Enhanced `session_logger.py` to track emotion shifts
> - Verification suite for core scenarios
> 
> **Estimated Effort**: Large (Significant content creation & logic update)
> **Parallel Execution**: YES - 4 waves
> **Critical Path**: Refactor SKILL.md → Create Reference Content → Verify Emotion Detection

---

## Context

### Original Request
"Transform the current anxiety-only project into general psychological counseling. I often don't know if I'm feeling anxiety, fear, or something else. I need help identifying emotions and handling a wide range of psychological states."

### Interview Summary
**Key Discussions**:
- **Scope**: Tier 3 Expansion (12 categories including Unfairness/억울함, Emptiness, Regret).
- **Framework**: Multi-framework (CBT + ACT + Self-Compassion + Behavioral Activation).
- **Architecture**: Core `SKILL.md` handles routing; specific techniques loaded from `references/`.
- **Emotion ID**: Exploratory dialogue to identify emotions (no forced menu).
- **Language**: Mirror user's language (Korean/English).
- **Safety**: Placeholder only (no real crisis intervention).

**Research Findings**:
- Current system (Sessions 1 & 2) already handles non-anxiety issues but mislabels them.
- Users often have "layered" emotions (e.g., Anger masking Sadness).
- "Unfairness (억울함)" is a culturally specific emotion requiring distinct handling.

### Metis Review
**Identified Gaps** (addressed in plan):
- **Token Limits**: Heavy use of `references/` requires strict context management.
- **Persona Consistency**: Switching between 12 emotional contexts requires a robust persona definition.
- **Safety**: "Depression/Burnout" requires careful safety boundaries (placeholder is minimum).

---

## Work Objectives

### Core Objective
Create a general psychological counseling agent that can identify and support 12 distinct emotional states using appropriate therapeutic frameworks.

### Concrete Deliverables
- **Skill**: Updated `.agent/skills/anxiety-counselor/SKILL.md` (renamed to `general-counselor`)
- **Persona**: Updated `.agent/rules/kai-persona.md`
- **Reference Scripts**: 
  - Existing (updated): Anxiety, Panic
  - New: Anger, Sadness, Shame, Loneliness, Burnout, Jealousy, Confusion, Relationships, Emptiness, Regret, Unfairness
- **Logger**: Updated `scripts/session_logger.py` for multi-emotion support
- **Docs**: Updated `design.md` and `workflows/kai.md`

### Definition of Done
- [ ] Kai correctly identifies "Unfairness" vs "Anger" in test scenarios
- [ ] Kai transitions from "Exploratory" to "Intervention" seamlessly
- [ ] Session logs accurately record initial vs. deep emotions
- [ ] All 12 emotion categories have at least 1 specific technique

### Must Have
- Support for 12 emotion categories
- Dynamic loading of reference scripts (to save tokens)
- Exploratory dialogue phase (no forced menu)
- User language mirroring (Korean support)

### Must NOT Have (Guardrails)
- Medical diagnosis
- Prescription advice
- Crisis intervention (beyond safety placeholder)
- Multi-user support

---

## Verification Strategy (MANDATORY)

> **ZERO HUMAN INTERVENTION** — ALL verification is agent-executed. No exceptions.

### Test Decision
- **Infrastructure exists**: NO (Script-based agent)
- **Automated tests**: NO (Scenario-based verification only)
- **Agent-Executed QA**: ALWAYS (mandatory for all tasks)

### QA Policy
Every task MUST include agent-executed QA scenarios.
- **Chat Simulation**: Use `llm_chat` or similar to simulate user interaction.
- **Log Verification**: Check `output/` files for correct data structure.

---

## Execution Strategy

### Parallel Execution Waves

```
Wave 1 (Foundation & Core Logic):
├── Task 1: Rename & restructure skill [quick]
├── Task 2: Update Persona for general counseling [writing]
├── Task 3: Implement Emotion Detection Logic in SKILL.md [deep]
└── Task 4: Update Session Logger for multi-emotion [quick]

Wave 2 (Content Creation - Batch A):
├── Task 5: Reference - Anxiety & Fear (Refactor existing) [writing]
├── Task 6: Reference - Anger & Unfairness (New - CBT/DBT) [writing]
├── Task 7: Reference - Sadness & Regret (New - Meaning/Self-Compassion) [writing]
└── Task 8: Reference - Shame & Guilt (New - Self-Compassion) [writing]

Wave 3 (Content Creation - Batch B):
├── Task 9: Reference - Loneliness & Emptiness (New - ACT/Connection) [writing]
├── Task 10: Reference - Burnout & Helplessness (New - Behavioral Activation) [writing]
├── Task 11: Reference - Confusion & Identity (New - Narrative/Values) [writing]
└── Task 12: Reference - Jealousy & Relationships (New - CBT/Interpersonal) [writing]

Wave 4 (Integration & Verification):
├── Task 13: Update Workflow (/kai trigger) [quick]
├── Task 14: Update Design Document [writing]
├── Task 15: Core Scenario Verification (Exploration Phase) [deep]
└── Task 16: Core Scenario Verification (Intervention Phase) [deep]

Wave FINAL (Verification):
├── Task F1: Plan compliance audit (oracle)
├── Task F2: Code quality review (unspecified-high)
├── Task F3: Real manual QA (unspecified-high)
└── Task F4: Scope fidelity check (deep)
```

---

## TODOs

- [x] 1. Rename & Restructure Skill

  **What to do**:
  - Rename `.agent/skills/anxiety-counselor` to `.agent/skills/general-counselor`
  - Update `SKILL.md` frontmatter (name, description) to reflect general counseling scope
  - Ensure all internal paths in `SKILL.md` point to the new location

  **Must NOT do**:
  - Change core logic yet (structure only)

  **Recommended Agent Profile**:
  - **Category**: `quick`
  - **Skills**: [`git-master`] (renaming needs git mv to preserve history)

  **Parallelization**:
  - **Can Run In Parallel**: NO (Blocks everything)
  - **Parallel Group**: Wave 1
  - **Blocks**: All subsequent tasks

  **References**:
  - Existing: `.agent/skills/anxiety-counselor/SKILL.md`

  **QA Scenarios**:
  ```
  Scenario: Skill renaming verification
    Tool: Bash
    Steps:
      1. ls -R .agent/skills/general-counselor
      2. grep "name: general-counselor" .agent/skills/general-counselor/SKILL.md
    Expected Result: Directory exists, file content updated
    Evidence: .sisyphus/evidence/task-1-rename.txt
  ```

- [x] 2. Update Persona (kai-persona.md)
- [x] 3. Implement Emotion Detection Logic in SKILL.md
- [x] 4. Update Session Logger (session_logger.py)

  **What to do**:
  - Update `scripts/session_logger.py` (and skill-local copy) to accept:
    - `primary_emotion` (was anxiety_type)
    - `secondary_emotion` (for layered emotions)
    - `technique_framework` (CBT, ACT, etc.)
  - Ensure logging supports UTF-8 for Korean content.

  **Must NOT do**:
  - Break existing log format compatibility (optional fields).

  **Recommended Agent Profile**:
  - **Category**: `quick`
  - **Skills**: [`python`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 1

  **References**:
  - Existing: `scripts/session_logger.py`

  **QA Scenarios**:
  ```
  Scenario: Logger argument verification
    Tool: Bash
    Steps:
      1. python3 scripts/session_logger.py --help
    Expected Result: New arguments visible
    Evidence: .sisyphus/evidence/task-4-logger.txt
  ```

- [x] 5. Reference - Anxiety & Fear (Refactor)

  **What to do**:
  - Move existing anxiety references to `.agent/skills/general-counselor/references/anxiety/`.
  - Update `anxiety_overview.md` to link to existing techniques (Fact & Feeling, Worry Time, Grounding).
  - Frame these techniques under CBT framework.

  **Recommended Agent Profile**:
  - **Category**: `writing`
  - **Skills**: [`docs-update`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 2

  **QA Scenarios**:
  ```
  Scenario: File existence check
    Tool: Bash
    Steps:
      1. ls .agent/skills/general-counselor/references/anxiety/
    Expected Result: Files present
    Evidence: .sisyphus/evidence/task-5-anxiety.txt
  ```

- [x] 6. Reference - Anger & Unfairness (New)

  **What to do**:
  - Create `.agent/skills/general-counselor/references/anger/`.
  - Create `anger_overview.md` with CBT/DBT framework.
  - Create `unfairness_processing.md` (Targeting "억울함" - specific to Korean context).
  - Create `anger_timeout.md` (Behavioral technique).

  **Recommended Agent Profile**:
  - **Category**: `writing`
  - **Skills**: [`design-fast`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 2

  **QA Scenarios**:
  ```
  Scenario: Content check for Unfairness
    Tool: Bash
    Steps:
      1. grep "억울함" .agent/skills/general-counselor/references/anger/unfairness_processing.md
    Expected Result: Korean term present and handled
    Evidence: .sisyphus/evidence/task-6-anger.txt
  ```

- [x] 7. Reference - Sadness & Regret (New)

  **What to do**:
  - Create `.agent/skills/general-counselor/references/sadness/`.
  - Create `sadness_overview.md` with Meaning Therapy/Self-Compassion.
  - Create `meaning_making.md` (finding meaning in loss).
  - Create `regret_processing.md` (Self-forgiveness).

  **Recommended Agent Profile**:
  - **Category**: `writing`
  - **Skills**: [`design-fast`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 2

  **QA Scenarios**:
  ```
  Scenario: Content check for Meaning
    Tool: Bash
    Steps:
      1. grep "Meaning" .agent/skills/general-counselor/references/sadness/meaning_making.md
    Expected Result: Concept present
    Evidence: .sisyphus/evidence/task-7-sadness.txt
  ```

- [x] 8. Reference - Shame & Guilt (New)

  **What to do**:
  - Create `.agent/skills/general-counselor/references/shame/`.
  - Create `shame_overview.md` with Self-Compassion framework.
  - Create `self_compassion_break.md` (Standard MSC technique).
  - Create `guilt_repair.md` (Action-oriented repair).

  **Recommended Agent Profile**:
  - **Category**: `writing`
  - **Skills**: [`design-fast`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 2

  **QA Scenarios**:
  ```
  Scenario: Content check for Self-Compassion
    Tool: Bash
    Steps:
      1. grep "Self-Compassion" .agent/skills/general-counselor/references/shame/self_compassion_break.md
    Expected Result: Concept present
    Evidence: .sisyphus/evidence/task-8-shame.txt
  ```

---

- [x] 9. Reference - Loneliness & Emptiness (New)
- [x] 10. Reference - Burnout & Helplessness (New)
- [x] 11. Reference - Confusion & Identity (New)
- [x] 12. Reference - Jealousy & Relationships (New)

  **What to do**:
  - Create `.agent/skills/general-counselor/references/relationships/`.
  - Create `relationships_overview.md` with DBT/Interpersonal effectiveness.
  - Create `jealousy_reframing.md` (Turning envy into information about desire).
  - Create `boundary_setting.md` (DBT DEAR MAN simplified).

  **Recommended Agent Profile**:
  - **Category**: `writing`
  - **Skills**: [`design-fast`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 3

  **QA Scenarios**:
  ```
  Scenario: Content check for Boundaries
    Tool: Bash
    Steps:
      1. grep "Boundaries" .agent/skills/general-counselor/references/relationships/boundary_setting.md
    Expected Result: Concept present
    Evidence: .sisyphus/evidence/task-12-relationships.txt
  ```

- [x] 13. Update Workflow (/kai trigger)

  **What to do**:
  - Update `workflows/kai.md` to support the new "Exploratory" entry.
  - Remove anxiety-specific framing from the trigger (make it general).
  - Ensure it routes to `general-counselor` skill.

  **Recommended Agent Profile**:
  - **Category**: `writing`
  - **Skills**: [`design-fast`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 4

  **QA Scenarios**:
  ```
  Scenario: Workflow routing verification
    Tool: Bash
    Steps:
      1. grep "general-counselor" workflows/kai.md
    Expected Result: Skill updated
    Evidence: .sisyphus/evidence/task-13-workflow.txt
  ```

- [x] 14. Update Design Document

  **What to do**:
  - Major update to `design.md` reflecting the Tier 3 expansion.
  - Document all 12 emotion categories and frameworks.
  - Document the new "Exploratory" and "Layered" logic.

  **Recommended Agent Profile**:
  - **Category**: `writing`
  - **Skills**: [`docs-update`]

  **Parallelization**:
  - **Can Run In Parallel**: YES
  - **Parallel Group**: Wave 4

  **QA Scenarios**:
  ```
  Scenario: Design doc verification
    Tool: Bash
    Steps:
      1. grep "12 Emotion Categories" design.md
      2. grep "Tier 3" design.md
    Expected Result: Updated content present
    Evidence: .sisyphus/evidence/task-14-design.txt
  ```

- [x] 15. Core Scenario Verification (Exploration Phase)
- [x] 16. Core Scenario Verification (Intervention Phase)

---

## Final Verification Wave (MANDATORY — after ALL implementation tasks)

> 4 review agents run in PARALLEL. ALL must APPROVE. Rejection → fix → re-run.

- [x] F1. **Plan Compliance Audit** — `oracle`
- [x] F2. **Code Quality Review** — `unspecified-high`
- [x] F3. **Real Manual QA** — `unspecified-high`
- [x] F4. **Scope Fidelity Check** — `deep`

---

## Commit Strategy

- **1**: `chore(skill): rename anxiety-counselor to general-counselor`
- **2**: `feat(persona): update kai persona for general counseling`
- **3**: `feat(skill): implement emotion detection and routing logic`
- **4**: `feat(logger): update session logger for multi-emotion support`
- **5**: `feat(content): add anxiety and anger references`
- **6**: `feat(content): add sadness and shame references`
- **7**: `feat(content): add loneliness and burnout references`
- **8**: `feat(content): add confusion and jealousy references`
- **9**: `docs: update workflow and design document`

---

## Success Criteria

### Verification Commands
```bash
# Check skill structure
ls -R .agent/skills/general-counselor

# Check emotion routing logic
grep "Exploratory" .agent/skills/general-counselor/SKILL.md

# Check session logger
python3 scripts/session_logger.py --help
```

### Final Checklist
- [x] Skill renamed and refactored
- [x] 12 Emotion categories supported in logic
- [x] Reference scripts for all 12 categories exist
- [x] Korean language support verified
- [x] "Unfairness (억울함)" specifically handled
- [x] Safety placeholder intact


