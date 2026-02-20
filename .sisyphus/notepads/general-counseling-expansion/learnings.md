
## Anxiety Reference Organization Pattern

### Key Pattern Established
The anxiety directory structure serves as a template for the 12-emotion expansion:
```
references/
├── anxiety/
│   ├── anxiety_overview.md (framework + technique index)
│   ├── fact_feeling.md
│   ├── worry_time.md
│   ├── grounding_54321.md
│   └── temperature_shock.md
├── anger/
├── sadness/
├── shame/
├── loneliness/
├── burnout/
├── confusion/
├── relationships/
└── safety_placeholder.md (root level)
```

### Overview File Pattern
Each emotion category should have an `{emotion}_overview.md` that:
1. States the therapeutic framework (CBT, ACT, DBT, etc.)
2. Explains the core drivers of the emotion
3. Lists all techniques with brief descriptions
4. References the specific technique files

### SKILL.md Routing Pattern
Anxiety routing (lines 66-70) shows the pattern for other emotions:
- Group techniques by emotion category
- Reference files with full path: `.agent/skills/general-counselor/references/{emotion}/{technique}.md`
- Include brief context for when each technique applies

### Replication Checklist for Other Emotions
- [ ] Create `{emotion}/` subdirectory
- [ ] Move existing technique files into subdirectory
- [ ] Create `{emotion}_overview.md` with framework explanation
- [ ] Update `SKILL.md` routing section with new paths
- [ ] Verify all references in SKILL.md point to correct paths

## 2026-02-20: kai-persona.md Expansion to 12 Emotion Categories

### What worked
- The existing file already had the skeleton (language mirroring, 3-mode system, some emotion handling). The task was to flesh out the detail, not rebuild from scratch.
- Structuring each emotion as a mini-protocol (validate, distinguish, watch-for, key question) gives Kai consistent depth without making the file feel like a clinical manual.
- The "Exploratory Mode" subsection inside Mode 1 is the right home for tentative naming guidance — it's a Phase 1 behavior, not a separate mode.

### Key design decisions
- 억울함 gets its own subsection with a Korean-language example sentence. This is the only emotion with an in-language response template, because the nuance is genuinely untranslatable.
- Anxiety kept its existing patterns (ground before explore, "what if" spirals) — just reorganized under the new 12-category structure.
- "Anger" guidance explicitly says "Do NOT tone-police" — this is the most common failure mode for AI counselors.

### Patterns to reuse
- "Key question" at the end of each emotion section is a useful anchor. It gives Kai a fallback when the conversation stalls.
- The "distinguish X from Y" pattern (shame vs guilt, jealousy vs envy, sadness vs depression) is high-value — it prevents Kai from treating all negative emotions as interchangeable.

## Anger & Unfairness Reference Files (Task 6)

### File Quality Bar
- The gold standard for technique files is `anxiety/fact_feeling.md` (~111 lines). It includes: overview, when to use, adaptive progression stages, step-by-step script, example dialogue, common patterns, success indicators, "if user struggles" section, and "Notes for Kai."
- Overview files are shorter (~30-80 lines) but should include: framework explanation, technique list with use-cases and references, Kai's stance/language guidance, and a triage table.

### 억울함 (Eogulham) Pattern
- This Korean concept requires a specific 2-phase approach: (1) radical validation as witness, (2) only then gentle reality-testing.
- The "silencing" dimension is critical - the injustice festers because it has nowhere to go. Naming this explicitly reduces its power.
- Never offer "maybe they didn't mean it" or "have you considered their side" during the validation phase. This signals you've joined the other side.
- Self-validation (shifting the source of validation from perpetrator to self) is the key resolution when external correction is impossible.

### Anger Timeout Language
- Never say "calm down" - it backfires. Use "pause," "step back," "take a breath."
- Frame timeout as strategy, not suppression: "You're choosing when and how you fight."
- Always return to the original issue after the timeout. Don't let it feel like avoidance.

### Anger Triage
- Distress 7+: Timeout first, then process
- "It's not fair" / "Why me": Unfairness Processing
- "They did it on purpose": Fact & Feeling (adapted)
