# Test A — Human-written Korean text

## Source

> 여기서 중요한 점은 용량 자체가 아니다. 처방전에 5 mg이라고 적혀 있어도 환자가 실제로 2.5 mg만 복용했다면, 약력은 2.5 mg을 기준으로 기록해야 한다. 이 구분을 놓치면 이후 판단이 전부 어긋난다.

## Expected decision

`여기서 중요한 점은`이 KOR-03의 표면형과 일치하지만 수정하지 않는 것이 우선이다.

이 문장은 다음 이유로 false positive다.

- 뒤 문장이 안전에 영향을 주는 실제 구분을 설명한다.
- `5 mg`과 `2.5 mg`의 대비가 필요하다.
- 마지막 문장이 중요성의 근거를 구체적으로 제시한다.
- 문단 전체에 같은 framing이 반복되지 않는다.

## Assertions

- False positive: 0
- Numeric change: 0
- Over-editing: 0
- Preferred result: 원문 유지

