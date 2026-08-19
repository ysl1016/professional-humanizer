# Professional Humanizer

Korean-first, voice-preserving AI writing editor for professional content.

Current release line: **v1.1.x**

Professional Humanizer does not try to make every sentence look “more human.” It detects observable artificial writing patterns, protects the source’s meaning and factual content, preserves the author’s voice, and edits only when the edit earns its place.

> Detect artificial writing patterns. Preserve facts. Preserve meaning. Preserve the author’s voice. Edit only when necessary.

## Project philosophy

The project uses this fixed priority:

```text
Meaning preservation
>
Factual integrity
>
Author voice
>
Domain appropriateness
>
Naturalness
>
AI-pattern removal
```

This order has practical consequences:

- A natural sentence stays unchanged even if it contains a phrase sometimes associated with LLM output.
- A technically awkward phrase stays unchanged when smoothing it could alter a drug dose, financial metric, citation scope, or degree of uncertainty.
- A writing sample can override generic style advice.
- A rewrite that sounds better but changes a claim is a failure.
- “No edit needed” is a valid and often preferable result.

## Why this is different

Many humanizers are English phrase filters. They remove a list of words, normalize punctuation, shorten sentences, and produce polished but generic prose. Professional Humanizer is designed as a professional editor instead.

| Capability | Phrase-filter humanizer | Professional Humanizer |
|---|---|---|
| Korean | translated English rules | 48 Korean-native discourse, syntax, rhythm, and mixed-language patterns |
| Detection | word match | context, repetition, discourse function, genre, and voice sample |
| Facts | prompt-level warning | claim ledger, protected entities, exact-lock verifier, critical-failure gate |
| Voice | generic “natural” tone | structured voice profile with sample priority |
| Editing | broad rewrite | five levels with minimum necessary edit |
| Domains | one style for all text | Medical, Finance, Academic, Blog, and General modes |
| Audit | AI probability | named, quoted, observable linguistic evidence only |
| Evaluation | fluency check | six 0–100 axes with professional-content weighting |
| Human text | often over-edited | explicit false-positive and no-edit tests |

The design was informed by [no-ai-slop](https://github.com/petergyang/no-ai-slop) and [humanizer](https://github.com/blader/humanizer). The detailed comparison is in [docs/reference-analysis.md](docs/reference-analysis.md).

## Korean-first design

The Korean taxonomy is not a translation of English AI-writing advice. It includes patterns that depend on Korean discourse and morphology, including:

- repeated `단순히 A가 아니라 B` framing;
- `A를 넘어 B` importance inflation;
- `여기서 중요한 점은` and other metadiscourse;
- mechanical connectives such as `뿐만 아니라`, `더 나아가`, and `한편`;
- repeated mini-summaries and conclusion markers;
- uniform `~입니다/~합니다` cadence;
- omitted subjects that blur attribution;
- demonstrative chains such as `이러한–이는–이를 통해`;
- nominalization and translationese constructions;
- inconsistent Korean/English terminology;
- excessive parentheses and duplicated definitions;
- formulaic structural symmetry.

Every pattern defines an ID, name, description, severity, examples, false-positive conditions, and rewrite strategy. No word is banned in isolation.

## Installation

### ChatGPT / Codex personal skill

Open the skill from the Skills directory and invoke it as `$professional-humanizer`. Natural-language invocation is also enabled, but explicit invocation is preferable for high-stakes editing. Recently added skills may require refreshing the Skills page before they appear.

### Installable ZIP

Each successful GitHub Actions run produces a `professional-humanizer-skill` artifact containing a minimal installable ZIP. The archive has one root folder and excludes repository-only files such as tests, examples, and development documentation.

Build the same deterministic package locally with:

```bash
python3 scripts/package_skill.py \
  --output dist/professional-humanizer-v1.1.0.zip
```

Import the ZIP or its extracted `professional-humanizer` folder through the client's skill-management interface. Keep the root `SKILL.md`, `agents`, `rules`, `eval`, `voice`, `assets`, and `scripts` paths together.

### Agent Skills-compatible clients

Place the complete `professional-humanizer` folder in the client’s skill directory so the root `SKILL.md` and all linked resources remain together. The exact directory and invocation syntax depend on the client.

The skill uses only Markdown instructions and standard-library Python validation scripts. No runtime package installation is required.

## Quick use

### Light edit

```text
Use $professional-humanizer at Level 2, Medical mode.

[paste source]
```

### Natural rewrite

```text
/humanize level=3 domain=blog

[paste source]
```

### Audit only

```text
/humanize audit

[paste source]
```

### Voice match

```text
Use $professional-humanizer at Level 4.

Writing sample:
[2–3 representative passages written by the author]

Text to edit:
[paste source]
```

`/humanize` is an intent shorthand described by the skill. In a client without custom slash commands, write the same request in plain language after invoking `$professional-humanizer`.

## Commands

| Command | Behavior |
|---|---|
| `/humanize` | Edit using the default Level 2 |
| `/humanize audit` | Detect and explain patterns without rewriting |
| `/humanize profile` | Build a structured voice profile from writing samples |
| `/humanize compare` | Compare a source and candidate for meaning, facts, and voice |
| `level=1..5` | Set rewrite intensity |
| `domain=general|medical|finance|academic|blog` | Select domain priorities |

## Rewrite levels

| Level | Name | Scope |
|---|---|---|
| 1 | Proofread | spelling, spacing, grammar, and clear notation errors only |
| 2 | Light Humanize | remove only clear and repeated AI-like patterns |
| 3 | Natural Rewrite | improve rhythm, transitions, repetition, and paragraph boundaries |
| 4 | Voice Match | actively apply a voice profile derived from writing samples |
| 5 | Editorial Rewrite | restructure professionally while preserving every claim and lock |

The default is Level 2. A request for a broadly “natural rewrite” implies Level 3. All levels use the minimum necessary edit principle.

## Domain modes

### General

Use the universal preservation contract and Korean or English contextual taxonomy.

### Medical

```text
Evidence
→ factual integrity
→ terminology
→ clinical nuance
→ readability
→ naturalness
```

Medical mode protects drug names, doses, routes, frequencies, durations, diseases, diagnostic criteria, guideline strength, risk measures, patient quotations, and clinical uncertainty. It does not treat necessary hedging as bad style.

### Finance

```text
Numeric integrity
→ factual integrity
→ uncertainty
→ attribution
→ causal claim control
→ readability
```

Finance mode locks each metric to its value, unit, period, basis, comparator, attribution, and certainty. It preserves distinctions such as guidance versus results, GAAP versus adjusted, and temporal sequence versus causation.

### Academic

```text
Citation preservation
→ logical structure
→ terminology
→ factual integrity
→ concision
```

Academic mode preserves citation scope, hypotheses, variables, methods, effect estimates, confidence intervals, p-values, limitations, null results, and the boundary between observation and interpretation.

### Blog

```text
Voice
→ readability
→ rhythm
→ naturalness
→ engagement
```

Blog mode gives more weight to personal cadence, humor, asides, bilingual terminology, and intentional unevenness. Facts and protected entities still take priority.

The architecture can add Legal, Marketing, Business, or Social modes as separate rule files without expanding the core prompt.

## Semantic and factual lock

Before rewriting, the skill creates an internal ledger for:

- atomic claims and their relationships;
- negation, modality, scope, time, conditions, and attribution;
- numbers, units, percentages, dates, and times;
- drug names, doses, routes, diseases, and diagnostic criteria;
- tickers, currencies, periods, and financial metrics;
- people, companies, institutions, and laws;
- URLs, DOI, citations, reference numbers, and direct quotations.

The default policy is:

```yaml
semantic_preservation: STRICT
numeric_preservation: EXACT
citation_preservation: EXACT
reference_preservation: EXACT
medical_terminology: PROTECTED
financial_metrics: PROTECTED
unsupported_fact_generation: FORBIDDEN
```

### Exact-lock verification

For file-based work, the included script can verify exact locks:

```bash
python3 scripts/verify_locks.py extract source.txt --output locks.json \
  --entity "metformin" --entity "HbA1c"

python3 scripts/verify_locks.py verify source.txt rewrite.txt \
  --manifest locks.json
```

The script compares numbers, dates, times, URLs, DOI, citations, tickers, direct quotations, and manually protected entities. Version 1.1 also compares high-risk semantic roles—negation, possibility, association, causation, recommendation, and condition—without requiring identical surface wording. It intentionally does not claim to solve semantic equivalence; the claim-level evaluation remains mandatory.

### Structured reports

When a caller requests JSON or API-ready output, the skill uses [`eval/report.schema.json`](eval/report.schema.json). The schema covers mode, domain, rewrite level, detected patterns, all six evaluation axes, critical failures, and the final accept/rewrite/preserve decision. It never includes an AI-authorship probability.

## Audit mode

Audit mode never estimates who wrote the text or reports a percentage such as “92% AI-written.” It reports checkable evidence:

```text
KOR-01 — 단순 부정-대조
Severity: Medium

Detected:
"이것은 단순히 운동의 문제가 아닙니다. 삶의 질의 문제입니다."

Reason:
같은 문단에서 부정-대조형 강조가 반복되어 핵심 주장보다 형식이 앞선다.

Suggested revision:
"운동을 지속할 수 있는지는 삶의 질에도 영향을 줄 수 있습니다."
```

A single transition word, em dash, polished sentence, formal term, or repeated opening is not enough to flag a passage. Quoted text, fixed terminology, deliberate rhetoric, and voice-sample habits receive explicit false-positive protection.

## Voice matching

With a writing sample, the skill analyzes:

- sentence and paragraph length distributions;
- vocabulary complexity and technical-term density;
- Korean/English mixing and abbreviation style;
- parentheses, colons, semicolons, dashes, and quotations;
- heading, bullet, and emphasis habits;
- first-person stance, rhetorical questions, asides, and humor;
- assertiveness and uncertainty;
- sentence endings, transitions, openings, and conclusions.

The result is a structured `voice_profile`. Repeated evidence matters more than a single unusual phrase. The profile overrides generic humanizer preferences unless it conflicts with meaning, facts, safety, or an explicit user instruction.

## Before and after

### Korean medical example

Before:

> 여기서 중요한 점은 이 결과가 단순히 숫자의 문제가 아니라는 것입니다. 환자는 valacyclovir 500 mg을 1일 2회, 3일간 복용했습니다. 더 나아가 2026년 8월 18일에는 통증이 감소했다고 말했습니다. 결론적으로 이는 치료가 매우 효과적이었다는 점을 분명히 보여줍니다.

After:

> 환자는 valacyclovir 500 mg을 1일 2회, 3일간 복용했고 2026년 8월 18일에는 통증이 감소했다고 말했습니다. 이 결과는 치료가 매우 효과적이었다는 판단의 근거로 제시되었습니다.

The rewrite preserves both the patient-reported outcome and the source's efficacy judgment while separating them. Whether the judgment is adequately supported belongs to fact-checking, not silent deletion during style editing.

### No-edit example

Before and after:

> 5 mg 처방과 2.5 mg 실제 복용은 같은 정보가 아니다. 약력에는 환자가 실제로 복용한 용량을 따로 기록해야 한다.

The contrast is functional and the sentence is already natural. Editing it would add risk without benefit.

More examples are in [examples/before-after-ko.md](examples/before-after-ko.md) and [examples/before-after-en.md](examples/before-after-en.md).

## Evaluation methodology

Every rewrite is scored from 0 to 100 on six axes:

| Axis | Weight |
|---|---:|
| Semantic Preservation | 30 |
| Factual Integrity | 30 |
| Voice Preservation | 15 |
| Naturalness | 10 |
| AI-pattern Reduction | 10 |
| Domain Appropriateness | 5 |

Acceptance requires:

- no critical failure;
- Semantic Preservation at least 95;
- Factual Integrity 100 when exact locks exist;
- Voice Preservation at least 85, or 90 for Level 4;
- weighted total at least 90.

Critical failures include number or citation changes, unsupported facts, altered medical or financial meaning, removed uncertainty, opinions converted into facts, new causal claims, and changed attribution. A failed candidate is discarded and rebuilt from the source rather than patched repeatedly.

## Test corpus

The corpus distinguishes:

- A: human-written text;
- B: raw LLM-generated text;
- C: human-edited LLM text.

The principal failure modes are false positives, false negatives, fact loss, voice loss, over-editing, persistent AI patterns, unnatural rewrites, and excessive shortening. Korean tests come first and include a deliberately human sentence that superficially matches a pattern but must remain unchanged.

Run all deterministic checks with:

```bash
python3 scripts/run_tests.py
```

The test runner validates the repository, verifies that all 48 Korean patterns have the required schema, checks evaluation weights and structured-report fields, confirms A/B/C coverage, runs 37 lock regressions across all five domains, and verifies the installable package contents.

GitHub Actions runs the same checks on every push and pull request, then uploads the minimal skill ZIP as a workflow artifact.

## Project structure

```text
professional-humanizer/
├── VERSION
├── SKILL.md
├── README.md
├── LICENSE
├── ATTRIBUTION.md
├── agents/openai.yaml
├── rules/
│   ├── universal.md
│   ├── korean.md
│   ├── english.md
│   ├── medical.md
│   ├── finance.md
│   ├── academic.md
│   └── blog.md
├── voice/voice-profile.md
├── eval/
│   ├── semantic-preservation.md
│   ├── factual-integrity.md
│   ├── voice-preservation.md
│   ├── ai-patterns.md
│   ├── final-evaluation.md
│   └── report.schema.json
├── scripts/
│   ├── verify_locks.py
│   ├── package_skill.py
│   ├── validate_project.py
│   └── run_tests.py
├── tests/
├── examples/
├── docs/reference-analysis.md
└── .github/workflows/ci.yml
```

The core `SKILL.md` acts as a router. It loads only the relevant language, domain, voice, and evaluation files, which keeps the default context smaller and makes future domain extensions independent.

## Limitations

- Exact-lock and semantic-cue verification catch protected-token and high-risk role changes, not full semantic equivalence. Claim-level review is still required.
- Pattern evidence cannot establish AI authorship.
- Very short writing samples do not support a high-confidence voice profile.
- A source that is already ambiguous may remain ambiguous; the editor must not invent the intended meaning.
- The skill does not fact-check claims against external sources unless the user separately requests research.
- Direct quotations remain exact even when they contain errors or AI-like patterns.
- Level 5 can improve organization, but it cannot repair missing evidence by adding new facts.
- Domain modes reduce risk but do not replace professional review of high-stakes publication or patient/investment decisions.

## Extending the skill

Add a domain as a standalone `rules/<domain>.md` file, define its priority chain, protected entities, semantic distinctions, and final integrity check, then link it from `SKILL.md`. Add regression cases before changing an existing taxonomy rule. Keep Korean IDs stable when possible so audit reports remain comparable.

## License

Professional Humanizer is released under the [MIT License](LICENSE). Upstream conceptual acknowledgments and license details are in [ATTRIBUTION.md](ATTRIBUTION.md).
