---
title: "Claude Opus 5.6 vs Opus 5.5, 코딩 성능과 작업당 비용 비교"
slug: claude-opus-5-6
date: 2026-12-22
category: "Log"
subcategory: "AI 모델 · 비교"
status: published
format: rich-post-v2
tags: [Claude Opus 5.6, Claude Opus 5.5, Claude Fable 5.2, GPT-6.3 Astra, AI 모델 비교, Claude Code, 클로드]
summary: "Claude Opus 5.6을 Opus 5.5, Fable 5.2, GPT-6.3 Astra와 추론 강도별 코딩 점수·작업당 비용·작업별 성능으로 비교하고, 어떤 설정으로 쓰면 좋은지 정리했습니다."
hero_image: assets/01-opus-5-6.png
published_url: "https://dop3n.tistory.com/entry/Claude-Opus-56-vs-Opus-55-%EC%BD%94%EB%94%A9-%EC%84%B1%EB%8A%A5%EA%B3%BC-%EC%9E%91%EC%97%85%EB%8B%B9-%EB%B9%84%EC%9A%A9-%EB%B9%84%EA%B5%90"
sources:
  - https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
  - https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6
  - https://github.com/anthropics/claude-code/releases/tag/v2.1.354
  - https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
  - https://claude.com/pricing
  - https://artificialanalysis.ai/models/comparisons
  - https://artificialanalysis.ai/models/claude-opus-5-6
  - https://artificialanalysis.ai/models/claude-opus-5-5
  - https://artificialanalysis.ai/models/gpt-6-3-astra
  - https://artificialanalysis.ai/providers/anthropic
  - https://artificialanalysis.ai/evaluations/frontiercode-2-0
  - https://artificialanalysis.ai/methodology/intelligence-benchmarking
  - https://cognition.com/blog/frontier-code-2.0
---

Claude Opus 5.6은 앤트로픽이 2026년 12월 21일 공개한 AI 모델입니다. Opus 5.5와 API 단가는 같습니다. [앤트로픽의 코딩 평가](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)에서 두 모델을 모두 Medium으로 설정했을 때 점수는 31.4%에서 56.0%로 올랐습니다. 한 번 시도하는 데 든 비용은 1.70달러에서 1.35달러로 약 21% 줄었습니다.

{{media:opus-launch}}

**Opus 5.5를 쓰고 있었다면 5.6으로 바꾸고, 추론 강도는 기본값인 Medium으로 두는 것을 추천합니다.** 추론 강도는 AI가 답하기 전에 얼마나 깊이 생각할지 정하는 설정입니다. Opus 5.6은 이 평가에서 가장 높은 강도인 Max로 올려도 Medium과 점수가 같았습니다.

아래 표의 비용은 독립 평가 기관 Artificial Analysis(AA)가 코딩을 포함한 아홉 가지 평가에서 계산한 과제당 평균입니다. Claude Code를 구독으로 쓴다면 이 금액을 매번 따로 내지는 않습니다.

| 지금 쓰는 모델 | 추천 | 이유 |
|---|---|---|
| Opus 5.5 | Opus 5.6 Medium으로 변경 | Medium끼리 비교하면 종합 점수가 14점 높고 비용은 44% 낮습니다. |
| Fable 5.2 | Opus 5.6부터 사용 | Medium끼리 비교하면 종합 점수가 5점 높고 비용은 약 3분의 1입니다. |
| GPT-6.3 Astra | 긴 PDF 검토는 유지 | Medium에서 PDF 검토는 Astra가, 코딩과 업무 자동화는 Opus 5.6이 앞섭니다. |

### 강도를 낮춰도 유지된 코딩 점수

[FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0)은 공개 소프트웨어의 코드를 고치게 한 뒤 결과를 채점하는 평가입니다. 고친 코드가 제대로 작동하는지, 기존 기능을 망가뜨리지 않았는지, 요청한 범위를 지켰는지 등을 봅니다. 필수 조건을 하나라도 어기면 그 과제는 0점입니다. 나머지는 항목별로 부분 점수를 줍니다. 점수가 56%여도 100건 중 몇 건을 끝냈는지는 알 수 없습니다.

아래는 앤트로픽 발표문에 실린 추론 강도별 점수와 비용입니다.

```benchmark-chart
{
  "title": "추론 강도별 코딩 점수와 비용",
  "caption": "출처: 앤트로픽 발표문의 FrontierCode 2.0 그래프. 공개된 값을 막대그래프로 다시 구성했습니다. 비용은 과제를 한 번 시도할 때 든 API 요금입니다.",
  "groups": [
    {
      "label": "Low",
      "rows": [
        {"model": "Opus 5.6", "score": 56.2, "cost": 1.28, "tone": "opus"},
        {"model": "Opus 5.5", "score": 14.8, "cost": 0.75, "tone": "neutral"},
        {"model": "Fable 5.2", "score": 35.3, "cost": 2.10, "tone": "neutral"}
      ]
    },
    {
      "label": "Medium (Claude Code 기본값)",
      "rows": [
        {"model": "Opus 5.6", "score": 56.0, "cost": 1.35, "tone": "opus"},
        {"model": "Opus 5.5", "score": 31.4, "cost": 1.70, "tone": "neutral"},
        {"model": "Fable 5.2", "score": 38.8, "cost": 2.48, "tone": "neutral"}
      ]
    },
    {
      "label": "Max",
      "rows": [
        {"model": "Opus 5.6", "score": 56.0, "cost": 12.68, "tone": "opus"},
        {"model": "Opus 5.5", "score": 47.3, "cost": 12.87, "tone": "neutral"},
        {"model": "Fable 5.2", "score": 48.2, "cost": 44.70, "tone": "neutral"}
      ]
    }
  ]
}
```

Opus 5.5는 강도를 Medium에서 Max로 올리면 31.4%에서 47.3%가 됐습니다. 어려운 코드를 맡길 때 비용을 더 쓸 이유가 있었습니다. **Opus 5.6은 Medium과 Max가 똑같이 56.0%인데 비용은 9배가 넘습니다.** 가장 높은 점수는 Xhigh의 57.6%였고, 이때 비용은 3.12달러로 Medium의 두 배가 조금 넘습니다.

AA가 [자체 환경에서 진행한 코딩 평가](https://artificialanalysis.ai/evaluations/frontiercode-2-0)에서는 Low가 가장 높은 점수를 받았습니다. [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6)은 Low 54.3%, Medium 52.9%, High와 Xhigh 53.2%, Max 50.9%였습니다.

### API로 100건을 고칠 때 여섯 번째 재시도부터 달라지는 비용

앤트로픽 그래프에서 Low는 Medium보다 한 번에 7센트 저렴합니다. 코드 수정 100건을 모두 한 번에 끝낸다면 Low는 128달러, Medium은 135달러입니다.

Low에서 테스트를 통과하지 못한 수정만 Medium으로 한 번씩 다시 맡긴다고 가정해 보겠습니다. 그래프의 평균 비용을 매번 그대로 적용하면 **5건을 다시 고칠 때는 134.75달러, 6건이면 136.10달러**입니다. 여섯 번째부터 처음에 아낀 7달러보다 재시도 비용이 더 듭니다.

직접 비교하려면 같은 버전의 코드로 시작해 두 설정에 같은 수정을 맡기고 동일한 테스트를 돌립니다. 설정별로 첫 시도와 재시도에 든 API 비용을 모두 더하세요. 한쪽이 더 많은 문제를 남겼다면 총액만으로 비교하기 어렵습니다. 이때는 **실패한 시도까지 포함한 총비용을 테스트에 통과한 작업 수로 나눠** 한 건을 끝내는 데 얼마가 들었는지 비교하세요.

Claude Code의 추론 강도별 차이와 설정 방법은 [Claude 모델 비교와 Effort](https://dop3n.tistory.com/entry/Claude-모델-비교-및-Effort)에 정리해 두었습니다.

### Fable 5.2를 넘어선 종합 점수

AA의 [종합 지수 5.1](https://artificialanalysis.ai/methodology/intelligence-benchmarking)에는 코딩 외에 업무와 과학 문제도 들어갑니다. Opus 5.6은 앤트로픽의 최상위 모델인 Fable 5.2보다도 높은 점수를 받았습니다. 12월 22일에 확인한 결과입니다.

| 추론 강도 | Opus 5.6 | Opus 5.5 | Fable 5.2 |
|---|---:|---:|---:|
| Medium | **59점 · $1.62** | 45점 · $2.91 | 54점 · $4.61 |
| Xhigh | **62점 · $3.48** | 54점 · $7.40 | 59점 · $18.26 |
| Max | **65점 · $11.56** | 55점 · $12.22 | 62점 · $32.63 |

[Opus 5.6](https://artificialanalysis.ai/models/comparisons) · [Opus 5.5와 Fable 5.2](https://artificialanalysis.ai/providers/anthropic)

같은 59점을 받는 데 든 비용을 비교하면 차이가 더 잘 보입니다. Opus 5.6은 Low에서 1.44달러, Medium에서 1.62달러였고, GPT-6.3 Astra는 Xhigh에서 3.37달러, Fable 5.2는 Xhigh에서 18.26달러였습니다. 비용을 더 줄여야 한다면 54점에 1.20달러인 Astra Medium이 있습니다.

코딩과 달리 종합 점수는 강도를 Medium보다 높이면 함께 올랐습니다. 다만 Medium에서 Xhigh로 올리면 종합 점수는 3점 오르고 평균 비용은 두 배를 넘습니다. 맡길 일이 정해져 있다면 그 작업의 점수를 먼저 보는 편이 좋습니다.

[12월 20일에 올린 AI 모델 총정리](https://dop3n.tistory.com/entry/2026%EB%85%84-AI-%EB%AA%A8%EB%8D%B8-%EC%B4%9D%EC%A0%95%EB%A6%AC-GPT%C2%B7Claude%C2%B7Gemini-%EC%88%9C%EC%9C%84%EC%99%80-%EC%9E%91%EC%97%85%EB%B3%84-%EC%B6%94%EC%B2%9C)에서는 여러 파일에 걸친 코드 수정에 Fable 5.2를 추천했습니다. 새 점수와 비용을 보면 이 작업도 Opus 5.6에 먼저 맡기는 편이 낫습니다. Pro 요금제에서 Fable을 쓰려면 구독료와 별도로 [사용 크레딧](https://claude.com/pricing)을 사야 하지만, Opus 5.6은 구독에 포함됩니다.

### 크게 오른 업무 자동화와 지식 문제, Astra가 앞선 PDF

AA가 평가한 아래 항목 중 두 Opus의 점수 차이가 가장 큰 작업은 업무 자동화입니다. Opus 두 모델은 강도를 Max로 두고 쟀고, Astra는 AA 페이지에 Persistent로 표시된 결과입니다. 첫 표에서 Opus 5.6과 Astra를 추천할 때는 [둘 다 Medium으로 평가한 결과](https://artificialanalysis.ai/models/comparisons)를 썼습니다. 아래 표에서 마지막 줄의 오답 비율만 낮을수록 좋습니다.

| 평가한 작업 | Opus 5.6 | Opus 5.5 | GPT-6.3 Astra |
|---|---:|---:|---:|
| 기존 코드 수정 (FrontierCode-AA 2.0) | **50.9%** | 46.9% | 48.1% |
| 터미널 작업 (Terminal-Bench 4.1) | **73.2%** | 59.1% | 63.6% |
| 업무 자동화 (AutomationBench-AA) | **91.8%** | 64.7% | 84.5% |
| 긴 업무용 PDF 검토 (GDP.pdf) | 42.0% | 39.4% | **47.8%** |
| 지식 문제 정답 (AA-Omniscience) | **76.2%** | 65.5% | 66.2% |
| 지식 문제 오답 | **7.4%** | 17.4% | 22.4% |

[Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6) · [Opus 5.5](https://artificialanalysis.ai/models/claude-opus-5-5) · [GPT-6.3 Astra](https://artificialanalysis.ai/models/gpt-6-3-astra)

**Medium끼리 비교해도 작업에 따라 순서가 갈립니다.** 코드 수정은 Opus 5.6이 52.9%, Astra가 44.8%였고 업무 자동화는 각각 82.1%, 71.3%였습니다. 긴 PDF 검토에서는 Astra가 45.2%로 Opus 5.6의 41.0%보다 높았습니다.

업무 자동화는 메일과 스프레드시트, 업무 관리 앱을 오가며 맡긴 일을 끝내는지 보는 평가입니다. 바꾸면 안 되는 기록을 건드린 과제는 0점으로 처리합니다. 두 Opus를 Max로 설정했을 때 5.6이 5.5보다 27.1%포인트 높았습니다.

지식 문제에서는 **정답이 늘면서 오답은 절반 아래로 줄었습니다.** Opus 5.6이 정답을 내지 못한 23.8% 중 틀린 답을 제시한 비율은 30.95%입니다. 두 비율을 곱하면 전체 문항 중 오답은 약 7.4%입니다. 총정리에서 사실 조사용으로 추천한 Gemini 4 Carbon은 오답이 5%로 더 적지만 정답률이 58%입니다. 모르면 모른다고 하는 쪽이 중요하면 Carbon을, 답도 많이 얻고 싶다면 Opus 5.6을 고르면 됩니다.

터미널 작업의 차이는 평가 환경에 따라 달랐습니다. AA에서는 14%포인트였지만, 앤트로픽이 잰 결과는 73.0%와 69.2%로 4%포인트가 채 되지 않습니다.

PDF 검토는 채점 기준을 모두 충족해야 통과로 치는 평가입니다. 가장 높은 Astra도 절반을 넘지 못했습니다. 계약서나 보고서에서 숫자를 뽑는다면 어느 모델을 쓰든 쪽수를 함께 받아 [원문과 대조](https://dop3n.tistory.com/entry/ai-pdf-summary-verification)해야 합니다.

### 같은 정원을 맡겼을 때 달라진 결과물

[앤트로픽은](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 5.6에서 그림을 읽고 공간을 이해하는 능력이 특히 좋아졌다고 설명합니다. 도면을 보고 부품을 설계하는 BenchCAD 2.1 점수는 65.3%에서 91.4%로 올랐습니다. 화면을 보며 마우스로 144조각 퍼즐을 맞추는 시험에서는 Opus 5.6이 다섯 번 모두 13~17분 만에 끝냈고, 5.5는 제한 시간 안에 한 번도 완성하지 못했습니다.

앤트로픽은 두 모델에 같은 정원의 재배 계획을 Claude Sheets로 만들어 달라고 요청했습니다. 몇 주 차인지 입력하면 그때 심고 거둘 작물이 그림에 나타납니다.

{{media:garden-compare}}

28주 차 화면을 보면 두 모델 모두 호박을 거둘 때라고 안내합니다. 5.5에도 나무와 연못이 있지만 호박밭을 뺀 나머지 밭은 노란 무늬로만 채웠습니다. 5.6은 밭마다 작물을 그리고 단풍 든 나무와 온실을 더했습니다. 웹페이지나 대시보드처럼 보이는 결과물이 중요한 일이라면 이런 차이가 도움이 됩니다. 이 화면은 앤트로픽이 고른 시연 사례입니다.

### Claude Code에서 초기화되는 강도 설정

Claude Code 2.1.354부터 대부분의 요금제에서 Opus의 기본 모델이 5.6으로 바뀌었습니다. 업데이트한 뒤 확인할 내용은 세 가지입니다. [변경 기록](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)

- **추론 강도:** 5.5에서 저장한 강도는 넘어오지 않고 Medium으로 시작합니다. 바꾸려면 `/effort`를 입력합니다.
- **모델 지정:** 계정에 저장한 5.5 선택은 5.6으로 옮겨집니다. 설정 파일에 모델 ID를 적어 두었다면 그대로 유지됩니다. 5.5로 돌아가려면 `/model claude-opus-5-5`를 입력합니다.
- **회사 계정:** Enterprise에서는 관리자가 새 모델을 허용해야 쓸 수 있습니다.

클로드 앱에서는 Pro부터 Opus 5.6을 고를 수 있습니다. 한국에서 본 Pro의 월 결제 가격은 부가세를 포함해 22달러입니다. API 단가는 100만 토큰당 입력 4달러, 출력 20달러로 5.5와 같습니다. 토큰은 AI가 글을 나눠 처리하는 단위입니다.

생물학, 보안, 암호 해독, LLM 사전학습 연구와 관련된 일부 요청은 안전장치 때문에 이전 모델이 대신 답할 수 있습니다. [앤트로픽은](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 관련 없는 작업이 함께 걸리는 경우도 있다고 밝혔습니다.

### 1월 4일까지 늘어난 사용량과 한도 초기화 1회

유료 요금제에서는 한국 시간으로 **12월 22일 오전 4시부터 2027년 1월 4일 오전 9시까지** 사용량이 절반만 차감됩니다. 5시간 한도와 주간 한도에 자동으로 적용됩니다. 인증을 마친 Ultra 계정은 주간 한도만 있습니다. 이미 쓴 양은 그대로 남습니다. [행사 안내](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)

| 혜택 | 대상 | 기한 (한국 시간) |
|---|---|---|
| 사용량 절반 차감 | 12월 22일 오전 3시 전에 만든 Pro·Max·Ultra 계정, Team과 좌석제 Enterprise 조직 | 1월 4일 오전 9시 |
| 한도 초기화 1회 | 12월 22일 오전 3시 전에 시작한 요금제와 그 전에 추가한 좌석 | 12월 25일 오후 4시 59분 |

계정이 그 전에 있었다면 행사 중에 유료로 가입해도 사용량 혜택을 받습니다. 앤트로픽이 신규 가입자 대상 혜택을 먼저 마감할 수 있으니 결제하기 전에 행사 안내를 확인하세요. 한도 초기화는 설정의 사용량 메뉴에서 직접 눌러야 하고, 기한 안에 쓰지 않으면 사라집니다. **한도를 거의 채웠을 때 쓰는 편이 유리합니다.**

무료 계정과 API, 별도로 산 사용 크레딧, 사용량제 Enterprise는 대상이 아닙니다. HIPAA 설정을 켠 조직과 정부 기관, 공립학교, 공립대학의 Enterprise도 제외됩니다.

함께 나온 Sonnet 5.6은 토큰 단가가 Opus의 절반이고 무료 계정에서도 쓸 수 있습니다. 무료로 충분한 일과 Opus가 필요한 일은 [Claude Sonnet 5.6 비교 글](https://dop3n.tistory.com/entry/Claude-Sonnet-56-vs-Sonnet-55-vs-Opus-56-%EB%AC%B4%EB%A3%8C-%ED%81%B4%EB%A1%9C%EB%93%9C%EB%A1%9C-%EC%B6%A9%EB%B6%84%ED%95%9C-%EC%9D%BC)에서 따로 다룹니다.

### 참고 자료

이 글은 AI의 도움을 받아 앤트로픽과 AA의 공개 평가를 비교했습니다. 100건의 재시도 비용은 앤트로픽이 공개한 시도당 비용으로 계산한 예시입니다.

- 앤트로픽 [Opus 5.6과 Sonnet 5.6 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [클로드 앱 변경 기록](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6) · [Claude Code 변경 기록](https://github.com/anthropics/claude-code/releases/tag/v2.1.354) · [요금제](https://claude.com/pricing) · [연말 행사 안내](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)
- Artificial Analysis [모델 비교](https://artificialanalysis.ai/models/comparisons) · [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6) · [Opus 5.5](https://artificialanalysis.ai/models/claude-opus-5-5) · [GPT-6.3 Astra](https://artificialanalysis.ai/models/gpt-6-3-astra) · [코드 수정 평가](https://artificialanalysis.ai/evaluations/frontiercode-2-0) · [평가 방법](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- Cognition [FrontierCode 2.0 채점 방식](https://cognition.com/blog/frontier-code-2.0)
