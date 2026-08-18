# Korean-first AI-writing pattern taxonomy

표현 자체를 금지하지 않는다. 반복 빈도, 문장 리듬, 담화 기능, 장르, 저자 sample을 함께 평가한다. pattern ID는 저자 판별 코드가 아니라 관찰 가능한 편집 신호다.

아래 revision과 rewrite strategy는 해당 표현이 고유한 명제·의견·정서·범위·귀속을 전혀 추가하지 않을 때만 삭제를 허용한다. atomic claim ledger에서 고유 의미가 확인되면 그 의미를 보존한 채 framing만 줄이고, 둘을 분리할 수 없으면 원문을 유지한 뒤 audit에서 설명한다.

## 목차와 색인

| ID | Name | ID | Name |
|---|---|---|---|
| KOR-01 | 단순 부정-대조 | KOR-25 | 피동·행위자 삭제 |
| KOR-02 | A를 넘어 B | KOR-26 | 동의어 순환 |
| KOR-03 | 중요성 지시 | KOR-27 | 수식어·강조어 누적 |
| KOR-04 | 예고형 진행 | KOR-28 | 홍보성 최상급 |
| KOR-05 | 독점적 통찰 | KOR-29 | 모호한 출처 |
| KOR-06 | 서론 비우기 | KOR-30 | 해석 꼬리표 |
| KOR-07 | 재진술 중복 | KOR-31 | 내용 없는 의미 부여 |
| KOR-08 | 결론 표지 중복 | KOR-32 | 챗봇 인사·과잉 동의 |
| KOR-09 | 문단 미니요약 | KOR-33 | 후속 제안 꼬리말 |
| KOR-10 | 기계적 순번 | KOR-34 | 괄호 풀이 과잉 |
| KOR-11 | 억지 삼분법 | KOR-35 | 동일 개념 이중 정의 |
| KOR-12 | 구조적 대칭 | KOR-36 | 콜론형 라벨 나열 |
| KOR-13 | 연결어 연쇄 | KOR-37 | 굵은 미니제목 목록 |
| KOR-14 | 무의미한 대조 접속 | KOR-38 | 불필요한 목록화 |
| KOR-15 | 인과 도약 연결 | KOR-39 | 장식적 기호 |
| KOR-16 | 제목-첫문장 중복 | KOR-40 | 종결어미 단조로움 |
| KOR-17 | 낙관적 종결 | KOR-41 | 문장 길이 균질화 |
| KOR-18 | 가짜 심오한 종결 | KOR-42 | 단문 파편 연쇄 |
| KOR-19 | 자문자답 | KOR-43 | 지시어 연쇄 |
| KOR-20 | 가상 반론 선제 대응 | KOR-44 | 주어 생략 모호성 |
| KOR-21 | 가짜 대안 기각 | KOR-45 | 번역투 조사·구문 |
| KOR-22 | 중요도 부풀리기 | KOR-46 | 영어 혼용 불일치 |
| KOR-23 | 추상명사 누적 | KOR-47 | 과잉 유보·완곡 |
| KOR-24 | 명사화·약한 서술어 | KOR-48 | 확실성 과장 |

## 담화와 프레이밍

### KOR-01 — 단순 부정-대조

- id: `KOR-01`
- name: 단순 부정-대조
- description: “단순히 A가 아니라 B다”처럼 앞 절을 약하게 세운 뒤 뒤 절을 강조하는 틀이 반복된다.
- severity: Medium
- examples:
  - detected: “이것은 단순히 운동의 문제가 아닙니다. 삶의 질의 문제입니다.”
  - revision: “운동을 지속할 수 있는지는 삶의 질에도 영향을 줄 수 있습니다.”
- false_positive_conditions:
  - 실제로 두 개념을 구별해야 하거나 상대 주장을 직접 반박하는 문맥이면 유지한다.
- rewrite_strategy:
  - B를 직접 진술하고, A와 B의 관계가 정보라면 한 문장 안에서 정확히 설명한다.

### KOR-02 — A를 넘어 B

- id: `KOR-02`
- name: A를 넘어 B
- description: “A를 넘어 B”, “A 이상의 의미”가 구체적 관계 없이 중요성을 키우는 장치로 쓰인다.
- severity: Medium
- examples:
  - detected: “이 프로그램은 단순한 운동을 넘어 삶을 변화시키는 경험입니다.”
  - revision: “이 프로그램은 운동 기능과 일상 활동의 변화를 함께 다룹니다.”
- false_positive_conditions:
  - 범위 확장이 실제 논지이며 A와 B가 명확히 정의되어 있으면 flag하지 않는다.
- rewrite_strategy:
  - 추상적 확장 대신 추가되는 범위·기전·결과를 원문 정보 안에서 밝힌다.

### KOR-03 — 중요성 지시

- id: `KOR-03`
- name: 중요성 지시
- description: “여기서 중요한 점은”, “주목해야 할 점은”이 근거 대신 독자에게 중요도를 지시한다.
- severity: Medium
- examples:
  - detected: “여기서 중요한 점은 순응도가 매우 중요하다는 것입니다.”
  - revision: “치료 효과는 순응도에 따라 달라질 수 있습니다.”
- false_positive_conditions:
  - 긴 기술 문서에서 안전상 핵심 항목을 명시적으로 표시해야 하면 유지한다.
- rewrite_strategy:
  - 중요성 표지를 삭제하고 왜 중요한지 보여주는 사실·결과를 앞세운다.

### KOR-04 — 예고형 진행

- id: `KOR-04`
- name: 예고형 진행
- description: “먼저 살펴보겠습니다”, “이를 이해하기 위해”처럼 내용을 말하기 전에 진행을 예고한다.
- severity: Low
- examples:
  - detected: “먼저 GLP-1 수용체 작용제의 특징을 살펴보겠습니다.”
  - revision: “GLP-1 수용체 작용제는 다음과 같은 특징이 있습니다.”
- false_positive_conditions:
  - 강의 대본, 교육과정 안내, 긴 절의 navigation에 실제 기능이 있으면 유지한다.
- rewrite_strategy:
  - 예고를 삭제하고 핵심 내용이나 정확한 소제목으로 바로 시작한다.

### KOR-05 — 독점적 통찰

- id: `KOR-05`
- name: 독점적 통찰
- description: “대부분 놓치는”, “아무도 말하지 않는”으로 평범한 주장을 숨은 통찰처럼 포장한다.
- severity: Medium
- examples:
  - detected: “대부분의 투자자가 놓치는 핵심은 현금흐름입니다.”
  - revision: “이 분석에서는 현금흐름을 우선 확인합니다.”
- false_positive_conditions:
  - 실제 조사자료로 인지 격차가 입증되고 출처가 붙어 있으면 보존한다.
- rewrite_strategy:
  - 독점성이 수사적 반복이면 줄이고 분석 기준을 직접 제시한다. “대부분이 놓친다”는 주장 자체가 고유 명제이면 삭제하지 말고 출처 필요성을 표시한다.

### KOR-06 — 서론 비우기

- id: `KOR-06`
- name: 서론 비우기
- description: “오늘날 빠르게 변화하는 환경에서”처럼 어느 주제에도 붙일 수 있는 문장으로 시작한다.
- severity: Medium
- examples:
  - detected: “오늘날 빠르게 변화하는 의료 환경에서 건강관리는 그 어느 때보다 중요합니다.”
  - revision: “이 글은 만성질환 환자의 운동 순응도를 다룹니다.”
- false_positive_conditions:
  - 특정 변화의 시점·기전·영향이 바로 이어지고 문장이 그 맥락을 한정하면 유지한다.
- rewrite_strategy:
  - portability가 높은 문장을 삭제하고 대상·문제·판단으로 시작한다.

### KOR-07 — 재진술 중복

- id: `KOR-07`
- name: 재진술 중복
- description: “즉”, “다시 말해”, “바꿔 말하면” 뒤에서 새 정보 없이 같은 뜻을 반복한다.
- severity: Medium
- examples:
  - detected: “검사는 정상이었습니다. 즉, 검사에서 이상 소견이 발견되지 않았습니다.”
  - revision: “검사에서는 이상 소견이 발견되지 않았습니다.”
- false_positive_conditions:
  - 전문 개념을 실제로 더 쉬운 말로 풀거나 범위를 명확히 하면 유지한다.
- rewrite_strategy:
  - 더 정확하거나 독자에게 적합한 한 문장만 남긴다.

### KOR-08 — 결론 표지 중복

- id: `KOR-08`
- name: 결론 표지 중복
- description: “결론적으로”, “종합하면”, “따라서 결국”이 연속되거나 이미 끝난 논지를 다시 닫는다.
- severity: Medium
- examples:
  - detected: “종합하면 이러한 점을 고려할 때 결국 운동이 중요합니다.”
  - revision: “따라서 이 환자에게는 지속 가능한 운동 계획이 필요합니다.”
- false_positive_conditions:
  - 긴 보고서의 공식 결론 절에서 한 번 쓰여 구조를 명확히 하면 허용한다.
- rewrite_strategy:
  - 결론 표지는 하나만 남기고 마지막 판단·행동으로 끝낸다.

### KOR-09 — 문단 미니요약

- id: `KOR-09`
- name: 문단 미니요약
- description: 각 문단 끝에 “이는 ~을 의미한다”가 붙어 본문을 반복적으로 재해석한다.
- severity: Medium
- examples:
  - detected: “이탈률은 18%였습니다. 이는 이탈 관리가 중요하다는 것을 의미합니다.”
  - revision: “이탈률은 18%였고, 다음 단계에서는 이탈 원인을 분석해야 합니다.”
- false_positive_conditions:
  - 수치의 실무적 함의가 본문에 없고 그 함의가 원문 주장으로 명시되어 있으면 유지한다.
- rewrite_strategy:
  - 단순 요약은 삭제하고, 원문에 있는 구체적 함의나 다음 행동만 남긴다.

### KOR-10 — 기계적 순번

- id: `KOR-10`
- name: 기계적 순번
- description: 실제 논리보다 “첫째, 둘째, 셋째, 마지막으로” 틀에 맞춰 내용을 균등 배치한다.
- severity: Contextual
- examples:
  - detected: “첫째는 안전성입니다. 둘째는 효과입니다. 셋째는 편의성입니다.”
  - revision: “평가 우선순위는 안전성, 효과, 편의성 순입니다.”
- false_positive_conditions:
  - 절차, 법적 요건, 순위처럼 순서 자체가 정보이면 유지한다.
- rewrite_strategy:
  - 순서가 정보가 아니면 문장·표·비균등한 목록 중 내용에 맞는 구조를 택한다.

### KOR-11 — 억지 삼분법

- id: `KOR-11`
- name: 억지 삼분법
- description: 완결감을 위해 의미상 필요하지 않은 세 항목이나 세 형용사를 반복적으로 만든다.
- severity: Low
- examples:
  - detected: “정확하고, 신속하며, 혁신적인 솔루션입니다.”
  - revision: “처리 시간을 줄이면서 정확도를 유지하는 솔루션입니다.”
- false_positive_conditions:
  - 실제로 세 구성요소가 모두 독립적이고 빠질 수 없으면 유지한다.
- rewrite_strategy:
  - 의미가 있는 항목 수만 남기고 평가어보다 구체적 속성을 쓴다.

### KOR-12 — 구조적 대칭

- id: `KOR-12`
- name: 구조적 대칭
- description: 모든 문단과 section이 같은 길이·문장 수·문법 구조·마무리를 가진다.
- severity: Medium
- examples:
  - detected: “정의 2문장→장점 3개→요약 1문장”이 모든 절에서 반복된다.
  - revision: 핵심 내용이 많은 절은 늘리고 단순한 절은 합친다.
- false_positive_conditions:
  - 비교표, 규격서, 교육용 템플릿처럼 동일 구조가 검색성과 비교를 돕는 경우 유지한다.
- rewrite_strategy:
  - 각 내용의 정보량과 기능에 따라 문단 길이·구조를 다르게 배치한다.

### KOR-13 — 연결어 연쇄

- id: `KOR-13`
- name: 연결어 연쇄
- description: “뿐만 아니라, 더 나아가, 한편, 이와 함께, 동시에”가 문장마다 기계적으로 붙는다.
- severity: Medium
- examples:
  - detected: “또한 A입니다. 더 나아가 B입니다. 이와 함께 C입니다.”
  - revision: “A입니다. B는 C와 함께 작용합니다.”
- false_positive_conditions:
  - 논리 관계를 오해할 수 있어 접속 표지가 꼭 필요하거나 저자 sample의 특징이면 유지한다.
- rewrite_strategy:
  - 관계가 자명하면 생략하고, 필요한 곳에는 가장 정확한 연결어 하나만 쓴다.

### KOR-14 — 무의미한 대조 접속

- id: `KOR-14`
- name: 무의미한 대조 접속
- description: 실제 대조가 없는데 “반면”, “그러나”, “한편”으로 문장 전환을 만든다.
- severity: Medium
- examples:
  - detected: “운동은 주 3회 시행했습니다. 반면 식이는 기록했습니다.”
  - revision: “운동은 주 3회 시행했고 식이는 별도로 기록했습니다.”
- false_positive_conditions:
  - 두 조건·집단·결과가 실제로 대비되면 유지한다.
- rewrite_strategy:
  - 병렬·추가·시간 관계에 맞는 구조로 바꾸거나 접속어를 삭제한다.

### KOR-15 — 인과 도약 연결

- id: `KOR-15`
- name: 인과 도약 연결
- description: 근거가 연관성이나 시간적 선후만 보여주는데 “따라서”, “그 결과”로 인과관계를 만든다.
- severity: High
- examples:
  - detected: “운동군의 점수가 높았습니다. 따라서 운동이 점수 상승을 유발했습니다.”
  - revision: “운동군에서 더 높은 점수가 관찰됐지만, 이 결과만으로 인과관계를 확정할 수는 없습니다.”
- false_positive_conditions:
  - 원문 연구설계와 주장에 인과 해석이 명시적으로 허용되어 있으면 유지한다.
- rewrite_strategy:
  - 원문의 관계 수준으로 되돌리고 causal verb를 association·observation 표현으로 낮춘다.

### KOR-16 — 제목-첫문장 중복

- id: `KOR-16`
- name: 제목-첫문장 중복
- description: 소제목 바로 아래 첫 문장이 제목을 정보 없이 다시 말한다.
- severity: Low
- examples:
  - detected: “## 부작용\n\n부작용에 대해 알아보겠습니다.”
  - revision: “## 부작용\n\n가장 흔한 이상반응은…”
- false_positive_conditions:
  - 접근성·교육상 명시적 topic sentence가 필요한 형식이면 허용한다.
- rewrite_strategy:
  - 반복 문장을 삭제하고 첫 번째 실질 정보로 시작한다.

### KOR-17 — 낙관적 종결

- id: `KOR-17`
- name: 낙관적 종결
- description: 근거 없이 “앞으로가 기대된다”, “밝은 미래” 같은 긍정적 전망으로 끝낸다.
- severity: Medium
- examples:
  - detected: “앞으로도 지속적인 혁신을 통해 더 나은 미래가 기대됩니다.”
  - revision: “다음 평가는 12주 후 시행합니다.”
- false_positive_conditions:
  - 공식 비전 선언문이거나 구체적 계획·근거가 전망을 뒷받침하면 유지한다.
- rewrite_strategy:
  - 중복된 낙관은 마지막 구체적 사실·판단·행동으로 흡수한다. 고유한 전망이나 정서이면 저자의 stance로 보존한다.

### KOR-18 — 가짜 심오한 종결

- id: `KOR-18`
- name: 가짜 심오한 종결
- description: 마지막에 새로운 정보 없는 비유·격언·mic-drop 문장을 붙인다.
- severity: Medium
- examples:
  - detected: “결국 데이터는 숫자가 아니라 미래를 비추는 거울입니다.”
  - revision: 마지막으로 확인된 데이터의 의미나 조치를 남긴다.
- false_positive_conditions:
  - 에세이·연설에서 비유가 글 전체의 실제 motif이고 저자 voice와 일치하면 유지한다.
- rewrite_strategy:
  - 비유가 앞 내용을 반복할 때만 삭제한다. 고유한 판단·정서를 담으면 더 평범한 문장으로 의미를 보존하거나 원문을 유지한다.

### KOR-19 — 자문자답

- id: `KOR-19`
- name: 자문자답
- description: “왜 그럴까요? 바로…”처럼 평범한 전환을 질문과 즉답으로 극화한다.
- severity: Low
- examples:
  - detected: “왜 중요할까요? 바로 지속 가능성 때문입니다.”
  - revision: “지속 가능성이 중요한 이유입니다.”
- false_positive_conditions:
  - 독자의 실제 질문을 다루는 FAQ, 강의, 인터뷰, 문답 형식이면 유지한다.
- rewrite_strategy:
  - 질문을 삭제하고 답을 직접 진술하거나, 실제 탐구 질문이면 답을 충분히 전개한다.

### KOR-20 — 가상 반론 선제 대응

- id: `KOR-20`
- name: 가상 반론 선제 대응
- description: “오해하지 말아야 할 것은”, “제가 말하는 것은 ~가 아닙니다”로 제기되지 않은 반론을 막는다.
- severity: Medium
- examples:
  - detected: “오해하지 마십시오. 저는 비용이 중요하지 않다고 말하는 것이 아닙니다.”
  - revision: “비용도 고려해야 하지만, 이 분석의 우선순위는 안전성입니다.”
- false_positive_conditions:
  - 실제 반론의 출처가 있거나 안전·법률상 범위 제한이 필요하면 유지한다.
- rewrite_strategy:
  - 방어 문장을 삭제하고 실제 주장·범위·우선순위를 직접 밝힌다.

### KOR-21 — 가짜 대안 기각

- id: `KOR-21`
- name: 가짜 대안 기각
- description: 독자가 고려할 이유가 없는 대안을 잠깐 제시하고 즉시 기각해 본론을 늦춘다.
- severity: Medium
- examples:
  - detected: “단순히 전부 중단할 수도 있겠지만, 이는 현명하지 않습니다. 단계적 조정이 필요합니다.”
  - revision: “치료는 단계적으로 조정해야 합니다.”
- false_positive_conditions:
  - 실제 의사결정 문서에서 현실적인 대안과 기각 근거를 비교하면 유지한다.
- rewrite_strategy:
  - 가짜 대안을 삭제하고 실제 제약·선택·근거만 남긴다.

## 어휘와 주장 방식

### KOR-22 — 중요도 부풀리기

- id: `KOR-22`
- name: 중요도 부풀리기
- description: “매우 중요한”, “핵심적인”, “중대한 전환점”이 구체적 결과 없이 반복된다.
- severity: Medium
- examples:
  - detected: “이번 변화는 매우 중요한 의미를 가지는 핵심적 전환점입니다.”
  - revision: “이번 변화로 처방 절차가 3단계에서 2단계로 줄었습니다.”
- false_positive_conditions:
  - 위험 경고나 공식 분류에서 중요도 표현이 정확한 용어이면 유지한다.
- rewrite_strategy:
  - 원문에 있는 영향·규모·기전을 제시하고 중요도 라벨은 줄인다.

### KOR-23 — 추상명사 누적

- id: `KOR-23`
- name: 추상명사 누적
- description: “효율성 제고를 위한 체계성 강화의 필요성”처럼 명사가 겹쳐 행위와 주체가 흐려진다.
- severity: Medium
- examples:
  - detected: “관리 효율성 향상을 위한 실행 체계의 고도화가 필요합니다.”
  - revision: “관리 절차를 단순화하고 담당자를 명확히 해야 합니다.”
- false_positive_conditions:
  - 법률·정책·학술 용어로 정확히 정의된 명사구이면 유지한다.
- rewrite_strategy:
  - 가능한 범위에서 주체와 동사를 복원하되 전문 개념은 보호한다.

### KOR-24 — 명사화·약한 서술어

- id: `KOR-24`
- name: 명사화·약한 서술어
- description: “검토를 진행하다”, “영향을 미치게 되다”처럼 명사+일반동사가 직접 동사를 대신한다.
- severity: Low
- examples:
  - detected: “연구팀은 데이터에 대한 분석을 진행했습니다.”
  - revision: “연구팀은 데이터를 분석했습니다.”
- false_positive_conditions:
  - 행위의 단계·과정 자체가 중요하거나 고정 전문표현이면 유지한다.
- rewrite_strategy:
  - 의미가 같을 때만 직접 동사로 바꾸고 양태·시제는 보존한다.

### KOR-25 — 피동·행위자 삭제

- id: `KOR-25`
- name: 피동·행위자 삭제
- description: “결정이 이루어졌다”, “문제가 제기되었다”가 책임 주체를 불필요하게 감춘다.
- severity: Contextual
- examples:
  - detected: “용량 증량이 결정되었습니다.”
  - revision: “진료팀은 용량을 증량하기로 결정했습니다.”
- false_positive_conditions:
  - 행위자가 불명·불필요하거나 연구 보고의 객관적 초점 때문에 피동이 자연스러우면 유지한다.
- rewrite_strategy:
  - 원문에 행위자가 있을 때만 복원한다. 행위자를 추정하거나 창작하지 않는다.

### KOR-26 — 동의어 순환

- id: `KOR-26`
- name: 동의어 순환
- description: 같은 대상을 “도구-솔루션-플랫폼-시스템”처럼 바꿔 부르며 지시 대상이 불명확해진다.
- severity: Medium
- examples:
  - detected: “이 도구는 분석합니다. 해당 솔루션은 보고합니다. 이 플랫폼은 저장합니다.”
  - revision: “이 도구는 분석 결과를 보고하고 저장합니다.”
- false_positive_conditions:
  - 용어가 실제로 다른 계층·구성요소를 가리키면 구분을 유지한다.
- rewrite_strategy:
  - 가장 정확한 명칭 하나를 반복하고 필요하면 문장을 합친다.

### KOR-27 — 수식어·강조어 누적

- id: `KOR-27`
- name: 수식어·강조어 누적
- description: “매우, 상당히, 분명히, 근본적으로”가 겹쳐 실제 강도보다 표현 강도만 커진다.
- severity: Medium
- examples:
  - detected: “이는 매우 분명하고 상당히 중요한 차이입니다.”
  - revision: “두 군의 차이는 통계적으로 유의했습니다.”
- false_positive_conditions:
  - 직접 인용, 정량 scale의 언어, 저자 voice의 의도적 강조이면 유지한다.
- rewrite_strategy:
  - 근거가 있는 강도 표현만 남기고 나머지는 삭제한다.

### KOR-28 — 홍보성 최상급

- id: `KOR-28`
- name: 홍보성 최상급
- description: “혁신적”, “획기적”, “최고의”, “완벽한”이 비교 기준이나 근거 없이 붙는다.
- severity: Medium
- examples:
  - detected: “혁신적이고 완벽한 맞춤형 프로그램을 제공합니다.”
  - revision: “평가 결과에 따라 운동 강도와 구성을 조정합니다.”
- false_positive_conditions:
  - 광고 문안에서 검증된 claim을 사용하거나 고유 제품명이면 관련 규정을 따른다.
- rewrite_strategy:
  - 평가어를 기능·대상·방법·검증 가능한 차이로 바꾼다.

### KOR-29 — 모호한 출처

- id: `KOR-29`
- name: 모호한 출처
- description: “전문가들은”, “연구에 따르면”, “업계에서는”이 구체적 source 없이 권위를 빌린다.
- severity: High
- examples:
  - detected: “여러 연구에 따르면 이 치료는 매우 효과적입니다.”
  - revision: 출처를 명시한다. 원문에 source가 없으면 문장을 보존하고 결과 밖에서 출처 확인이 필요하다고 표시한다.
- false_positive_conditions:
  - 바로 인접한 citation이나 앞 문장에서 source가 명확히 정의되었으면 유지한다.
- rewrite_strategy:
  - 원문에 있는 source를 정확히 붙인다. 없으면 새 source를 만들거나 기존 주장을 조용히 삭제하지 말고 사용자에게 확인한다.

### KOR-30 — 해석 꼬리표

- id: `KOR-30`
- name: 해석 꼬리표
- description: 사실 뒤에 “~을 보여준다”, “~을 시사한다”, “~을 입증한다”가 반복되며 근거보다 해석을 과장한다.
- severity: Medium
- examples:
  - detected: “등록률이 증가해 프로그램의 혁신성을 보여줍니다.”
  - revision: “등록률은 증가했습니다.”
- false_positive_conditions:
  - 해석이 연구의 명시적 conclusion이며 근거 수준과 정확히 일치하면 유지한다.
- rewrite_strategy:
  - 앞 사실을 반복하는 라벨만 삭제한다. 고유한 해석은 주장으로 보존하고 근거·불확실성 문제는 별도로 flag한다.

### KOR-31 — 내용 없는 의미 부여

- id: `KOR-31`
- name: 내용 없는 의미 부여
- description: “가능성을 제시한다”, “의미를 가진다”가 무엇이 어떻게 가능한지 말하지 않는다.
- severity: Medium
- examples:
  - detected: “이 결과는 새로운 접근의 가능성을 제시한다는 점에서 의미가 있습니다.”
  - revision: “이 결과는 다음 연구에서 해당 접근을 검토할 근거가 될 수 있습니다.”
- false_positive_conditions:
  - 가능성의 대상과 다음 검증 단계가 문맥에 명확하면 유지한다.
- rewrite_strategy:
  - 가능성의 대상·조건·한계를 원문 범위에서 구체화한다. 고유한 가능성 주장을 정보 없이 삭제하지 않는다.

### KOR-32 — 챗봇 인사·과잉 동의

- id: `KOR-32`
- name: 챗봇 인사·과잉 동의
- description: 독립 글에 “좋은 질문입니다”, “물론입니다”, “정확한 지적입니다” 같은 대화 껍질이 남는다.
- severity: Low
- examples:
  - detected: “좋은 질문입니다! 말씀하신 대로 매우 복잡한 문제입니다.”
  - revision: “이 문제는 임상적 조건과 급여 기준을 나누어 검토해야 합니다.”
- false_positive_conditions:
  - 실제 대화·상담·답장이고 관계적 완충이 목적이면 유지할 수 있다.
- rewrite_strategy:
  - 독립 콘텐츠에서는 삭제하고 핵심 답변으로 시작한다.

### KOR-33 — 후속 제안 꼬리말

- id: `KOR-33`
- name: 후속 제안 꼬리말
- description: 완성된 글 끝에 “원하시면 더 알려드리겠습니다” 같은 assistant offer가 붙는다.
- severity: Low
- examples:
  - detected: “도움이 되셨길 바랍니다. 원하시면 표로도 정리해드리겠습니다.”
  - revision: 본문 마지막의 실제 결론에서 끝낸다.
- false_positive_conditions:
  - 고객 응대 메시지에서 후속 행동을 실제로 열어두어야 하면 유지한다.
- rewrite_strategy:
  - 출판용·독립 문서에서는 제거하고, 대화문에서는 구체적 다음 행동만 남긴다.

## 설명·표기·구조

### KOR-34 — 괄호 풀이 과잉

- id: `KOR-34`
- name: 괄호 풀이 과잉
- description: 거의 모든 전문용어 뒤에 영문·약어·번역·설명을 한꺼번에 괄호로 넣는다.
- severity: Contextual
- examples:
  - detected: “삶의 질(Quality of Life, QoL, 일상에서 느끼는 전반적 건강상태)”
  - revision: “삶의 질(quality of life, QoL)”을 첫 1회 정의하고 이후에는 QoL로 쓴다.
- false_positive_conditions:
  - 교육 대상이 초심자이거나 정확한 bilingual definition이 필요한 첫 등장이라면 유지한다.
- rewrite_strategy:
  - 독자와 voice profile에 맞춰 첫 정의만 남기고 중복 풀이를 줄인다.

### KOR-35 — 동일 개념 이중 정의

- id: `KOR-35`
- name: 동일 개념 이중 정의
- description: 용어를 정의한 직후 다른 문장으로 같은 정의를 반복한다.
- severity: Low
- examples:
  - detected: “순응도는 계획을 따르는 정도입니다. 즉, 처방을 얼마나 잘 지키는지를 뜻합니다.”
  - revision: “순응도는 처방 계획을 따르는 정도입니다.”
- false_positive_conditions:
  - 두 번째 문장이 실제 사례·측정법·범위를 추가하면 유지한다.
- rewrite_strategy:
  - 가장 정확하고 독자에게 맞는 한 정의로 합친다.

### KOR-36 — 콜론형 라벨 나열

- id: `KOR-36`
- name: 콜론형 라벨 나열
- description: “핵심 포인트:”, “문제점:”, “해결책:”처럼 모든 문장을 라벨과 reveal로 만든다.
- severity: Low
- examples:
  - detected: “핵심: 순응도입니다. 이유: 지속성이기 때문입니다.”
  - revision: “지속적인 참여를 위해 순응도를 먼저 확인해야 합니다.”
- false_positive_conditions:
  - 양식, 차트, case form, 요약 카드에서 라벨이 검색성을 높이면 유지한다.
- rewrite_strategy:
  - prose에서는 완전한 문장으로 합치고, 구조화 데이터에서는 유지한다.

### KOR-37 — 굵은 미니제목 목록

- id: `KOR-37`
- name: 굵은 미니제목 목록
- description: 모든 bullet이 `**라벨:** 설명`으로 시작해 짧은 산문도 카드형 목록으로 보인다.
- severity: Low
- examples:
  - detected: “- **안전성:** 안전성을 확인합니다. - **효과:** 효과를 봅니다.”
  - revision: “안전성을 먼저 확인한 뒤 효과를 평가합니다.”
- false_positive_conditions:
  - 비교, 체크리스트, 운영 매뉴얼처럼 빠른 탐색이 목적이면 유지한다.
- rewrite_strategy:
  - 두세 개의 짧은 항목은 산문으로 합치고 독립 정보가 많은 목록만 유지한다.

### KOR-38 — 불필요한 목록화

- id: `KOR-38`
- name: 불필요한 목록화
- description: 한 문장으로 충분한 내용을 과도한 bullet·numbering으로 세로로 늘린다.
- severity: Low
- examples:
  - detected: “장점은 1. 빠름 2. 간단함 3. 편리함입니다.”
  - revision: “절차가 간단해 처리 시간이 짧습니다.”
- false_positive_conditions:
  - 실행 항목, 요건, 비교대상, 순차 절차는 목록을 유지한다.
- rewrite_strategy:
  - 정보의 독립성·검색 필요성이 낮으면 자연스러운 산문으로 바꾼다.

### KOR-39 — 장식적 기호

- id: `KOR-39`
- name: 장식적 기호
- description: emoji, 체크표시, 불꽃, 화살표가 정보 기능 없이 제목과 항목을 장식한다.
- severity: Low
- examples:
  - detected: “🚀 핵심 전략 / ✅ 반드시 확인 / 💡 인사이트”
  - revision: “핵심 전략 / 확인 항목 / 해석”
- false_positive_conditions:
  - social post의 확립된 brand voice나 상태 표시처럼 기호가 의미를 전달하면 유지한다.
- rewrite_strategy:
  - 장식만 하는 기호는 삭제하고 필요한 상태는 텍스트·표 구조로 표현한다.

### KOR-40 — 종결어미 단조로움

- id: `KOR-40`
- name: 종결어미 단조로움
- description: 인접한 모든 문장이 동일한 “~입니다/~합니다” 또는 “~다” 길이와 박자로 끝난다.
- severity: Contextual
- examples:
  - detected: “효과적입니다. 안전합니다. 편리합니다. 중요합니다.”
  - revision: “효과와 안전성을 함께 평가해야 하며, 실제 사용에서는 편의성도 영향을 줍니다.”
- false_positive_conditions:
  - 공문, 규정, 간단한 안내처럼 종결의 일관성이 장르 관행이면 유지한다.
- rewrite_strategy:
  - 의미상 연결되는 문장을 합치고 문장 길이·서술 구조를 자연스럽게 변주한다.

### KOR-41 — 문장 길이 균질화

- id: `KOR-41`
- name: 문장 길이 균질화
- description: 거의 모든 문장이 비슷한 음절 수와 절 수를 가져 중간 길이 cadence가 계속된다.
- severity: Medium
- examples:
  - detected: 비슷한 길이의 15~20어절 문장이 문단 전체에서 반복된다.
  - revision: 핵심 판단은 짧게, 조건과 예외가 있는 설명은 길게 둔다.
- false_positive_conditions:
  - 초급 독자용 교육자료나 접근성 기준이 일정 길이를 요구하면 유지한다.
- rewrite_strategy:
  - 정보 복잡도에 따라 문장 길이를 조정하되 인위적 fragment를 만들지 않는다.

### KOR-42 — 단문 파편 연쇄

- id: `KOR-42`
- name: 단문 파편 연쇄
- description: “그게 전부입니다. 더는 없습니다. 바로 이것입니다.”처럼 짧은 문장을 연속해 강제 punchline을 만든다.
- severity: Medium
- examples:
  - detected: “기준은 하나입니다. 안전성. 그게 전부입니다.”
  - revision: “이 단계에서는 안전성을 우선 기준으로 삼습니다.”
- false_positive_conditions:
  - 실제 연설·광고·개인 essay에서 의도적 리듬이 voice sample과 일치하면 일부 유지한다.
- rewrite_strategy:
  - 관련 fragment를 완전한 문장으로 합치고 강조용 단문은 한 번만 남긴다.

### KOR-43 — 지시어 연쇄

- id: `KOR-43`
- name: 지시어 연쇄
- description: “이러한, 이는, 이를 통해, 이와 같은”이 연속되며 지시 대상이 흐려진다.
- severity: Medium
- examples:
  - detected: “이러한 결과가 나타났습니다. 이는 중요합니다. 이를 통해 개선할 수 있습니다.”
  - revision: “등록률 증가는 유지 전략을 재검토할 근거가 됩니다.”
- false_positive_conditions:
  - 직전 명사가 하나뿐이고 반복 회피보다 지시어가 더 자연스러우면 유지한다.
- rewrite_strategy:
  - 지시 대상을 정확한 명사로 한 번 복원하고 중복 문장을 합친다.

### KOR-44 — 주어 생략 모호성

- id: `KOR-44`
- name: 주어 생략 모호성
- description: 한국어의 자연스러운 주어 생략을 과도하게 사용해 행위자·판단 주체·인용 주체가 바뀐다.
- severity: High
- examples:
  - detected: “검토했고 변경이 필요하다고 판단했습니다.”
  - revision: “연구팀이 자료를 검토했고, 위원회는 변경이 필요하다고 판단했습니다.”
- false_positive_conditions:
  - 문단 전체의 주체가 하나로 명확하고 반복 시 오히려 부자연스러우면 유지한다.
- rewrite_strategy:
  - 원문에 확인되는 주체만 필요한 위치에 복원한다. 추정해서 넣지 않는다.

### KOR-45 — 번역투 조사·구문

- id: `KOR-45`
- name: 번역투 조사·구문
- description: “~의 관점에서”, “~를 통해”, “~에 있어서”, “~에 관하여”가 영어 구조를 따라 불필요하게 반복된다.
- severity: Low
- examples:
  - detected: “효율성의 관점에서 이 도구를 통해 개선을 달성할 수 있습니다.”
  - revision: “이 도구는 업무 효율을 높일 수 있습니다.”
- false_positive_conditions:
  - 관점·수단·대상이 실제 의미 차이를 만들거나 학술 용어이면 유지한다.
- rewrite_strategy:
  - 조사구를 직접 주어·목적어·동사로 바꾸되 의미 관계를 단순화하지 않는다.

### KOR-46 — 영어 혼용 불일치

- id: `KOR-46`
- name: 영어 혼용 불일치
- description: 같은 개념을 한국어·영어·약어로 무작위 교대하거나 불필요한 영어가 전문성 장식으로 쓰인다.
- severity: Contextual
- examples:
  - detected: “순응도, compliance, adherence를 높이는 컴플라이언스 전략”
  - revision: 첫 등장에 “순응도(adherence)”로 정의한 뒤 한 용어를 일관되게 사용한다.
- false_positive_conditions:
  - 서로 다른 전문 개념이거나 저자·독자 집단의 관행상 bilingual usage가 필요하면 유지한다.
- rewrite_strategy:
  - voice profile과 도메인 관행에 맞는 대표 용어를 정하고 개념 차이는 보존한다.

### KOR-47 — 과잉 유보·완곡

- id: `KOR-47`
- name: 과잉 유보·완곡
- description: “어느 정도 가능할 수 있다고 볼 여지가 있다”처럼 qualifier가 겹쳐 주장 강도가 불필요하게 흐려진다.
- severity: Medium
- examples:
  - detected: “일부 경우에는 어느 정도 도움이 될 가능성이 있을 수 있습니다.”
  - revision: “일부 경우 도움이 될 수 있습니다.”
- false_positive_conditions:
  - 의학·법률·금융에서 각 qualifier가 서로 다른 범위와 불확실성을 나타내면 보존한다.
- rewrite_strategy:
  - 원문의 근거 수준에 필요한 최소 qualifier만 남기고 양태를 강화하지 않는다.

### KOR-48 — 확실성 과장

- id: `KOR-48`
- name: 확실성 과장
- description: “가능하다/시사한다/연관된다”를 “입증한다/보장한다/반드시 그렇다”로 강화하거나 절대 표현을 덧붙인다.
- severity: High
- examples:
  - detected: “이 상관관계는 치료가 효과적임을 확실히 입증합니다.”
  - revision: “이 결과는 치료 효과와의 연관성을 시사합니다.”
- false_positive_conditions:
  - 원문 source와 연구설계가 해당 강도의 결론을 명시적으로 지지하면 유지한다.
- rewrite_strategy:
  - 원문의 modality·evidence level로 되돌리고 절대어를 삭제한다.

## 적용 규칙

1. 한 표현의 등장만으로 수정하지 않는다.
2. quotation, citation title, proper noun, 법정 문구, 환자 직접 진술 내부는 pattern count에서 제외한다.
3. writing sample에서 반복적으로 확인된 특징은 false positive 가중치를 높인다.
4. KOR-15, KOR-29, KOR-44, KOR-48은 사실·귀속·인과를 바꿀 수 있으므로 style 문제가 아니라 integrity risk로도 검토한다.
5. 여러 pattern이 같은 문장을 가리키면 가장 근본적인 문제 하나를 먼저 고친 뒤 다시 판정한다.
6. audit에서는 실제 발견된 항목만 보고하고 전체 목록을 나열하지 않는다.
