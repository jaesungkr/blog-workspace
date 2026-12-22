---
title: "GPT-6.2 Sol vs GPT-6.1 Sol vs GPT-6.2 Astra - 코딩 성능·API 가격 비교"
slug: gpt-6-2-sol-comparison
date: 2026-11-18
category: "Log"
subcategory: "AI 모델 · 비교"
status: published
format: rich-post-v2
tags: [GPT-6.2 Sol, GPT-6.1 Sol, GPT-6.2 Astra, AI 모델 비교]
summary: "GPT-6.2 Sol, GPT-6.1 Sol, GPT-6.2 Astra의 코딩 성능과 API 가격 비교."
hero_image: assets/01-official-hero.jpg
published_url: "https://dop3n.tistory.com/entry/GPT-62-Sol-vs-GPT-61-Sol-vs-GPT-62-Astra-%EC%BD%94%EB%94%A9-%EC%84%B1%EB%8A%A5%C2%B7API-%EA%B0%80%EA%B2%A9-%EB%B9%84%EA%B5%90"
sources:
  - https://developers.openai.com/api/docs/changelog
  - https://openai.com/index/introducing-gpt-6-2-astra-sol/
  - https://openai.com/index/introducing-gpt-6-3-astra/
  - https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/
  - https://developers.openai.com/api/docs/models/gpt-6.2-sol
  - https://openai.com/index/introducing-gpt-6-1-sol/
  - https://developers.openai.com/api/docs/guides/latest-model
---

안녕하세요. dev.log입니다.

OpenAI가 한국 시간 2026년 11월 18일 GPT-6.2 Sol과 Astra를 공개했습니다. 새 Sol의 API 단가는 6.1 Sol과 같습니다. 가장 흥미로운 차이는 코딩에서 나왔습니다. 실제 저장소의 코드를 고치는 OpenAI 평가에서 새 Sol은 과제당 비용을 Astra의 약 5분의 1만 쓰고도 점수 차이가 0.5점 이내였습니다. [OpenAI 출시 기록](https://developers.openai.com/api/docs/changelog) · [공식 평가 결과](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

반대로 기존 코드를 읽고 질문에 답하는 독립 평가에서는 새 Sol이 전작보다 중요한 사실을 더 자주 빠뜨렸습니다. 같은 저장소를 맡기더라도 버그를 고칠 때와 그 버그의 영향을 설명하게 할 때는 살펴볼 점이 다릅니다. 자료 확인 기준은 2026년 11월 18일입니다.

**2026년 12월 22일 추가**

반복적인 버그 수정에는 API 단가가 낮은 GPT-6.2 Sol을, 여러 모듈을 함께 고칠 때는 [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)를 권합니다. GPT-6.3 Astra의 API 단가는 11월에 비교한 GPT-6.2 Astra와 같습니다. OpenAI는 새 Astra가 기존 프로젝트의 코딩 규칙을 더 잘 따르고, 테스트가 실행되지 않을 때 원인을 찾아 해결하는 능력도 나아졌다고 설명합니다.

[2026년 AI 모델 총정리](https://dop3n.tistory.com/entry/2026%EB%85%84-AI-%EB%AA%A8%EB%8D%B8-%EC%B4%9D%EC%A0%95%EB%A6%AC-GPT%C2%B7Claude%C2%B7Gemini-%EC%88%9C%EC%9C%84%EC%99%80-%EC%9E%91%EC%97%85%EB%B3%84-%EC%B6%94%EC%B2%9C)에서 작업에 맞는 모델을 고를 수 있습니다. [Opus 5.6 코딩 성능과 작업당 비용 비교](https://dop3n.tistory.com/entry/Claude-Opus-56-vs-Opus-55-%EC%BD%94%EB%94%A9-%EC%84%B1%EB%8A%A5%EA%B3%BC-%EC%9E%91%EC%97%85%EB%8B%B9-%EB%B9%84%EC%9A%A9-%EB%B9%84%EA%B5%90)에서는 Opus와 GPT-6.3 Astra의 추론 강도별 작업 비용을 확인할 수 있습니다.

![GPT-6.2 Astra와 Sol 공식 발표 화면](assets/01-official-hero.jpg)

GPT-6.2 Astra와 Sol 공식 발표 화면. 출처: OpenAI

### 전문 업무 평가, 같은 단가에서 전작보다 5.3점 상승

OpenAI는 일상적인 코딩과 에이전트 작업에 Sol을 권합니다. 에이전트 작업은 모델이 도구를 실행하고 그 결과를 다음 단계에 활용하는 방식입니다. 금융·데이터 과학 등의 실제 프로젝트를 바탕으로 여러 단계에 걸친 업무를 평가한 GDPval v2에서 GPT-6.2 Sol은 6.1 Sol보다 5.3점 높았습니다. [OpenAI 공식 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

![GPT-6.2 Sol의 역할을 설명하는 공식 소개](assets/02-sol-intro.jpg)

일상 업무용 모델로 소개된 GPT-6.2 Sol. 출처: OpenAI

이 수치만으로 한국어 문서가 얼마나 나아졌는지까지 알기는 어렵습니다. 자주 만드는 보고서가 있다면 두 버전에 같은 자료와 양식을 주고, 초안에서 누락된 항목과 완성까지 걸린 수정 횟수를 비교해 보세요.

### 코드 수정 비용은 새 Astra의 약 5분의 1

FrontierCode 2.0은 모델이 실제 저장소에 제출한 코드 변경이 유지관리자의 병합 기준을 충족하는지 평가합니다. OpenAI는 Sol과 Astra 모두 추론 강도를 가장 높은 `max`로 맞췄습니다. 추론 강도는 모델이 답을 만들 때 쓸 계산량을 조절하는 설정입니다. 이 조건에서 두 모델의 점수 차이는 0.5점 이내였고, 과제당 비용은 Sol이 Astra의 약 5분의 1이었습니다. [평가 결과와 조건](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

![FrontierCode 2.0 코딩 성능과 비용 비교](assets/03-frontiercode.jpg)

위쪽일수록 높은 점수, 왼쪽일수록 낮은 과제당 비용입니다. 출처: OpenAI

그래프의 가로축은 한 과제를 처리하는 데 실제로 든 평균 비용입니다. 같은 단가라도 답변이 길어지거나 도구를 여러 차례 쓰면 작업 비용이 달라집니다. 내 저장소에서 비교할 때도 같은 버그를 맡겨 테스트를 통과한 패치를 얻기까지 각각 얼마가 들었는지 보면 됩니다.

### 코드 질문에 답할 때는 6.1 Sol보다 잦아진 사실 누락

Artificial Analysis의 Coding Agent Index는 Codex 환경에서 추론 강도를 max로 설정했을 때, 6.2 Sol이 6.1 Sol보다 3점 낮았습니다. 하위 평가인 SWE-Atlas-QnA-AA에서 14점 하락한 영향이 컸으며, 평가팀은 새 Sol이 답변의 핵심 사실을 더 자주 빠뜨렸다고 설명했습니다. [Artificial Analysis의 11월 17일 분석](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/)

두 평가에서 모델이 제출하는 결과물부터 다릅니다. FrontierCode에서는 고친 코드를 검토하고, SWE-Atlas-QnA-AA에서는 코드에 관한 답변을 채점합니다. 예를 들어 함수 하나를 수정해 달라고 했다면 테스트로 결과를 확인할 수 있습니다. 그 함수가 어디에 영향을 미치는지 물었다면 답변에서 빠진 호출 경로가 있는지도 살펴야 합니다.

### 일상 과제에서는 이전 GPT-6 Astra보다 높은 점수

LifeVal은 개인의 상황과 조건에 맞춰 일상 과제를 해결하는 능력을 평가합니다. 여기서 비교 대상은 이전 세대인 GPT-6 Astra입니다. GPT-6.2 Sol은 이 모델보다 높은 점수를 기록했고, 과제당 비용은 약 7분의 1이었습니다. [공식 LifeVal 비교](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

![LifeVal 일상 과제 성능과 비용 그래프](assets/04-lifeval.jpg)

LifeVal에서 모델별 점수와 과제당 비용을 비교한 그래프입니다. 출처: OpenAI

여행 일정이라면 이동 시간과 예산, 동행인의 취향이 동시에 조건이 됩니다. 일정을 받아 볼 때는 각 조건을 어디에 반영했는지, 제안한 장소의 운영 시간은 여전히 맞는지 확인해 보세요.

### API 단가는 그대로, Astra의 4분의 1

아래는 Standard 처리 방식에서 입력이 27만 2천 토큰 이하인 요청의 100만 토큰당 미국 달러 가격입니다. [Sol 모델 요금](https://developers.openai.com/api/docs/models/gpt-6.2-sol) · [Astra 발표 요금](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

| 모델 | 입력 | 캐시된 입력 | 출력 |
| --- | --- | --- | --- |
| GPT-6.1 Sol | $2 | $0.10 | $10 |
| GPT-6.2 Sol | $2 | $0.10 | $10 |
| GPT-6.2 Astra | $8 | $0.40 | $40 |

6.1 Sol의 단가는 [이전 공식 발표](https://openai.com/index/introducing-gpt-6-1-sol/) 기준입니다.

캐시 없이 입력 10만 토큰과 출력 1만 토큰을 쓴 요청으로 계산해 보면, Sol은 입력 $0.20에 출력 $0.10을 더해 $0.30입니다. 같은 요청에서 Astra는 $0.80과 $0.40을 더해 $1.20입니다. 별도 도구 호출과 재시도 비용은 제외했습니다.

긴 요청과 속도 옵션에는 다른 요금이 적용됩니다. Sol은 입력 27만 2천 토큰을 넘으면 전체 요청의 입력·캐시 요금이 2배, 출력 요금이 1.5배가 됩니다. Fast는 같은 문맥 길이의 Standard 대비 2배입니다. Ultrafast는 미국 태평양 시간 기준 2027년 2월 28일까지 3배, 3월 1일부터 6배로 안내돼 있습니다. 캐시 읽기와 별도로 캐시 쓰기 요금도 있으므로, 반복 호출 서비스를 만들 때는 [세부 과금 조건](https://developers.openai.com/api/docs/models/gpt-6.2-sol)을 함께 봐야 합니다.

### ChatGPT Work와 Codex에서 쓸 수 있는 요금제

공식 발표 기준 Plus·Pro·Enterprise·Edu 사용자는 ChatGPT Work와 Codex에서 두 모델을 이용할 수 있습니다. Pro 200에는 Sol의 Ultrafast가, Pro 500에는 두 모델의 Ultrafast가 제공됩니다. 조직 사용자는 관리자 설정도 확인해야 합니다. [이용 조건](https://openai.com/index/introducing-gpt-6-2-astra-sol/)

![GPT-6.2 모델의 가격과 이용 안내](assets/05-availability.jpg)

출시 시점의 요금제별 이용 안내. 출처: OpenAI

직접 연동할 때 모델 이름은 `gpt-6.2-sol`입니다. 텍스트와 이미지를 입력하고 텍스트를 출력하며, 전체 문맥 창은 105만 토큰, 최대 입력은 92만 2천 토큰, 최대 출력은 12만 8천 토큰입니다. [공식 모델 사양](https://developers.openai.com/api/docs/models/gpt-6.2-sol)

### API 이전: 추론 강도와 도구 호출 방식

공식 이전 지침은 새 연동의 추론 강도를 `medium`에서 시작하고, 기존 `none`·`minimal`은 `low`로 바꾸도록 안내합니다. 두 모델 모두 Chat Completions를 지원합니다. 도구 호출에는 Responses API를 사용해야 합니다. `temperature`·`top_p` 등 지원하지 않는 매개변수도 제거해야 합니다. [GPT-6.2 이전 지침](https://developers.openai.com/api/docs/guides/latest-model)

여러 차례 이어지는 작업에서는 대화 기록을 다루는 방식도 살펴보세요. 앞부분의 지침이나 기록을 수정하면 이전 추론 항목이 제외될 수 있습니다. 모델이 앞서 한 일을 다시 계산하면 결과와 사용량도 달라질 수 있으므로, 기록을 유지하고 새 지시를 뒤에 덧붙이는 편이 좋습니다. [추론 유지와 이전 주의사항](https://developers.openai.com/api/docs/guides/latest-model)

### 내 저장소에서는 어떤 모델부터 시험할까?

반복하는 버그 수정에는 6.2 Sol부터 써 보겠습니다. 기본 단가가 전작과 같고, 코드 변경 평가에서는 새 Astra에 가까운 점수를 냈기 때문입니다. 기존 코드에 관한 질문이 많다면 6.1 Sol도 비교에 남겨 두세요. 여러 모듈에 걸친 설계처럼 난도가 높은 작업에는 OpenAI가 권하는 Astra까지 같은 조건으로 비교할 만합니다. [모델 선택 안내](https://developers.openai.com/api/docs/changelog)

| 맡기는 일 | 비교해 볼 기준 |
| --- | --- |
| 작은 버그 수정 | 기존 동작 보존, 필요한 테스트 통과 여부 |
| 문서 초안·자료 정리 | 원문 누락, 요구한 형식, 수정 횟수 |
| 반복 자동화 | 성공률과 실패 후 재시도까지 포함한 비용 |
| 복잡한 설계·장기 작업 | Sol과 Astra가 같은 조건에서 완성한 결과의 차이 |

비교할 때는 이미 해결한 이슈 한 건이 좋은 출발점입니다. 두 모델에 같은 이슈 설명과 테스트를 주면, 기존 동작을 보존한 패치를 얻기까지 각각 몇 번 고쳤고 얼마를 썼는지 확인할 수 있습니다.

### 참고 자료

- [OpenAI: GPT-6.2 Astra·Sol 공식 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/)
- [OpenAI API: GPT-6.2 Sol 사양과 요금](https://developers.openai.com/api/docs/models/gpt-6.2-sol)
- [OpenAI API: GPT-6.2 사용 및 이전 지침](https://developers.openai.com/api/docs/guides/latest-model)
- [OpenAI API: 출시 기록](https://developers.openai.com/api/docs/changelog)
- [OpenAI: GPT-6.1 Sol 공식 발표](https://openai.com/index/introducing-gpt-6-1-sol/)
- [Artificial Analysis: GPT-6.2 종합·코딩 평가 분석](https://artificialanalysis.ai/articles/openai-has-the-2-model-in-the-intelligence-index-with-the-release-of-gpt-6-2-astra-and-gpt-6-2-sol/)
