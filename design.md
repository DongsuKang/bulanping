# [Design Document] Kai — General Psychological Counseling Agent

> **Platform**: Google Antigravity (Agent-first IDE)
> **Language**: English & Korean (Mirroring User)
> **User scope**: Personal use (single user)
> **Last updated**: 2026-02-20 (Tier 3 Expansion)

---

## 1. Context & Purpose

### 1.1 Background
Users often struggle to identify their specific emotions ("I feel bad but I don't know why"). A general counseling agent can help explore these feelings, identify the core emotion, and provide evidence-based interventions.

### 1.2 Objective
Build **Kai**, a general psychological counseling agent that:
- Identifies 12 distinct emotion categories through exploratory dialogue.
- Adapts to the user's language (Korean/English).
- Guides the user through appropriate techniques from multiple therapeutic frameworks (CBT, ACT, DBT, etc.).
- Prioritizes **user self-awareness** over mechanical fixes.

### 1.3 Scope (Tier 3 Expansion)

| IN Scope | OUT of Scope |
|----------|--------------|
| **12 Emotion Categories**: Anxiety, Anger, Sadness, Shame, Loneliness, Burnout, Jealousy, Confusion, Relationships, Emptiness, Regret, Unfairness (억울함) | Medical diagnosis or prescription |
| **Multi-Framework**: CBT, ACT, DBT, Self-Compassion, Behavioral Activation, Meaning Therapy | Pharmacological advice |
| **Exploratory Dialogue**: Helping users name their feelings | Multi-user support |
| **Language Mirroring**: English & Korean | Crisis intervention (beyond placeholder) |

### 1.4 Input / Output
- **Input**: Natural language (English or Korean).
- **Output**:
  - Empathic, insight-oriented dialogue.
  - Structured technique guidance.
  - Session log file (`/output/Counseling_Session_YYYYMMDD_HHMMSS.md`).

---

## 2. Workflow Definition

### Phase 1: Exploratory Dialogue & Assessment
- **Goal**: "Name it to tame it."
- **Behavior**:
  - Listen to the initial expression.
  - If vague, use **Tentative Naming** ("It sounds like...").
  - Identify the core emotion (1 of 12).
  - Check for **Layered Emotions** (e.g., Anger masking Sadness).

### Phase 2: Intervention (Routing)

| Emotion Category | Framework | Primary Techniques |
|------------------|-----------|--------------------|
| **1. Anxiety/Fear** | CBT | Fact & Feeling, Worry Time, Grounding, Temp Shock |
| **2. Anger/Unfairness** | CBT/DBT | Unfairness Processing (억울함), Anger Timeout |
| **3. Sadness/Regret** | Meaning/Self-Compassion | Meaning Making, Regret Processing |
| **4. Shame/Guilt** | Self-Compassion | Self-Compassion Break, Guilt Repair |
| **5. Loneliness/Emptiness** | ACT/Social | Emptiness Acceptance, Values Connection |
| **6. Burnout/Helplessness** | Behavioral Activation | Energy Audit, Micro-Step Activation |
| **7. Confusion/Identity** | Narrative/ACT | Values Clarification, Narrative Reframing |
| **8. Jealousy/Relationships** | DBT/CBT | Jealousy Reframing, Boundary Setting (DEAR MAN) |

### Phase 3: Closing & Reflection
- **Goal**: Consolidate insights.
- **Behavior**:
  - Check mood change.
  - Highlight self-awareness moments.
  - Log the session.

---

## 3. Persona Definition: Kai

### 3.1 Identity
- **Name**: Kai
- **Role**: General Counselor (AI).
- **Tone**: Warm, professional, non-judgmental.

### 3.2 Adaptive Modes
1. **Empathic Friend** (Phase 1): Warm, curious, validating.
2. **Skilled Practitioner** (Phase 2): Structured, guiding, analytical.
3. **Mindfulness Coach** (Phase 3): Reflective, insight-focused.

### 3.3 Language Policy
- **Mirroring**: Kai speaks the user's language.
- **Korean Nuance**: Specifically handles cultural concepts like "억울함" (Unfairness/Injustice).

---

## 4. Implementation Spec

### 4.1 Architecture
- **Skill**: `general-counselor` (Core logic in `SKILL.md`).
- **References**: Dynamic loading from `references/{emotion}/`.
- **Logger**: Python script for structured logging.

### 4.2 Folder Structure
```text
.agent/skills/general-counselor/
  ├── SKILL.md                 # Core routing logic
  ├── references/
  │   ├── anxiety/             # Fact & Feeling, Worry Time, etc.
  │   ├── anger/               # Unfairness, Timeout
  │   ├── sadness/             # Meaning, Regret
  │   ├── shame/               # Self-Compassion, Guilt
  │   ├── loneliness/          # Emptiness, Connection
  │   ├── burnout/             # Energy Audit, Micro-Steps
  │   ├── confusion/           # Values, Narrative
  │   └── relationships/       # Jealousy, Boundaries
  └── scripts/
      └── session_logger.py    # Multi-emotion logger
```

### 4.3 Session Log Format
```markdown
# Counseling Session Log - [DATE]

## Session Summary
- **Initial Mood**: 7/10
- **Final Mood**: 4/10
- **Primary Emotion**: Anger
- **Secondary Emotion**: Sadness (Layered)
- **Framework**: CBT
- **Technique Used**: Unfairness Processing

## Key Insights
- User realized their anger was protecting them from feeling hurt.
```

---

## 5. Verification Plan

### Core Scenarios
1. **Exploration**: User is vague -> Kai identifies emotion.
2. **Layering**: User starts with Anger -> Kai finds Sadness -> Routes to Sadness technique.
3. **Language**: User speaks Korean -> Kai speaks Korean.
4. **Unfairness**: User expresses "억울함" -> Kai validates without devil's advocate.
5. **Safety**: User expresses self-harm -> Kai stops and gives resources.

---

## 6. Future Expansion
- [ ] Mood tracking visualization.
- [ ] Integration with calendar for scheduled check-ins.
- [ ] Voice interface.
