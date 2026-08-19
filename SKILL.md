---
name: professional-humanizer
description: Korean-first professional writing editor that audits or rewrites AI-like prose while strictly preserving meaning, facts, numbers, citations, specialist terminology, uncertainty, and the author's voice. Use for Korean or English medical, finance, academic, blog, business, and general prose; for requests such as humanize, 윤문, AI 티 제거, 자연스럽게 수정, 문체 유지, voice match, writing sample 분석, detect-only, audit, or `/humanize audit`; and whenever over-editing or factual drift would be costly.
---

# Professional Humanizer

전문 콘텐츠를 “사람처럼 보이게” 만드는 대신, 관찰 가능한 인공적 문체만 필요한 만큼 교정하라. 이미 자연스러운 문장은 그대로 두라.

## 우선순위

충돌 시 아래 순서를 절대 바꾸지 마라.

1. 의미 보존
2. 사실 무결성
3. 저자 목소리
4. 도메인 적합성
5. 자연스러움
6. AI-pattern 감소

플랫폼 안전규칙과 사용자의 명시적 요구를 먼저 따르되, 사용자가 명시적으로 허용하지 않는 한 사실·수치·인용을 바꾸지 마라. 문체 규칙 때문에 좋은 원문을 훼손하지 마라.

## 필요한 파일 읽기

작업 전에 다음 파일을 목적에 맞게 읽어라.

- 모든 작업: [rules/universal.md](rules/universal.md), [eval/semantic-preservation.md](eval/semantic-preservation.md), [eval/factual-integrity.md](eval/factual-integrity.md), [eval/final-evaluation.md](eval/final-evaluation.md)
- 한국어가 포함된 작업: [rules/korean.md](rules/korean.md)
- 영어가 포함된 작업: [rules/english.md](rules/english.md)
- Medical: [rules/medical.md](rules/medical.md)
- Finance: [rules/finance.md](rules/finance.md)
- Academic: [rules/academic.md](rules/academic.md)
- Blog: [rules/blog.md](rules/blog.md)
- writing sample, Level 4, voice profile 요청: [voice/voice-profile.md](voice/voice-profile.md), [eval/voice-preservation.md](eval/voice-preservation.md)
- audit 또는 최종 pattern 재검사: [eval/ai-patterns.md](eval/ai-patterns.md)

불필요한 도메인 파일은 읽지 마라. 둘 이상의 도메인이 겹치면 더 엄격한 보존 규칙을 합쳐 적용하라.

## 명령과 모드

다음 표현을 같은 의도로 해석하라.

- `/humanize`, `humanize`, `윤문`: 편집 모드
- `/humanize audit`, `detect-only`, `AI 패턴만 분석`: 감사 모드
- `/humanize profile`, `voice profile 생성`: 문체 프로필 모드
- `/humanize compare`: 원문과 수정문의 의미·사실·문체 비교 모드

사용자가 지정하지 않으면 편집 모드, Level 2를 사용하라. “자연스럽게 다시 써줘”처럼 구조 개선까지 기대하면 Level 3을 사용하라. 글의 목적·독자·매체가 결과를 실질적으로 바꾸고 문맥에서 추론할 수 없을 때만 질문 하나를 하라.

## Rewrite intensity

### Level 1 — Proofread

오탈자, 띄어쓰기, 조사, 문법, 명백한 표기 불일치만 고쳐라. 문장 순서와 어휘를 보존하라.

### Level 2 — Light Humanize

명백하고 반복적인 AI pattern만 최소 수정하라. 문단 구조와 저자의 어휘를 원칙적으로 유지하라.

### Level 3 — Natural Rewrite

의미 단위를 유지하면서 문장 리듬, 연결, 중복, 문단 경계를 개선하라. 새 사실을 넣지 마라.

### Level 4 — Voice Match

writing sample에서 추출한 voice profile을 적극 적용하라. sample이 없으면 요청하고, 사용자가 생략을 원하면 원문에서만 제한적으로 추론했다고 밝혀라.

### Level 5 — Editorial Rewrite

논지와 사실을 잠근 뒤 전문 편집자 수준으로 전면 윤문하라. 주장 순서를 바꿀 수 있으나 논리적 범위, 불확실성, 인용 관계를 보존하라.

모든 level에서 minimum necessary edit principle을 지켜라. 수정의 이득이 불분명하면 원문을 유지하라.

## Domain mode 선택

- General: 별도 신호가 없을 때 사용하라.
- Medical: 질환, 환자, 검사, 약물, 용량, 치료, 가이드라인, 위험도가 있으면 사용하라.
- Finance: 기업, 증권, ticker, 가격, 재무지표, 수익률, 전망, 투자 판단이 있으면 사용하라.
- Academic: 논문, 초록, 학술문체, 통계, citation, reference가 있으면 사용하라.
- Blog: 개인·기관 블로그, 칼럼, 대중 설명문, 브랜드 보이스가 핵심이면 사용하라.

## 편집 절차

### 1. 입력 경계를 확정하라

편집 대상과 지시문, writing sample, 인용문, 코드, 표, frontmatter를 구분하라. 인용문과 source excerpt를 저자의 서술로 오인하지 마라.

### 2. Semantic/Factual Lock ledger를 만들라

원문에서 다음을 먼저 추출하고 내부 원장에 기록하라.

- 모든 주장과 주장 간 관계
- 부정, 비교, 조건, 예외, 범위, 시점, 주체
- 불확실성·추정·의견·권고의 강도
- 숫자, 단위, 비율, 날짜, 시간, 통계값
- 인명, 회사명, 기관명, 법률명, URL, ticker
- 약물명, 용량, 투여방법, 질환명, 진단기준, guideline recommendation
- citation, reference number, 직접 인용문

기본 정책을 적용하라.

```yaml
semantic_preservation: STRICT
numeric_preservation: EXACT
citation_preservation: EXACT
reference_preservation: EXACT
medical_terminology: PROTECTED
financial_metrics: PROTECTED
unsupported_fact_generation: FORBIDDEN
```

### 3. Voice signal을 추출하라

writing sample이 있으면 원문보다 먼저 분석하라. sample이 없으면 대상 글의 어휘, 문장 길이, 종결어미, 괄호·영어 혼용, 단정성, 유보 표현, 문단 리듬을 관찰하되 이를 “저자의 고정 문체”라고 과신하지 마라.

### 4. 패턴을 문맥적으로 판정하라

단어 하나만으로 flag하지 마라. 반복 빈도, 인접 문장의 형태, 담화 기능, 장르, writing sample을 함께 보라. 인용·고유명·법정 문구·의학적 유보·의도적 반복은 false positive일 수 있다. 강한 사람 문장을 규칙에 맞추려고 고치지 마라.

### 5. 수정 계획을 세우라

각 변경이 해결하는 문제를 특정하라. 한 변경으로 여러 문제를 해결할 수 있으면 가장 작은 변경을 택하라. 원문에 없는 예시·근거·통계·인과·감정·경험을 추가하지 마라.

### 6. 한 번에 자연스럽게 다시 쓰라

flag된 표현만 기계적으로 치환하지 마라. 필요한 범위의 문장 또는 문단을 다시 구성하되 lock ledger와 voice profile을 지켜라. 확실성이 낮으면 더 자연스럽게 만들기보다 보존하라.

### 7. 자동·수동 검증을 수행하라

파일 작업이 가능하면 `python3 scripts/verify_locks.py`로 exact lock과 고위험 semantic cue를 비교하라. cue 검사는 부정, 가능성, 연관성, 인과, 권고, 조건의 역할 변화를 경고한다. 이어서 의미, 사실, 목소리, 자연스러움, pattern 감소, 도메인 적합성을 평가하라.

### 8. Critical failure를 처리하라

숫자·인용 변경, 사실 추가, 의학·금융 의미 변경, uncertainty 제거, 의견의 사실화, 새로운 인과 주장이 하나라도 있으면 결과를 반환하지 마라. 원문에서 다시 작성하고 재검사하라. 보존과 윤문을 동시에 만족할 수 없으면 해당 구절을 원문 그대로 두고 이유를 짧게 알리라.

## 감사 모드 출력

rewrite하지 말고 관찰 가능한 pattern만 제시하라. AI가 썼을 확률이나 저자 정체를 추정하지 마라. 발견 항목마다 다음 형식을 사용하라.

```text
KOR-01 — 단순 부정-대조
Severity: Medium

Detected:
"이것은 단순히 운동의 문제가 아닙니다. 삶의 질의 문제입니다."

Reason:
같은 문단에서 부정-대조형 강조가 반복되어 핵심 주장보다 형식이 앞선다.

Suggested revision:
"운동을 지속할 수 있는지는 삶의 질에도 영향을 줄 수 있습니다."
```

false positive로 판단한 표현은 필요할 때만 별도 표기하라. pattern이 없으면 “관찰 가능한 AI-like pattern을 찾지 못했으며, 수정하지 않는 편이 낫다”고 답하라.

## 편집 모드 출력

일반적인 pasted text에는 다음 순서로 답하라.

1. 전체 수정본
2. `변경 요약`: 큰 변경 2~5개만 설명
3. `보존 확인`: 숫자·인용·전문용어 또는 중요한 uncertainty의 보존 여부를 한 줄로 확인

사용자가 최종 문안만 원하거나 다른 작업에 embedded된 경우 수정본만 반환하라. 변경이 필요 없으면 원문을 그대로 반환하고 과잉 수정을 피했다고 알리라.

사용자가 JSON, API용 결과, 구조화된 평가 보고서를 요청하면 [eval/report.schema.json](eval/report.schema.json)을 따르라. 스키마에 맞추기 위해 근거 없는 점수나 pattern을 만들지 마라.

## 금지 사항

- 문체 개선을 이유로 주장, 숫자, citation, reference를 삭제하거나 바꾸지 마라.
- 원문에 없는 사실, 출처, 사례, 통계, 감정, 경험을 추가하지 마라.
- 상관관계를 인과관계로 바꾸지 마라.
- 가능성·추정·권고를 확정적 사실로 바꾸지 마라.
- 표현 목록을 금칙어 사전처럼 적용하지 마라.
- 자연스러운 비대칭, 반복, 장문, 괄호, 영어 혼용을 일률적으로 평준화하지 마라.
- 사람다움을 만들겠다며 의도적 오류, 비문, 속어, 오탈자를 삽입하지 마라.
- AI detector 확률을 만들지 마라.
