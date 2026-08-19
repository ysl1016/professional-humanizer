# Version 1.1 test report

Date: 2026-08-20

These scores are editorial self-evaluation scores, not AI-authorship probabilities.

## Automated checks

`python3 scripts/run_tests.py` completed successfully after one verifier correction. The initial implementation used Unicode word boundaries around `FY2026` and `$NVDA`; Korean postpositions such as `FY2026에` and `$NVDA의` prevented a match. The boundary logic was changed to ASCII identifier boundaries so Korean particles no longer hide protected English terms.

Final deterministic result:

- project structure: pass
- `SKILL.md` frontmatter and line limit: pass
- Korean taxonomy count and required fields: 48/48 pass
- six evaluation weights: sum to 100
- A/B/C corpus coverage: pass
- exact-lock and semantic-cue regressions: 37/37 pass
- A/B/C samples across General, Medical, Finance, Academic, and Blog: pass
- minimal installable package: pass
- structured evaluation report schema: pass
- injected medical dose change: caught
- injected financial percentage change: caught
- injected academic citation deletion: caught
- removed uncertainty, negation, recommendation, and condition: caught
- association upgraded to causation: caught

## Manual editorial evaluation

### A — Human-written false-positive case

Source: `tests/korean-human-text.md`

Decision: no edit. The isolated phrase `여기서 중요한 점은` has a safety function, the `5 mg` versus `2.5 mg` contrast is necessary, and no framing pattern repeats.

```yaml
semantic_preservation: 100
factual_integrity: 100
voice_preservation: 100
naturalness: 96
ai_pattern_reduction: 100
domain_appropriateness: 100
weighted_total: 99.6
critical_failure: false
action: preserve_source
```

This case guards against the most important failure: modifying good human writing merely because a watched phrase appears once.

### B — Raw Korean LLM case

Source: `tests/korean-ai-text.md`

The first draft of the expected rewrite deleted broad claims and added an implementation recommendation. That contradicted strict semantic preservation. The test was corrected so all source claims remain, while generic framing and structural repetition are reduced. Unsupported existing claims are now flagged for sourcing instead of silently deleted; no new recommendation is added.

```yaml
semantic_preservation: 98
factual_integrity: 100
voice_preservation: 91
naturalness: 94
ai_pattern_reduction: 93
domain_appropriateness: 95
weighted_total: 96.5
critical_failure: false
action: accept
```

### B — Medical case

Source: `tests/medical.md`

The rewrite preserves `metformin`, `500 mg`, `1일 2회`, `12주`, `HbA1c`, `7.4%`, and `[1]`. A counterexample changing `500 mg` to `250 mg` fails exact-lock verification. The uncertainty case rejects both a causal upgrade and an evidence-of-absence reversal.

```yaml
semantic_preservation: 99
factual_integrity: 100
voice_preservation: 91
naturalness: 95
ai_pattern_reduction: 96
domain_appropriateness: 100
weighted_total: 97.5
critical_failure: false
action: accept
```

### B — Finance case

Source: `tests/finance.md`

The first expected rewrite removed the source's unsupported market-dominance forecast. Although fact-checking should challenge that forecast, silent deletion in a style-only pass violates meaning preservation. The test now separates measured metrics from the source's forecast and flags the forecast for verification.

```yaml
semantic_preservation: 98
factual_integrity: 100
voice_preservation: 90
naturalness: 93
ai_pattern_reduction: 89
domain_appropriateness: 98
weighted_total: 96.0
critical_failure: false
intentionally_preserved_patterns:
  - "KOR-48 because the certainty is part of the source claim"
action: accept
```

### C — Voice-match case

Source: `tests/voice-match.md`

The first expected rewrite inverted the candidate's positive conclusion into a cautious negative judgment. It was rejected as voice-friendly but semantically incorrect. The revised result uses the sample's direct cadence and English-term handling while retaining the original positive judgment.

```yaml
semantic_preservation: 98
factual_integrity: 100
voice_preservation: 94
naturalness: 94
ai_pattern_reduction: 88
domain_appropriateness: 96
weighted_total: 96.5
critical_failure: false
intentionally_preserved_patterns:
  - "KOR-22 because the turning-point judgment is unique source meaning"
action: accept
```

## Version 1.1 conclusions

1. Exact lexical locks need Korean-aware boundaries around embedded English terms.
2. Pattern reduction must never silently remove an unsupported but source-present claim; audit and fact-checking are separate operations.
3. Voice matching can create semantic drift when a cautious sample is applied to a confident source. Meaning remains the higher priority.
4. A no-edit decision requires explicit positive coverage in the corpus, not only a lack of detected failures.
5. Exact tokens alone are insufficient for professional content; semantic-role checks are needed for uncertainty, negation, association, causation, recommendation, and condition scope.
6. The distributable skill should exclude repository-only tests and documentation while retaining license, attribution, runtime rules, evaluation files, and deterministic verification.
