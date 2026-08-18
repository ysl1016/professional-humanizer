# Reference repository analysis

Analysis date: 2026-08-18. The comparison uses the repositories' default `main` branches as observed on that date.

## Sources inspected

### no-ai-slop

- [Repository](https://github.com/petergyang/no-ai-slop)
- [README](https://github.com/petergyang/no-ai-slop/blob/main/README.md)
- [Skill prompt](https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/SKILL.md)
- [Evaluation checklist](https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/eval.md)
- [Build and validation script](https://github.com/petergyang/no-ai-slop/blob/main/scripts/build_plugin.py)
- [License](https://github.com/petergyang/no-ai-slop/blob/main/LICENSE)

### humanizer

- [Repository](https://github.com/blader/humanizer)
- [README](https://github.com/blader/humanizer/blob/main/README.md)
- [Skill prompt](https://github.com/blader/humanizer/blob/main/SKILL.md)
- [Agent maintenance guide](https://github.com/blader/humanizer/blob/main/AGENTS.md)
- [Package validator](https://github.com/blader/humanizer/blob/main/scripts/validate-package.py)
- [License](https://github.com/blader/humanizer/blob/main/LICENSE)

## Architecture comparison

| Item | no-ai-slop | humanizer | Decision for Professional Humanizer |
|---|---|---|---|
| Canonical prompt | `skills/no-ai-slop/SKILL.md` | root `SKILL.md`; plugin path links to it | Keep one concise root `SKILL.md` as dispatcher |
| Rule storage | prompt plus separate `eval.md` | 35 rules and workflow in one 30KB prompt | Split Korean, English, domain, voice, and eval files |
| Packaging | Codex plugin manifest, asset, Python ZIP builder | Claude plugin metadata, symlink, ZIP builder, validator | Use portable Agent Skill metadata and deterministic local validation |
| Evaluation | separate qualitative pass/fail checklist | two final self-review questions inside prompt | Keep separate evaluation files and add numeric axes plus critical gate |
| Detection | explicit detect-only mode | default pasted mode reports patterns and rewrite; no dedicated no-rewrite audit contract | Implement explicit `/humanize audit` with evidence-only output |
| Tests | evaluation checklist, no corpus | examples and package validation, no semantic regression corpus | Add A/B/C Korean-first corpus and exact-lock regression cases |

## no-ai-slop analysis

### Overall architecture

The project is a small Codex-style plugin. A compact skill prompt defines two jobs, while `eval.md` supplies a post-rewrite checklist. A Python build script validates the manifest and required files, creates a package tree, and checks that packaged prompt files match their sources.

### SKILL.md structure and prompt hierarchy

The prompt begins with the editor role, then chooses between `Edit` and `Detect`. It asks for missing audience or purpose only when needed. Editing principles come before word and pattern lists. A six-step workflow reads the draft, identifies a core point and private voice signals, routes detect requests, edits, evaluates, retries, and returns the draft plus a change summary.

Its effective hierarchy is:

1. preserve point and personal voice;
2. make the minimum effective edit;
3. remove named patterns and unclear prose;
4. self-check against `eval.md`;
5. report changes.

### Pattern taxonomy and rewrite strategy

The taxonomy combines English lexical warnings with discourse and formatting patterns: binary contrasts, throat clearing, faux insight, colon reveals, shallow interpretive clauses, importance inflation, metadiscourse, vague attribution, synonym cycling, negative lists, dramatic fragments, robotic rhythm, rhetorical setups, generic endings, formatting excess, and dash overuse.

The rewrite strategy is usually direct deletion or plain restatement. It favors concrete detail and asks the editor to retain the writer’s roughness, humor, uncertainty, and detours. The “portability test” is a useful heuristic for generic filler, but it can be too aggressive in academic or professional genres where reusable formulations have legitimate functions.

### Minimum edit and voice preservation

Minimum-effective editing is explicit and unusually strong. The prompt instructs the editor to leave strong human sentences alone and preserve vocabulary, cadence, bluntness, humor, uncertainty, digression, and uneven polish. Voice signals are observed internally rather than stored in a reusable profile.

### Factual preservation

The prompt forbids invented claims, examples, statistics, and opinions. It also emphasizes protecting specific facts. However, it does not create an immutable entity ledger, distinguish factual tuple components, or verify numbers and citations mechanically.

### Evaluation and detect-only

`eval.md` is a broad pass/fail checklist covering meaning, voice, editing proportionality, patterns, rhythm, and output format. A failed check triggers another edit. Detect mode names a pattern, quotes the line, and gives a short fix without scoring authorship. This evidence-first design is retained.

### Strengths

- clear two-job routing;
- explicit minimum-edit principle;
- unusually strong protection of non-generic voice;
- separate evaluation prompt;
- rejection of unsupported AI-detector probabilities;
- portable, understandable packaging.

### Weaknesses

- English-only vocabulary bans can become mechanical;
- several rules are overly absolute, including generalized active-voice advice;
- no writing-sample schema or durable voice profile;
- no domain modes;
- no numeric, citation, terminology, or claim-level lock;
- evaluation is qualitative and does not expose critical-failure classes;
- no false-positive corpus.

### Elements not directly portable to Korean

English banned words, `-ing` tails, em-dash frequency, lowercase-after-colon advice, active/passive heuristics, and some fragment patterns do not map one-to-one to Korean morphology or discourse. Korean requires attention to 종결어미, 주어 생략, 조사, 지시어 연쇄, 번역투, 영어 혼용, 괄호 definition, and connective density.

## humanizer analysis

### Overall architecture

The root prompt is the product and contains 35 numbered patterns, examples, false-positive guidance, output modes, and the rewrite process. Maintenance documentation requires the README table, version metadata, plugin manifest, and validator to remain synchronized. The package validator checks numbering, file links, version consistency, and a 500-line prompt limit.

### SKILL.md structure and prompt hierarchy

The prompt starts with four tasks: find patterns, keep claims, avoid invented facts, and match voice. A writing sample overrides generic style rules. It then moves through content, grammar, style, chatbot, filler, and drafting-artifact patterns. False-positive safeguards and “human details to keep” appear before output modes and the final rewrite loop.

Its effective hierarchy is:

1. keep claims and do not invent facts;
2. match the writer’s sample;
3. remove the 35 patterns;
4. adapt output for pasted, file, or embedded mode;
5. ask whether anything still sounds artificial and whether any claim changed.

### Pattern taxonomy and rewrite strategy

The taxonomy is broad and example-rich. It covers inflated legacy claims, name-dropping, shallow analysis, sales language, vague sources, formulaic outlook sections, high-frequency AI vocabulary, ornate substitutes for `is/are`, binary contrast, forced groups of three, synonym cycling, false ranges, passive voice, typography, chatbot remnants, filler, qualifier stacking, generic endings, fake depth, announcements, repeated headings, backward-looking documentation, dramatic punchlines, sayings, fake candor, unraised objections, and fake alternatives.

The prompt tells the editor to rewrite the relevant sentence or paragraph rather than patch each token. It also says to preserve all claims while allowing shortening, expansion, merging, and splitting. That flexibility improves fluency but provides a weaker minimum-edit constraint than no-ai-slop.

### Voice preservation and writing samples

This repository has the clearer sample workflow. It asks the model to observe sentence length, word choice, openings, punctuation, repeated phrases, and transitions. The sample overrides the dash rule and other general style guidance. The model does not, however, persist those observations in a structured profile or report confidence based on sample size.

### Factual preservation

It explicitly bans new facts, names, numbers, dates, quotations, and citations. The final process asks whether any such item was added or removed. This is a valuable claim-loss question, but it remains a model judgment without exact token verification, claim tuple comparison, or specialist terminology protection.

### Evaluation and detect-only

The prompt performs a draft, read-aloud check, two self-review questions, and a final rewrite. It has no separate quantitative evaluation file. The default pasted-text output includes detected patterns and a rewrite, while a dedicated audit-only contract is not as explicit as in no-ai-slop.

### Strengths

- broad, numbered pattern coverage;
- examples for every pattern;
- writing sample has clear priority;
- excellent false-positive section;
- preserves unusual human details and uneven rhythm;
- distinguishes file, pasted, and embedded output;
- deterministic package validation.

### Weaknesses

- a large monolithic prompt increases context cost;
- pattern numbers, README, validator, and metadata are tightly coupled;
- typography rules such as a default ban on em/en dashes and curly-quote normalization are publication-specific;
- some English grammar rules are not universal;
- no domain priority or critical semantic distinctions;
- no exact numeric/citation verification;
- no dedicated A/B/C test corpus or over-editing regression suite.

### Elements not directly portable to Korean

Rules about `is/are`, `-ing` clauses, English title case, curly versus straight quotes, hyphenated adjective pairs, and em-dash removal cannot serve as Korean core rules. Korean has different ambiguity sources: omitted subjects, repeated demonstratives, nominalization, uniform sentence endings, mechanical connectives, bilingual terminology, and excessive parenthetical definitions.

## Adopted and rejected ideas

### Adopted

- evidence-based audit without authorship probability;
- minimum necessary editing;
- full-draft reading before local edits;
- writing-sample priority;
- false-positive safeguards;
- paragraph-level rewriting when token replacement would sound mechanical;
- post-rewrite self-review;
- deterministic structural validation.

### Reworked

- Pattern lists became a 48-item Korean taxonomy with explicit false-positive conditions.
- Voice observations became a reusable structured profile with evidence confidence.
- Factual preservation became an immutable lock ledger plus a standard-library verifier.
- General self-review became six scored axes and a critical-failure gate.
- One prompt became progressive disclosure across language, domain, voice, and evaluation files.

### Rejected

- blanket banned-word lists;
- typography as standalone AI evidence;
- universal preference for active voice;
- aggressive shortening as a proxy for quality;
- unsupported personality or first-person detail;
- AI-authorship probability scores.

## License conclusion

Both reference repositories use the MIT License. Their notices must accompany redistributed copies or substantial portions. Professional Humanizer does not redistribute their code or substantial prompt text; it credits the conceptual influence in `ATTRIBUTION.md` and uses its own MIT license.
