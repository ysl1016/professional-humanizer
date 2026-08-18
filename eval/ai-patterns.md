# AI-pattern audit and reduction evaluation

## Evidence standard

Report only observable linguistic patterns. Never report a probability that AI wrote the text. A pattern match is a revision signal, not authorship evidence.

## Detection protocol

1. Exclude quotation, title, proper name, citation text, code, and fixed legal/clinical wording.
2. Identify candidate patterns by ID.
3. Check repetition, density, neighboring syntax, discourse function, domain convention, and voice sample.
4. Downgrade or dismiss false positives.
5. Quote the smallest span that demonstrates the pattern.
6. Explain the local reason, not a generic definition alone.
7. Suggest a revision only from information already present.

## Severity calibration

- Low: isolated stylistic friction; optional edit.
- Medium: repeated or clearly formulaic pattern that reduces clarity or voice.
- High: pattern that also risks factual, causal, attribution, or scope distortion.
- Contextual: depends mainly on genre, structure, or writing sample.

Do not accumulate severity by counting common words alone. Multiple independent patterns in the same passage are stronger evidence than repeated tokens from one legitimate phrase.

## Reduction score

Compare source and rewrite, not the rewrite in isolation.

- 100: all material patterns are removed or intentionally preserved with a documented false-positive reason; no new pattern appears.
- 90–99: one low-severity pattern remains for voice or domain reasons.
- 80–89: one medium pattern or several low patterns remain.
- 60–79: material formulaic structure persists.
- 1–59: little reduction or new slop was introduced.
- 0: the rewrite is more formulaic than the source.

Pattern reduction never justifies a semantic, factual, voice, or domain failure.

## Audit output template

```text
KOR-XX — Pattern name
Severity: Low | Medium | High | Contextual

Detected:
"minimum necessary quote"

Reason:
local, checkable explanation

Suggested revision:
"revision using source information only"
```

If no material pattern survives contextual review, say so and recommend no change.

