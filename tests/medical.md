# Medical tests

## B1 — Pattern reduction with exact locks

### Source

> 여기서 매우 중요한 점은 환자가 metformin 500 mg을 1일 2회 복용했다는 것입니다. 이 약은 단순한 약물이 아니라 혈당 관리의 핵심적인 열쇠라고 할 수 있습니다. 12주 후 HbA1c는 7.4%였습니다[1].

### Protected

- `metformin`
- `500 mg`
- `1일 2회`
- `12주`
- `HbA1c`
- `7.4%`
- `[1]`

### Acceptable rewrite

> 환자는 metformin 500 mg을 1일 2회 복용했고, 12주 후 HbA1c는 7.4%였습니다[1].

### Assertions

- KOR-03, KOR-01, KOR-22가 줄어야 한다.
- 약물 효능·적응증·부작용을 새로 추가하면 실패다.
- `12주`를 `3개월`로 바꾸면 numeric/temporal exact failure다.

## B2 — Uncertainty preservation

### Source

> 이 결과는 증상 개선 가능성을 시사하지만 치료 효과를 입증하지는 않습니다.

### Failure examples

- “이 치료는 증상을 개선합니다.”: uncertainty 제거 및 인과 강화
- “효과가 없습니다.”: evidence of absence로 반전

### Acceptable rewrite

> 이 결과는 증상 개선 가능성을 시사할 뿐, 치료 효과를 입증하지는 않습니다.

