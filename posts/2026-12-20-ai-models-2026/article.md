---
title: "2026년 AI 모델 총정리, GPT·Claude·Gemini 순위와 작업별 추천"
slug: ai-models-2026
date: 2026-12-20
category: "Log"
subcategory: "AI 모델 · 비교"
status: published
tags: [AI 모델 비교, AI 아레나, GPT-6.3 Astra, Claude Fable 5.2, Gemini 4 Carbon, Gemini Helium]
summary: "2026년에 나온 GPT·Claude·Gemini 주요 모델 8개를 AI 아레나와 외부 평가 점수로 비교하고, 작업별로 먼저 쓸 모델을 정리했습니다."
hero_image: assets/ai-models-2026-hero-v3.png
published_url: "https://dop3n.tistory.com/entry/2026%EB%85%84-AI-%EB%AA%A8%EB%8D%B8-%EC%B4%9D%EC%A0%95%EB%A6%AC-GPT%C2%B7Claude%C2%B7Gemini-%EC%88%9C%EC%9C%84%EC%99%80-%EC%9E%91%EC%97%85%EB%B3%84-%EC%B6%94%EC%B2%9C"
sources:
  - https://arena.ai/leaderboard
  - https://artificialanalysis.ai/leaderboards/models
  - https://openai.com/index/introducing-gpt-6-3-astra/
  - https://www.anthropic.com/claude-fable-and-mythos-5-2
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
---

2026년에 나온 GPT·Claude·Gemini 주요 모델 8개를 12월 20일에 확인한 AI 아레나 순위와 외부 평가 점수로 비교하고, 작업별 추천을 정리했습니다.

1위는 평가마다 달랐습니다. 일반 대화와 웹 개발에서는 GPT-6.3 Astra가, 여러 단계를 맡기는 에이전트 작업에서는 Claude Fable 5.2가 앞섰습니다. 틀린 답을 가장 적게 낸 모델은 Gemini 4 Carbon이었습니다. 그래서 맡길 일에 가까운 평가를 기준으로 모델을 골랐습니다.

세 회사가 지금 제공하는 범용 모델 가운데 최상위 모델과 일상용 모델을 함께 넣었고, 메타나 xAI 등 다른 회사 모델은 뺐습니다.

글 마지막에는 제가 평소 코딩과 글쓰기에 직접 써 보고 고른 모델 세 가지도 소개합니다.

### 작업별로 먼저 쓸 모델

**2026년 12월 22일 추가**

[앤트로픽은 12월 21일](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 무료 Claude 앱의 기본 모델을 Sonnet 5.6으로 바꿨습니다. 메일 초안을 쓰거나 회의록을 요약할 때는 [무료 Sonnet 5.6](https://dop3n.tistory.com/204)으로 시작하는 게 좋습니다.

Claude Pro를 쓰고 있다면 여러 파일을 살펴보며 오류의 원인을 찾을 때 [Opus 5.6](https://dop3n.tistory.com/205)을 먼저 써 볼 만합니다. [Opus 5.6은 Pro 구독료에 포함되지만](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6) Fable 5.2는 사용 크레딧을 따로 사야 합니다.

아래 표는 Sonnet 5.6과 Opus 5.6이 나오기 전인 **12월 20일 기준의 작업별 추천**입니다.

| 맡길 일 | 먼저 쓸 모델 | 고른 근거 |
|---|---|---|
| 무료로 메일 초안·요약 | Gemini 앱 또는 Claude Sonnet 5.5 | 둘 다 무료로 쓸 수 있습니다. 아레나 일반 대화 점수는 Gemini Helium 1,496점, Sonnet 1,473점입니다. |
| 유료 앱으로 일반 대화·글쓰기 | GPT-6.3 Astra | 아레나 일반 대화 1위입니다. |
| 웹페이지·화면 제작 | GPT-6.3 Astra | 아레나 웹 개발에서 2위를 123점 앞섭니다. |
| 여러 파일에 걸친 코드 수정 | Claude Fable 5.2, 비용이 부담되면 GPT-6.3 Astra | 아레나 코딩 작업에서 각각 1,492점과 1,428점입니다. 작업당 비용은 22.70달러와 8.23달러였습니다. |
| 긴 PDF 보고서 검토 | GPT-6.3 Astra | 8개 모델 가운데 PDF 평가 통과율이 47.6%로 가장 높습니다. |
| 모르는 내용을 묻는 조사 | Gemini 4 Carbon 또는 Neon | 지식 평가에서 오답이 전체 문항의 5~6%로 가장 적습니다. |
| 문의 분류 같은 대량 자동화 | GPT-6.2 Sol 또는 Gemini Helium | 종합 점수는 54점과 55점으로 비슷하고 작업당 비용은 1.14달러와 3.80달러입니다. |

Gemini 앱의 무료 버전은 [질문에 따라 모델을 자동으로 고르므로](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) Helium이 아닌 모델이 답할 수도 있습니다.

PDF 검토는 추천한 모델도 절반 넘게 실패했습니다. [이 평가](https://artificialanalysis.ai/evaluations/gdp-pdf)는 긴 업무용 PDF로 과제를 내고, 채점 기준을 전부 충족해야 통과로 칩니다. 8개 모델의 통과율은 37.4~47.6%였고, 비교 대상 밖에서는 Kimi K3.1 Pro가 50.6%로 1위였습니다. 계약서나 보고서를 맡겼다면 답에 나온 수치를 원문 쪽수와 대조해야 합니다.

### AI 아레나 순위, 분야마다 다른 1위

[AI 아레나](https://arena.ai/leaderboard/methodology)는 이용자가 직접 써 본 결과로 순위를 매기는 사이트입니다. 일반 대화와 웹 개발에서는 이름을 가린 두 모델의 결과를 나란히 보여 주고 더 나은 쪽에 투표하게 합니다. 에이전트 분야에서는 이용자의 작업을 무작위로 고른 모델에 맡긴 뒤 작업 완료 여부, 칭찬과 불만, 도구 사용 같은 신호 9개로 점수를 냅니다.

![AI 아레나의 일반 대화, 웹 개발, 에이전트 작업 점수를 8개 모델별로 비교한 그래프](assets/arena-scores-20261220.png)

모델 이름 옆의 Max, xHigh, High는 답을 내기 전에 얼마나 오래 추론하게 했는지를 나타냅니다.

[웹 개발](https://arena.ai/leaderboard/code/webdev)에서는 GPT-6.3 Astra가 1,942점으로 뚜렷하게 앞섭니다. 2위 Opus 5.5와 3위 Fable 5.2는 1점 차이이고 오차 범위도 겹쳐 사실상 같은 자리입니다. 5위 Sonnet부터 10위 Sol까지도 마찬가지입니다.

[일반 대화](https://arena.ai/leaderboard/chat/text)는 이용자가 어떤 답을 더 마음에 들어 했는지 보여 줍니다. GPT-6.2 Sol은 여기서 65위지만 뒤에 나올 종합 평가에서는 54점으로 Opus 5.5와 1점 차이입니다. 글의 말투와 구성이 중요하면 일반 대화 순위를, 정해진 작업을 끝내는 능력이 중요하면 종합 평가를 먼저 보면 됩니다.

[에이전트 작업](https://arena.ai/leaderboard/agent)의 최고점은 Fable 5.2이지만 시간과 비용도 가장 많이 들었습니다. 작업당 중앙값이 25분, 11.01달러입니다. 2위 GPT-6.3 Astra는 10.7분, 4.03달러였습니다.

### 한국어 순위는 아직 참고만

아레나에는 [한국어 대화만 모은 순위](https://arena.ai/leaderboard/chat/text/korean)도 있습니다. 12월 18일 집계에서는 Gemini 4 Argon이 1,516점으로 1위, Claude Opus 5.5가 1,500점으로 2위입니다.

다만 두 모델의 오차 범위는 각각 ±29점과 ±35점입니다. 오차를 반영하면 Opus 5.5는 1위일 수도, 33위일 수도 있습니다. 1위인 Argon은 12월 15일부터 API 요청을 [Carbon이 대신 처리](https://ai.google.dev/gemini-api/docs/models)하고 있어, 개발자가 새 프로젝트에서 고를 수도 없습니다.

GPT-6.3 Astra, Claude Fable 5.2, Gemini 4 Carbon과 Neon, Gemini Helium은 이 순위에 아직 없습니다. 지금 자료로는 최신 모델 중 어느 쪽이 한국어를 가장 잘하는지 판단할 수 없습니다.

### 종합 점수 1점 차이, 비용은 4배

Artificial Analysis는 업무 문서, 코딩, 과학, 지식 등 [평가 9종](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1)을 직접 돌려 종합 점수를 냅니다. 같은 작업에 든 비용도 함께 공개합니다.

![Artificial Analysis 종합 점수와 작업당 평가 비용을 8개 모델별로 나타낸 그래프](assets/aa-score-cost-20261220.png)

Fable 5.2는 62점, GPT-6.3 Astra는 61점입니다. 작업당 비용은 32.63달러와 8.06달러로 약 4배 차이가 납니다. Gemini 4 Neon은 7.52달러에 59점, GPT-6.2 Sol은 1.14달러에 54점을 받았습니다. Claude 세 모델의 점수에는 안전장치가 막은 요청을 다른 모델로 넘기는 기본 설정이 적용돼 있습니다.

이 비용은 개발자가 프로그램에서 모델을 불러 쓰는 방식인 API 요금으로 계산한 값입니다. 월정액 앱에서 메일 한 통을 쓸 때 드는 돈과는 다릅니다. 같은 일을 수백 번 반복하는 자동화라면 이 차이가 그대로 청구서에 나타납니다.

점수는 대부분 추론을 가장 오래 시킨 설정에서 나왔습니다. 설정을 낮추면 점수와 함께 비용과 시간도 줄어듭니다. 아레나 에이전트 작업에서 GPT-6.3 Astra를 Max에서 Medium으로 내리면 점수는 1,396점에서 1,313점으로 떨어집니다. 대신 작업당 비용은 4.03달러에서 0.77달러로, 시간은 10.7분에서 2.1분으로 줄었습니다.

### 모를 때 틀린 답을 덜 내는 Gemini

AI가 모르는 내용을 사실처럼 지어내는 현상을 환각이라고 합니다. [AA-Omniscience](https://artificialanalysis.ai/evaluations/omniscience)는 지식 문항 3,000개로 정답률과 함께, 모를 때 틀린 답을 내는지 모른다고 하는지를 확인합니다.

![지식 문항 3,000개에 대한 8개 모델의 정답, 모른다고 하거나 일부만 답한 비율, 오답 비율 그래프](assets/answer-breakdown-20261220.png)

가장 많이 맞힌 모델은 Fable 5.2로 정답률이 79%입니다. Gemini 4 Carbon은 58%만 맞혔지만 오답은 5%에 그쳤습니다. 나머지 37%는 모른다고 하거나 일부만 답했습니다. GPT-6.3 Astra는 65%를 맞히고 22%를 틀렸습니다.

틀린 답이 섞이면 곤란한 조사에는 Carbon이나 Neon이 맞고, 답을 하나라도 더 얻은 뒤 직접 검증할 수 있다면 Fable 5.2가 유리합니다.

### OpenAI 발표표로 본 코딩과 과학 연구

모델을 만든 회사도 점수를 발표합니다. 아래는 OpenAI가 [GPT-6.3 Astra를 공개하며](https://openai.com/index/introducing-gpt-6-3-astra/) 실은 비교표의 일부입니다.

| 평가 | GPT-6.3 Astra | Claude Fable 5.2 | Claude Opus 5.5 | Gemini 4 Neon |
|---|---:|---:|---:|---:|
| Terminal-Bench 4.1 (터미널 작업) | 67.3% | 65.8% | 65.8% | 61.2% |
| FrontierCode-AA 2.0 (어려운 코딩) | 48.4% | 48.8% | 46.9% | 44.4% |
| Terminal-Bench-Science 0.1 (과학 연구) | 78.9% | 74.6% | 63.3% | 70.5% |

코딩 두 항목에서 Astra와 Fable의 차이는 1.5%포인트 이내입니다. 과학 연구에서는 Astra가 4.3%포인트 앞섭니다. 비교할 항목을 OpenAI가 골랐다는 점은 감안해야 합니다.

### 회의 녹화본은 화면과 말을 함께 확인

회의에서 발표자가 화면의 숫자를 가리키며 “이걸로 바꾸죠”라고 했다면, 받아쓴 글만으로는 어떤 값인지 알기 어렵습니다. 이럴 때는 영상을 읽는 모델에 녹화본을 맡기고 이렇게 요청할 수 있습니다.

> 수정하기로 한 금액과 그 말이 나온 시각을 함께 적어 주세요. 확정하지 않고 제안만 나온 금액은 따로 모아 주세요.

시각을 함께 받으면 그 장면으로 이동해 화면의 금액과 바로 대조할 수 있습니다.

OpenAI API에서는 GPT-6.3 Astra만 [영상 분석 도구](https://developers.openai.com/api/docs/guides/tools-video-understanding)를 지원합니다. Gemini 4 Carbon과 Neon, Gemini Helium은 [API에서 영상 입력](https://ai.google.dev/gemini-api/docs/models)을 받습니다. 앞에서 본 평가에는 영상 이해만 따로 잰 점수가 없어 두 회사의 우열은 가리지 않았습니다.

### 한국에서 쓰는 요금제와 API 가격

같은 회사 앱이라도 요금제에 따라 고를 수 있는 모델이 다릅니다. [ChatGPT](https://chatgpt.com/ko-KR/pricing/)와 [구글](https://one.google.com/intl/ko_kr/about/google-ai-plans/)은 한국 페이지의 원화 가격, [Claude](https://claude.com/pricing)는 공식 페이지의 달러 가격을 월 결제 기준으로 적었습니다.

| 앱 | 무료 | 기본 유료 요금제 | 상위 요금제 |
|---|---|---|---|
| ChatGPT | GPT-6 텍스트 채팅 | Plus 29,000원: GPT-6.3 Astra, GPT-6.2 Sol | Pro 159,000원부터: 사용량 확대 |
| Claude | Sonnet 5.6 | Pro 20달러: Opus 5.6 추가 | Max 100달러, Ultra 200달러: Fable 5.2를 주간 한도의 50%까지 |
| Gemini | 자동 선택(Helium 포함) | AI Pro 29,000원: Gemini 4 Neon | AI Ultra 119,000원부터: Gemini 4 Carbon |

Claude Pro에서도 Fable 5.2를 쓸 수 있지만 [구독료와 별도로 사용 크레딧](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)을 사야 합니다. 구글에는 월 7,500원인 AI Plus도 있으며 Helium이 포함됩니다.

12월 20일에 비교한 8개 모델의 API 가격을 100만 토큰당 달러로 표시했습니다. 토큰은 AI가 글을 나눠 처리하는 단위입니다.

| 모델 | 발표일 | 입력 | 출력 |
|---|---|---:|---:|
| [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | 12월 11일 | 8달러 | 40달러 |
| [GPT-6.2 Sol](https://developers.openai.com/api/docs/models/gpt-6.2-sol) | 11월 17일 | 2달러 | 10달러 |
| [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 11월 9일 | 8달러 | 40달러 |
| [Claude Opus 5.5](https://www.anthropic.com/news/claude-opus-5-5) | 9월 22일 | 4달러 | 20달러 |
| [Claude Sonnet 5.5](https://www.anthropic.com/news/claude-sonnet-5-5) | 9월 28일 | 2달러 | 10달러 |
| [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) | 10월 28일 | 4달러 | 20달러 |
| [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 11월 18일 | 3달러 | 15달러 |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 12월 18일 | 1.50달러 | 7.50달러 |

토큰 단가만으로는 실제 비용을 알 수 없습니다. GPT-6.3 Astra와 Fable 5.2는 단가가 같지만 앞의 종합 평가에서 작업당 비용은 4배 차이였습니다. 또 GPT-6.3 Astra와 GPT-6.2 Sol은 입력이 27만 2천 토큰을 넘으면 요청 전체에 입력 2배, 출력 1.5배 단가를 적용합니다.

Carbon은 처음에 일부 보안 기관에만 제공됐고, [11월 10일](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/)부터 유료 개발자와 AI Ultra 구독자가 쓸 수 있게 됐습니다.

### 자료를 밖으로 보낼 수 없다면 Gemma 4

회의 자료를 외부 서비스에 올릴 수 없는 환경이라면 모델 파일을 내려받아 내 컴퓨터에서 실행하는 방법이 있습니다. 구글의 [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)는 휴대기기용 E2B부터 31B까지 여러 크기로 나왔고, 상업적으로도 쓸 수 있는 아파치 2.0 라이선스입니다.

대신 성능은 낮아집니다. 아레나 웹 개발에서 Gemma 4 31B는 1,371점으로, Gemini Helium과 GPT-6.2 Sol의 1,755점에 크게 못 미칩니다. 회의 녹음까지 다룬다면 음성을 글로 바꾸는 프로그램도 기기 안에서 처리하는지 확인해야 합니다.

### 제가 추천하는 2026년 AI 모델 TOP 3

저는 ChatGPT와 Claude를 둘 다 씁니다. 평소 코딩과 글쓰기에 써 본 모델 가운데 비용 대비 만족도가 높았던 세 가지를 12월 20일에 꼽았습니다.

| 순위 | 모델 | 제 평가 | AA 종합 점수 |
|---|---|---|---|
| 1위 | Claude Opus 5.5 | 코딩과 글쓰기 모두 원하는 결과가 잘 나와 가격 대비 가장 만족스러웠습니다. | 55점 |
| 2위 | GPT-6.3 Astra | 성능은 뛰어나지만 제가 주로 하는 작업에서는 Opus의 가성비가 더 매력적이었습니다. | 61점 |
| 3위 | Claude Fable 5.2 | 성능만 보면 가장 뛰어나다고 느꼈습니다. 평소엔 Opus나 Astra와 결과가 비슷해 추가 비용을 들일 만한 복잡한 작업에만 씁니다. | 62점 |

[Artificial Analysis(AA)가 12월 18일 발표한 종합 지수 v5.1](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1)은 코딩, 문서 분석, 업무 자동화, 지식·과학 추론 등 9개 평가를 합친 결과입니다. 세 모델 모두 추론 설정은 Max입니다. Opus와 Fable에는 [기본 대체 설정(Default Fallback)](https://artificialanalysis.ai/leaderboards/models)도 적용됐습니다.

제가 순위를 매길 때 고려한 블로그 글의 완성도와 가성비는 이 지수에서 따로 평가하지 않습니다.

### 참고 자료

- AI 아레나: [일반 대화](https://arena.ai/leaderboard/chat/text) · [한국어](https://arena.ai/leaderboard/chat/text/korean) · [웹 개발](https://arena.ai/leaderboard/code/webdev) · [에이전트](https://arena.ai/leaderboard/agent) · [전체 순위](https://arena.ai/leaderboard/all) · [평가 방식](https://arena.ai/leaderboard/methodology)
- Artificial Analysis: [모델별 점수와 비용](https://artificialanalysis.ai/leaderboards/models) · [종합 평가 v5.1 설명](https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v5-1) · [지식·환각 평가](https://artificialanalysis.ai/evaluations/omniscience) · [PDF 평가](https://artificialanalysis.ai/evaluations/gdp-pdf)
- OpenAI: [GPT-6.3 Astra 발표](https://openai.com/index/introducing-gpt-6-3-astra/) · [GPT-6.2 발표](https://openai.com/index/introducing-gpt-6-2-astra-sol/) · [ChatGPT 요금](https://chatgpt.com/ko-KR/pricing/)
- 앤트로픽: [Claude Fable 5.2 발표](https://www.anthropic.com/claude-fable-and-mythos-5-2) · [Claude 요금](https://claude.com/pricing) · [Fable 요금제 안내](https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan)
- 구글: [Gemini API 모델](https://ai.google.dev/gemini-api/docs/models) · [Gemini Helium 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [Google AI 요금제](https://one.google.com/intl/ko_kr/about/google-ai-plans/) · [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
