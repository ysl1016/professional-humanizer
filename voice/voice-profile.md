# Voice profile

## 목차

1. 자료 우선순위
2. 추출 절차
3. 프로필 schema
4. 충돌 처리
5. 적용 강도
6. 금지 사항

## 1. 자료 우선순위

다음 순서로 voice evidence를 사용한다.

1. 사용자가 명시한 문체 요구
2. 사용자가 자신의 글이라고 밝힌 writing sample
3. 같은 프로젝트의 승인된 이전 글
4. 현재 편집 대상에서 관찰되는 문체
5. 일반적인 장르 관행

인용문, 타인의 글, AI 초안, 번역문을 저자의 sample로 사용하지 않는다. sample이 짧으면 확신도를 낮추고 과도하게 모방하지 않는다.

## 2. 추출 절차

sample을 먼저 끝까지 읽고 다음을 정량·정성적으로 기록한다.

- 문장 길이의 중앙값·범위와 짧은/긴 문장의 배치
- 문단 길이와 한 문단의 주장 수
- 어휘 난이도와 반복을 허용하는 정도
- 전문용어 빈도와 쉬운 풀이 방식
- 영어 terminology·약어 혼용 방식
- 괄호, colon, semicolon, dash, 쉼표, 따옴표 사용
- heading, bullet, numbering, bold 사용
- 1인칭·2인칭 사용과 독자 호명
- rhetorical question, fragment, aside, self-correction 사용
- assertiveness와 uncertainty 표현
- 한국어 종결어미와 높임 수준
- transition, introduction, conclusion 방식
- 유머, 비유, 감정, 비판의 강도

한두 번 나온 특징은 습관으로 단정하지 않는다. 최소 3회 반복되거나 sample 전체에 일관된 특징을 핵심 신호로 둔다.

## 3. 프로필 schema

다음 형식으로 내부 프로필을 만들거나, profile 요청 시 사용자에게 반환한다.

```yaml
voice_profile:
  source:
    sample_count: 2
    approximate_words: 850
    confidence: high
  language:
    primary: ko
    english_mix: moderate
    abbreviation_style: "영문명(약어) 첫 1회, 이후 약어"
  tone:
    register: professional
    warmth: low-moderate
    assertiveness: high
    uncertainty: calibrated
  rhythm:
    sentence_length: medium-long
    sentence_variance: high
    paragraph_length: medium
    fragments: rare
  diction:
    vocabulary_complexity: high
    technical_terms: preserve
    concrete_detail: high
    intensifiers: low
  mechanics:
    parenthetical_explanation: moderate
    colon_semicolon: selective
    dash_usage: rare
    heading_usage: selective
    bullet_usage: selective
  stance:
    first_person: occasional
    rhetorical_questions: rare
    hedging: evidence-linked
  openings:
    style: point-first
  transitions:
    style: implicit-or-short
  conclusions:
    recap: minimal
    preferred_ending: judgment-or-action
  preserve_examples:
    - "sample에서 실제로 확인된 짧은 문구"
  avoid_for_this_voice:
    - "sample과 충돌하는 습관"
```

`preserve_examples`에는 긴 문장을 복제하지 말고 문장 리듬을 보여주는 짧은 구절만 둔다.

## 4. 충돌 처리

voice와 일반 humanizer 규칙이 충돌하면 voice를 우선한다. 단, 다음은 voice로 정당화할 수 없다.

- 사실·숫자·인용 변경
- 모호성을 제거하며 의미를 임의 확정
- 차별·기만 등 플랫폼 안전 위반
- 사용자가 명시적으로 제거해 달라고 한 습관

sample이 em dash, 괄호, 반복, 장문, 영어 혼용을 자주 사용하면 그 빈도와 기능을 대체로 유지한다. 특정 pattern이 sample에도 있지만 현재 글에서 정보 전달을 방해하면 완전히 제거하지 말고 빈도만 낮춘다.

## 5. 적용 강도

- Level 1: voice를 훼손하지 않는 방어 장치로만 사용한다.
- Level 2: 기존 voice signal을 보존하고 새로운 voice feature를 추가하지 않는다.
- Level 3: 원문의 voice 범위 안에서 리듬과 연결을 개선한다.
- Level 4: profile의 반복적 특징을 적극 재현한다.
- Level 5: profile을 편집 판단의 기준으로 사용하되 문장을 그대로 모사하지 않는다.

## 6. 금지 사항

- sample에 없는 개인 경험, 감정, 유머, 비속어를 넣지 않는다.
- 인간적으로 보이기 위해 오탈자나 불규칙성을 인위적으로 추가하지 않는다.
- 저자의 희귀 표현을 모든 문단에 반복해 caricature로 만들지 않는다.
- sample의 주제별 어휘를 일반적인 문체 특징으로 오인하지 않는다.
- 짧은 sample만으로 높은 confidence를 부여하지 않는다.
