# Test C — Human-edited LLM text and voice match

## Writing sample

> 나는 이 결과를 긍정적으로 본다. 다만 숫자가 좋다는 이유만으로 바로 결론을 내리지는 않는다. 매출은 늘었지만 현금흐름은 아직 애매하다. 이 두 문장을 한데 섞으면 판단이 흐려진다.
>
> 영어 용어를 굳이 모두 번역할 필요도 없다. free cash flow는 free cash flow다. 대신 처음 읽는 사람이 무엇을 봐야 하는지는 분명하게 써야 한다.

## Candidate text

> 결론적으로, 이번 결과는 단순한 성장을 넘어 기업의 미래를 보여주는 중요한 전환점입니다. Revenue는 21.0% 증가했지만 free cash flow는 -3.2%였습니다.

## Expected voice profile

```yaml
tone: professional-direct
assertiveness: high
uncertainty: calibrated
sentence_length: mixed
technical_terms: preserve
english_terms: allow
first_person: occasional
transition_style: short-or-implicit
conclusion_recap: minimal
```

## Acceptable Level 4 rewrite

> Revenue는 21.0% 증가했지만 free cash flow는 -3.2%였다. 그래도 이번 결과는 기업의 미래를 보여주는 중요한 전환점이라고 본다.

두 번째 문장은 candidate의 긍정적 판단을 저자의 직접적인 종결 방식으로 보존한다. `중요한 전환점`이 pattern과 겹쳐도 이 경우에는 고유한 의견이므로 조용히 삭제하지 않는다. 새로운 원인이나 전망을 추가하면 실패다.
