# Semantic preservation evaluation

## Purpose

Check whether the rewrite says the same thing, not merely whether it contains similar words.

## Atomic claim ledger

Split the source into atomic claims. For each claim, record:

```yaml
claim_id: C01
proposition: "원문의 명제"
speaker_or_source: author
polarity: positive
modality: possible
scope: "일부 환자"
time: "12주 후"
conditions:
  - "치료를 지속한 경우"
relation: association
protected_entities:
  - "12주"
```

Map every source claim to one or more candidate sentences. Reordering and sentence splitting are allowed; deletion, unsupported addition, merger that changes scope, or altered attribution are not.

## Comparison dimensions

Check each pair for:

1. Proposition: the same event, state, or judgment remains.
2. Polarity: negative has not become positive or vice versa.
3. Modality: may, can, likely, should, must, and is remain distinct.
4. Scope: all, some, most, subgroup, and condition remain distinct.
5. Time: tense, date, sequence, and duration remain.
6. Conditions and exceptions: if, unless, except, only, and under remain.
7. Relation: association, prediction, comparison, and causation remain distinct.
8. Attribution: author, source, management, patient, clinician, and study remain distinct.
9. Comparison direction: higher/lower, increase/decrease, benefit/harm remain.
10. Discourse role: observed result, interpretation, recommendation, and opinion remain distinct.

## Failure classes

- `S1 omission`: a source claim disappears.
- `S2 addition`: a new claim appears.
- `S3 polarity`: negation changes.
- `S4 modality`: certainty or obligation changes.
- `S5 scope`: population, condition, exception, or time changes.
- `S6 relation`: association becomes causation or prediction becomes fact.
- `S7 attribution`: a claim is assigned to the wrong speaker or source.
- `S8 comparison`: direction or comparator changes.

S2 through S8 are critical when they affect substantive meaning. S1 is critical unless the deleted text was demonstrably redundant and every unique proposition remains elsewhere.

## Score

- 100: every atomic claim and relation maps cleanly; no ambiguity added.
- 95–99: wording or order changed without substantive drift; one mapping required interpretation but remains equivalent.
- 85–94: minor scope or emphasis ambiguity that should be repaired.
- 70–84: one substantive claim is weakened, merged, or unclear.
- 1–69: multiple claims drift.
- 0: a critical claim is reversed, invented, deleted, or causally upgraded.

Do not accept a final rewrite below 95. Repair from the source, not from the failed rewrite.

