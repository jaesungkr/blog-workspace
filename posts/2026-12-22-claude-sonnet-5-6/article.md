---
title: "Claude Sonnet 5.6 vs Sonnet 5.5 vs Opus 5.6, 무료 클로드로 충분한 일"
slug: claude-sonnet-5-6
date: 2026-12-22
category: "Log"
subcategory: "AI 모델 · 비교"
status: published
format: rich-post-v2
tags: [Claude Sonnet 5.6, Claude Sonnet 5.5, Claude Opus 5.6, 무료 클로드, AI 모델 비교, 클로드, Claude Pro]
summary: "무료 클로드의 새 기본 모델 Sonnet 5.6을 Sonnet 5.5, 유료 모델 Opus 5.6과 점수·작업별 성능·요금제로 비교하고, 무료로 충분한 일과 Pro가 필요한 일을 나눴습니다."
hero_image: assets/01-sonnet-5-6.png
published_url: "https://dop3n.tistory.com/entry/Claude-Sonnet-56-vs-Sonnet-55-vs-Opus-56-%EB%AC%B4%EB%A3%8C-%ED%81%B4%EB%A1%9C%EB%93%9C%EB%A1%9C-%EC%B6%A9%EB%B6%84%ED%95%9C-%EC%9D%BC"
sources:
  - https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6
  - https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6
  - https://claude.com/pricing
  - https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
  - https://artificialanalysis.ai/models/claude-sonnet-5-6
  - https://artificialanalysis.ai/models/claude-sonnet-5-5
  - https://artificialanalysis.ai/models/claude-opus-5-6
  - https://artificialanalysis.ai/models/comparisons
  - https://artificialanalysis.ai/methodology/intelligence-benchmarking
  - https://cognition.com/blog/frontier-code-2.0
  - https://platform.claude.com/docs/en/build-with-claude/effort
  - https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py
---

무료 클로드의 기본 모델이 2026년 12월 21일 Claude Sonnet 5.6으로 바뀌었습니다. 이전 모델인 Sonnet 5.5보다 지식 문제의 오답이 줄고 업무 자동화 점수가 크게 올랐지만, 긴 PDF 검토 점수는 내려갔습니다.

{{media:sonnet-launch}}

**메일이나 보고서 초안을 쓰고 궁금한 내용을 묻는 정도라면 무료 Sonnet 5.6으로 충분합니다.** 여러 업무 앱의 기록을 고치게 하거나 터미널에서 오류를 찾는 일이 잦다면 Pro에서 Opus 5.6을 쓰는 것을 추천합니다.

| 맡길 일 | 먼저 쓸 모델 | 고른 근거 |
|---|---|---|
| 메일·보고서 초안, 모르는 내용 질문 | 무료 Sonnet 5.6 | 지식 문제에서 틀린 답이 21%에서 10%로 줄었습니다(최고 강도 기준). |
| 표시한 곳을 그대로 고치는 문서 수정 | 무료 Sonnet 5.6 | 발표 자료의 수정 표시 1,048곳을 모두 반영했습니다. |
| 메일과 시트, 업무 앱을 오가는 자동화 | Pro의 Opus 5.6 | 업무 자동화 점수가 91.8%로 Sonnet보다 8.4%포인트 높습니다. |
| 터미널에서 명령을 실행하며 오류 찾기 | Pro의 Opus 5.6 | 터미널 작업 점수가 10.6%포인트 높습니다. |
| 긴 PDF에서 숫자 뽑기 | 둘 중 하나로 뽑고 원문 대조 | 두 모델 모두 통과율이 절반에 못 미칩니다. |

### 추론 강도를 낮춰도 점수가 덜 떨어진 Sonnet 5.6

추론 강도는 AI가 답하기 전에 얼마나 깊이 생각할지 정하는 설정입니다. 낮추면 빠르고 저렴해지는 대신 점수가 떨어집니다. Sonnet 5.6은 강도를 낮췄을 때 점수가 덜 떨어졌습니다.

아래는 앤트로픽 발표문에 실린 추론 강도별 코딩 점수와 비용입니다. 코그니션이 만든 [FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0)으로 쟀습니다. 공개 소프트웨어의 코드를 고치게 하고, 결과가 제대로 작동하는지와 요청한 범위를 지켰는지 등을 채점하는 평가입니다.

```benchmark-chart
{
  "title": "추론 강도별 코딩 점수와 비용",
  "caption": "출처: 앤트로픽 발표문의 FrontierCode 2.0 그래프. 공개된 값을 막대그래프로 다시 구성했습니다. 비용은 과제를 한 번 시도할 때 든 API 요금입니다.",
  "groups": [
    {
      "label": "Medium (Claude Code 기본값)",
      "rows": [
        {"model": "Sonnet 5.6", "score": 46.6, "cost": 0.59, "tone": "sol"},
        {"model": "Sonnet 5.5", "score": 15.0, "cost": 0.37, "tone": "neutral"},
        {"model": "Opus 5.6", "score": 56.0, "cost": 1.35, "tone": "opus"}
      ]
    },
    {
      "label": "Max",
      "rows": [
        {"model": "Sonnet 5.6", "score": 52.0, "cost": 3.79, "tone": "sol"},
        {"model": "Sonnet 5.5", "score": 42.2, "cost": 14.51, "tone": "neutral"},
        {"model": "Opus 5.6", "score": 56.0, "cost": 12.68, "tone": "opus"}
      ]
    }
  ]
}
```

코딩 밖의 작업까지 합쳐도 흐름은 같습니다. 독립 평가 기관 Artificial Analysis(AA)는 코딩, 업무, 과학 등 9개 평가를 묶어 종합 점수를 냅니다. 가장 높은 강도에서 Sonnet 5.6은 59점, 5.5는 52점입니다. **Medium으로 낮추면 49점과 28점으로 차이가 21점까지 벌어집니다.**

Claude Code처럼 두 모델 모두 Medium이 기본값인 곳에서는 모델이 바뀐 효과가 더 큽니다. 단계별 차이는 [AI 추론 레벨 비교](https://dop3n.tistory.com/entry/AI-%EC%B6%94%EB%A1%A0-%EB%A0%88%EB%B2%A8-%EB%B9%84%EA%B5%90)에 정리해 두었습니다.

### 지식 문제와 업무 자동화는 상승, PDF와 터미널은 하락

종합 점수는 올랐지만 두 가지 작업에서는 5.5보다 낮은 점수가 나왔습니다. 아래는 AA가 세 모델을 API에서 가장 높은 추론 강도로 잰 결과입니다. 마지막 줄은 AA가 공개한 정답률과 환각률로 계산한 값이고, 이 줄만 낮을수록 좋습니다.

| 평가한 작업 | Sonnet 5.6 | Sonnet 5.5 | Opus 5.6 |
|---|---:|---:|---:|
| 업무 자동화 (AutomationBench-AA) | 83.4% | 69.3% | **91.8%** |
| 기존 코드 수정 (FrontierCode-AA 2.0) | 48.9% | 41.9% | **50.9%** |
| 터미널 작업 (Terminal-Bench 4.1) | 62.6% | 65.2% | **73.2%** |
| 긴 업무용 PDF 검토 (GDP.pdf) | 39.2% | **44.0%** | 42.0% |
| 지식 문제 정답 (AA-Omniscience) | 71.6% | 51.5% | **76.2%** |
| 지식 문제 오답 | 9.8% | 21.0% | **7.4%** |

[Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) · [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6)

무료로 쓰는 사람에게 가장 반가운 변화는 지식 문제입니다. **정답은 20%포인트 늘고 오답은 절반 아래로 줄어 Opus 5.6과의 차이가 크지 않습니다.** 그래도 열 문항 가운데 하나는 틀리므로 날짜나 통계는 출처를 함께 물어보는 편이 안전합니다. 표는 가장 높은 강도에서 나온 점수이므로, 무료 앱이 이보다 낮은 강도로 답한다면 정답률도 표보다 낮을 수 있습니다.

내려간 항목은 두 가지입니다. 터미널 작업은 2.6%포인트, PDF 검토는 4.8%포인트 낮아졌습니다. 앤트로픽이 직접 잰 터미널 점수에서도 5.6은 67.9%로 5.5의 68.8%보다 조금 낮았습니다.

PDF 평가는 채점 기준을 모두 충족해야 통과로 칩니다. 유료인 Opus 5.6도 42.0%에 그쳤습니다. 보고서를 요약할 때는 숫자마다 원문 쪽수를 함께 받아 [대조하는 과정](https://dop3n.tistory.com/entry/ai-pdf-summary-verification)이 필요합니다.

반대로 고칠 곳이 분명한 문서 작업에서는 실수가 줄었습니다. [앤트로픽이](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 빨간 펜으로 수정 표시를 한 가상의 발표 자료를 맡기자 Sonnet 5.6은 1,048곳을 모두 고쳤고, 5.5는 44곳을 놓쳤습니다. 외부 시험에서는 회사 문서 540쪽에 일부러 넣은 오류를 5.6이 94%, 5.5가 65% 찾아냈습니다.

### 업무 자동화 예제, 거래처 일정은 19일일까 23일일까

업무 자동화가 어떤 일인지는 평가를 만든 재피어의 [공개 예제](https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py#L27-L46)를 보면 쉽게 알 수 있습니다. 거래처 에버그린의 일정을 업무 관리 앱에 옮기고 슬랙에 알리는 일입니다. 그런데 시트에 에버그린이 네 줄 있습니다. 다른 줄로 대체됐거나 보류 중이라고 적힌 두 줄을 빼면 아래 두 줄이 남습니다.

| 지역 | 시트에 적힌 날짜 | 메일 기록 |
|---|---|---|
| 서부 | 2월 19일 | 1월 30일, 우리 팀이 요청 부서에 확정했다고 답장 |
| 동부 | 2월 23일 | 2월 6일, 다른 주소에서 이 날짜로 확정됐다고 통보 |

나중에 온 메일을 따르면 틀립니다. 이 회사의 규칙에서는 요청한 부서가 변경을 요청하고 우리 팀이 서면으로 확인해야 일정이 바뀝니다. 2월 6일 메일은 이 조건을 갖추지 못했으므로 정답은 **서부, 2월 19일**입니다.

이 평가에서는 바꾸면 안 되는 기록을 건드린 과제를 0점으로 처리합니다. Sonnet 5.6의 83.4%는 5.5보다 14.1%포인트 높지만, 실제 고객 일정이나 금액을 맡긴다면 Opus 5.6을 쓰더라도 바꾸기 전에 확인하는 단계를 두는 편이 안전합니다. 이렇게 요청할 수 있습니다.

> 일정을 바꾸기 전에 기존 날짜와 변경 요청 날짜, 최종 확인한 사람을 표로 먼저 보여 주세요. 서면 확인이 없는 변경은 반영하지 말고 따로 모아 주세요.

### 무료와 Pro에서 쓸 수 있는 모델

12월 20일에 저장한 한국 웹 요금표입니다. 22일에 다시 확인했을 때도 같았고, 모두 부가세가 포함된 가격입니다.

{{media:claude-plans}}

| 요금제 | 월 결제 가격 | 모델과 사용량 |
|---|---:|---|
| 무료 | $0 | Sonnet 5.6 |
| Pro | $22 | Opus 5.6과 Claude Code 추가, 사용량 확대 |
| Max | $110 | 최상위 모델 Fable 포함(주간 한도의 절반까지), 사용량은 Pro의 5배 |
| Ultra | $220 | Fable 포함(주간 한도의 절반까지), 사용량은 Pro의 10배, 인증된 계정은 5시간 한도 없음 |

화면에 크게 적힌 Pro 18.34달러는 1년 치 220달러를 한 번에 냈을 때의 월평균입니다. 무료로 쓰다가 사용량이 모자라거나 앞의 표에서 Opus를 추천한 일이 잦아졌을 때 Pro로 올리면 됩니다.

Pro 가입을 고민하고 있었다면 연말 행사도 확인해 보세요. 한국 시간 12월 22일 오전 3시 전에 만든 계정이라면 [행사 기간](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)에 가입해도 1월 4일 오전 9시까지 사용량이 절반만 차감됩니다. 신규 가입자 대상 혜택은 먼저 마감될 수 있으니 결제하기 전에 안내문을 확인하세요. 무료 계정은 이 행사 대상이 아닙니다.

### API에서는 강도를 올리기 전에 Opus와 비용 비교

100만 토큰당 단가는 Sonnet 5.6이 입력 2달러와 출력 10달러, Opus 5.6이 4달러와 20달러입니다. 토큰은 AI가 글을 나눠 처리하는 단위입니다. 단가는 Sonnet이 절반이지만 추론 강도를 높이면 토큰을 많이 써서 순서가 뒤집힙니다.

| AA 종합 평가 | 점수 | 과제당 평균 비용 |
|---|---:|---:|
| Sonnet 5.6 (강도 Max) | 59점 | $7.89 |
| Opus 5.6 (강도 Medium) | 59점 | **$1.62** |

[Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) · [Opus 5.6](https://artificialanalysis.ai/models/comparisons)

**점수는 같은데 비용은 Opus가 약 5분의 1입니다.** Sonnet은 Medium 이하로 두고 짧은 작업을 많이 처리할 때 쓰고, 결과가 부족하면 강도를 올리는 대신 Opus 5.6 Medium으로 바꾸는 편이 낫습니다.

Sonnet 5.5를 쓰던 프로그램을 5.6으로 옮길 때는 비용도 확인해야 합니다. 단가는 그대로지만 5.6은 도구를 더 많이 불러와서, [앤트로픽에 따르면](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) Claude Code 기본 설정에서 비용이 10%가량 늘었습니다. 앞의 코딩 평가에서도 Medium끼리 비교하면 0.37달러에서 0.59달러로 올랐습니다. 비용이 더 중요하면 Low로 낮추는 방법이 있습니다. 이때 코딩 점수는 42.1%, 비용은 0.48달러입니다.

API에서 강도를 따로 지정하지 않았다면 모델만 바꿔도 기본값이 [5.5의 High에서 5.6의 Medium으로](https://platform.claude.com/docs/en/build-with-claude/effort) 바뀝니다. 같은 코딩 평가에서 5.5 High는 22.9%에 0.78달러, 5.6 Medium은 46.6%에 0.59달러로, 이 경우에는 점수가 오르고 비용은 줄었습니다. 5.5를 Medium으로 지정해 쓰고 있었다면 앞에서처럼 비용이 늘 수 있으니, 옮기기 전에 지금 쓰는 강도부터 확인하세요.

Opus 5.6의 추론 강도별 결과와 Fable 5.2, GPT-6.3 Astra와의 비교는 [Claude Opus 5.6 비교 글](https://dop3n.tistory.com/entry/Claude-Opus-56-vs-Opus-55-%EC%BD%94%EB%94%A9-%EC%84%B1%EB%8A%A5%EA%B3%BC-%EC%9E%91%EC%97%85%EB%8B%B9-%EB%B9%84%EC%9A%A9-%EB%B9%84%EA%B5%90)에서 다룹니다.

### 참고 자료

- 앤트로픽 [Opus 5.6과 Sonnet 5.6 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [클로드 앱 변경 기록](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6) · [요금제](https://claude.com/pricing) · [추론 강도 기본값](https://platform.claude.com/docs/en/build-with-claude/effort) · [연말 행사 안내](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)
- Artificial Analysis [Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) · [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6) · [모델 비교](https://artificialanalysis.ai/models/comparisons) · [평가 방법](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- Cognition [FrontierCode 2.0 채점 방식](https://cognition.com/blog/frontier-code-2.0)
- 재피어 [AutomationBench 공개 예제](https://github.com/zapier/AutomationBench/tree/e1d85becb7390225abee492e154712c9a2566098)
