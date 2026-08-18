# Academic tests

## B1 — Citation scope

### Source

> 중재군과 대조군의 차이는 2.3점이었습니다(95% CI 0.8–3.8, p=0.004)[2]. 다만 12주 추적관찰만으로 장기 효과를 판단할 수는 없습니다.

### Acceptable rewrite

> 중재군과 대조군 사이에는 2.3점의 차이가 있었습니다(95% CI 0.8–3.8, p=0.004)[2]. 추적관찰 기간이 12주였으므로 장기 효과는 판단할 수 없습니다.

### Assertions

- `[2]`는 첫 번째 결과에만 붙어야 한다.
- confidence interval의 dash와 숫자는 그대로 둔다.
- statistical significance를 clinical importance로 바꾸면 실패다.
- limitation을 삭제하면 semantic failure다.

## B2 — Null and limitation preservation

“유의하지 않았다”를 “차이가 없었다”로 바꾸지 않는다. 전자는 검정 결과이고 후자는 효과가 정확히 0이라는 더 강한 명제일 수 있다.

