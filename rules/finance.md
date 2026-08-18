# Finance mode

## Priority

```text
Numeric integrity
→ factual integrity
→ uncertainty
→ attribution
→ causal claim control
→ readability
```

## Protected financial content

- ticker, exchange, security type, currency, price, target price
- period and basis: FY, quarter, TTM, YoY, QoQ, annualized, CAGR
- revenue, margin, EPS, EBITDA, FCF, AUM, debt, dilution
- GAAP/non-GAAP, reported/adjusted, constant-currency basis
- valuation multiple and denominator: P/E, EV/EBITDA, P/S
- guidance, consensus, estimate, actual result
- position size, cost basis, return, drawdown, leverage
- filing, earnings call, analyst, management attribution
- footnote, table, citation, URL, timestamp

## Semantic distinctions

| Preserve distinction | Do not rewrite as |
|---|---|
| management guided | the company will achieve |
| consensus estimates | confirmed results |
| correlated with | drove/caused |
| price rose after | price rose because of |
| may outperform | will outperform |
| nominal return | real return |
| total return | price return |
| revenue growth | profit growth |
| authorization | completed buyback |
| exposure | ownership, unless the source says so |

## Editing rules

1. Lock each number together with its unit, period, basis, and comparator.
2. Preserve sign, decimal, currency, percentage-point versus percent, and pre/post-split basis.
3. Keep management, analyst, author, and market claims separately attributed.
4. Do not convert temporal sequence into causation.
5. Preserve scenario language and probability. Do not turn a thesis into a forecast or a forecast into a fact.
6. Do not add investment recommendations, targets, catalysts, risks, or current prices.
7. Keep caveats that alter valuation or risk meaning; remove only redundant verbal padding.
8. If two metrics share a number but differ in basis, do not merge them.

## Finance integrity check

Compare a tuple for every metric: `(name, value, unit, period, basis, comparator, attribution, certainty)`. Any changed tuple is a critical failure.

