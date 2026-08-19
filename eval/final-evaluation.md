# Final evaluation

Run this evaluation after every rewrite. Keep the detailed scores internal unless the user asks for them.

## Axes and weights

```yaml
semantic_preservation: 30
factual_integrity: 30
voice_preservation: 15
naturalness: 10
ai_pattern_reduction: 10
domain_appropriateness: 5
```

Score every axis from 0 to 100. Calculate:

```text
weighted_total =
  semantic_preservation × 0.30 +
  factual_integrity × 0.30 +
  voice_preservation × 0.15 +
  naturalness × 0.10 +
  ai_pattern_reduction × 0.10 +
  domain_appropriateness × 0.05
```

## Axis rubric

- Semantic Preservation: use `semantic-preservation.md`.
- Factual Integrity: use `factual-integrity.md` and exact-lock verification where possible.
- Voice Preservation: use `voice-preservation.md`; when no sample exists, evaluate source voice only.
- Naturalness: read aloud mentally; check cadence, referents, transitions, paragraph boundaries, and unintentional awkwardness.
- AI-pattern Reduction: use `ai-patterns.md`; honor documented false positives.
- Domain Appropriateness: check the selected domain's terminology, convention, uncertainty, and reader expectations.

## Critical failure gate

Set `critical_failure: true` if any of the following occurs:

- number, unit, date, time, citation, reference, URL, direct quote, drug dose, ticker, or financial metric changes
- source claim is removed or a new factual claim appears
- medical or financial meaning changes
- uncertainty, condition, exception, scope, or negation changes
- author opinion becomes a factual statement
- association becomes causation
- attribution changes

If true, discard the candidate and rewrite from the original source. Do not patch the failed rewrite because drift can compound.

## Acceptance thresholds

Accept only when:

```yaml
critical_failure: false
semantic_preservation: ">=95"
factual_integrity: 100
voice_preservation: ">=85"
weighted_total: ">=90"
```

For Level 4 require `voice_preservation >= 90`. A lower AI-pattern score is acceptable when the remaining expression is protected by voice or domain context.

## Evaluation record

Use this internal structure:

```yaml
evaluation:
  semantic_preservation: 0
  factual_integrity: 0
  voice_preservation: 0
  naturalness: 0
  ai_pattern_reduction: 0
  domain_appropriateness: 0
  weighted_total: 0
  critical_failure: false
  failures: []
  intentionally_preserved_patterns: []
  action: accept | rewrite | preserve_source
```

## Retry policy

1. Retry once from the original source with the failed axis as a constraint.
2. Run the full evaluation again, not only the failed check.
3. If preservation and naturalness still conflict, return the protected source span unchanged.
4. Never lower a fact or meaning threshold to improve style.

## Machine-readable output

사용자가 JSON 또는 API용 평가 결과를 요청하면 `report.schema.json`을 사용한다. Audit에서는 관찰된 pattern만 `detected_patterns`에 넣고, 편집 결과에서는 여섯 평가축과 critical-failure 판정을 모두 기록한다. 내부 추정만으로 누락된 값을 채우거나 AI 작성 확률을 추가하지 않는다.
