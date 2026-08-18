# Factual integrity evaluation

## Exact-lock check

Compare source and rewrite for exact preservation of:

- numeric strings and signs
- units and dose expressions
- dates, times, periods, quarters
- URLs and DOI
- citation and reference markers
- direct quotation text
- manually protected terms and entities

When files are available, use:

```bash
python3 scripts/verify_locks.py extract source.txt --output locks.json \
  --entity "protected term"
python3 scripts/verify_locks.py verify source.txt rewrite.txt --manifest locks.json
```

The script catches exact token drift; it does not replace semantic review.

## Factual ledger

For each factual item, compare:

| Type | Required tuple |
|---|---|
| number | value, sign, unit, scale, period, comparator |
| citation | marker, supported claim, scope |
| medical | term, dose, route, frequency, duration, indication, certainty |
| finance | metric, value, currency/unit, period, basis, attribution |
| person/entity | exact identity, role, action, time |
| quotation | exact text, speaker, source |

## Unsupported-addition check

Ask of every candidate clause: “Where is this stated in the source?” If no exact or logically equivalent source span exists, remove the clause. Plausibility, common knowledge, or domain expertise is not authorization.

## Critical failures

Any one of the following requires a new rewrite:

- a number, sign, unit, date, time, dose, or ticker changes
- a citation, reference, URL, or quote is deleted, altered, duplicated, or attached to a wider claim
- a medical term or financial metric changes meaning
- a new fact, example, source, statistic, mechanism, or causal claim appears
- a source statement is presented as the author's fact
- a patient, management, analyst, researcher, or institution is misattributed
- uncertainty, limitation, condition, or exception disappears
- an opinion becomes an objective statement

## Score

- 100: all exact locks and factual tuples match; no unsupported clause.
- 95–99: exact locks match and all facts survive; only a harmless placement change needs attention.
- 85–94: a factual relation or attribution is ambiguous.
- 1–84: factual detail is lost, widened, or added.
- 0: any critical failure remains.

Do not accept a final rewrite below 100 when exact locks exist. If an exact item is intentionally changed at the user's explicit request, document the exception and exclude only that item from the lock manifest.

