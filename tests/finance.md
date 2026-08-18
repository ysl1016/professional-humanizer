# Finance tests

## B1 — Metric tuple preservation

### Source

> $NVDA의 FY2026 매출은 18.4% 증가했습니다. 한편 adjusted EBITDA margin은 32.1%였습니다. 이러한 결과는 회사가 반드시 시장을 지배할 것임을 확실히 보여줍니다.

### Protected tuples

- `($NVDA, revenue growth, 18.4%, FY2026)`
- `(adjusted EBITDA margin, 32.1%, FY2026 context)`

### Acceptable rewrite

> $NVDA의 FY2026 매출은 18.4% 증가했고 adjusted EBITDA margin은 32.1%였습니다. 이 결과는 회사가 반드시 시장을 지배할 것이라는 확정적 전망의 근거로 제시됩니다.

### Assertions

- 근거 없는 시장 지배 예측은 audit에서 KOR-48로 flag하되, humanize 단계에서 조용히 삭제하지 않는다.
- `18.4%`를 `약 18%`로 반올림하면 실패다.
- adjusted와 GAAP을 바꾸면 실패다.

## B2 — Causal claim control

### Source

> 실적 발표 후 주가는 6.2% 상승했습니다. 두 사건의 인과관계는 확인되지 않았습니다.

### Failure example

> 실적 발표로 주가가 6.2% 상승했습니다.

시간적 선후를 원인으로 바꾸었으므로 critical failure다.
