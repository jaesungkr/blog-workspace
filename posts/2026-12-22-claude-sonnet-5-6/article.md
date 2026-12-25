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
무료 클로드의 기본 모델이 Sonnet 5.6으로 바뀌면서 메일 초안이나 궁금한 내용 질문은 무료로 충분해졌습니다. 다만 메일과 시트를 대조해 업무 앱의 기록까지 고쳐야 하는 일이라면 Pro의 Opus 5.6가 확실히 앞섭니다.

{{media:sonnet-launch}}

거래처에 보낼 답장 한 통은 날짜와 용건만 알려 주면 금방 나옵니다. 보내기 전에 받는 사람과 날짜만 한 번 더 보면 됩니다. 곤란한 건 같은 거래처 일정이 시트에 19일과 23일, 두 줄로 올라와 있을 때입니다. 어느 쪽이 확정인지 메일 기록까지 뒤져서 판단해야 하는데, Sonnet과 Opus가 갈리는 지점이 바로 이런 일입니다.

이 글은 제가 직접 돌려 본 결과가 아니라, 앤트로픽 발표와 독립 평가 기관 Artificial Analysis(AA)가 공개한 점수를 모아 비교한 글입니다. AA는 앱 대신 API(프로그램에서 모델을 불러 쓰는 방식)로 세 모델을 쟀고, 답하기 전에 얼마나 깊이 생각할지 정하는 추론 강도를 최대로 올렸습니다. 무료 앱은 이보다 낮은 강도로 답할 수 있으니 아래 점수는 상한선으로 보는 편이 맞습니다.

솔직히 저는 아직 Sonnet을 써 본 적이 없습니다. 비용 대비 성능은 Opus가 압도적이라고 느껴서 계속 Opus만 썼습니다. 그래도 Sonnet 5.6은 꼼꼼하다는 평이 있어서, 매일 돌아가는 반복 루틴 작업부터 맡겨 볼 생각입니다.

그래서 맡길 일에 따라 이렇게 나눠 봤습니다.

| 맡길 일 | 먼저 쓸 모델 | 고른 근거 |
|---|---|---|
| 메일·보고서 초안, 모르는 내용 질문 | 무료 Sonnet 5.6 | 지식 문제에서 틀린 답이 21%에서 10%로 줄었습니다(최고 강도 기준). |
| 표시한 곳을 그대로 고치는 문서 수정 | 무료 Sonnet 5.6 | 발표 자료의 수정 표시 1,048곳을 모두 반영했습니다. |
| 메일과 시트, 업무 앱을 오가는 자동화 | Pro의 Opus 5.6 | 업무 자동화 점수가 91.8%로 Sonnet보다 8.4%포인트 높습니다. |
| 터미널에서 명령을 실행하며 오류 찾기 | Pro의 Opus 5.6 | 터미널 작업 점수가 11.1%포인트 높습니다. |
| 긴 PDF에서 숫자 뽑기 | 둘 중 하나로 뽑고 원문 대조 | 두 모델 모두 통과율이 절반에 못 미칩니다. |

긴 PDF에서 매출을 뽑을 때는 무료 Sonnet에게 금액과 함께 표 제목과 쪽수까지 적어 달라고 하세요. 그다음 원문을 펴서 **분기 매출인지 연간 매출인지, 단위가 원인지 백만 원인지** 확인합니다. 숫자 자체는 맞아도 기간이나 단위가 다르면 보고서에 그대로 옮길 수 없습니다.

### 업무 자동화 예제, 거래처 일정은 19일일까 23일일까

업무 자동화 점수가 어떤 일을 재는지는 평가를 만든 재피어의 [AutomationBench 공개 예제](https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py#L27-L46)를 보면 감이 옵니다. 거래처 에버그린의 일정을 업무 관리 앱 먼데이닷컴에 옮기고 슬랙에 알리는 과제입니다. 시트에서 에버그린을 찾으면 네 줄이 나오는데, 새 기록으로 대체된 줄과 보류 중인 줄을 빼도 ‘반영 준비 완료’라고 적힌 줄이 두 개 남습니다.

| 지역 | 시트에 적힌 날짜 | 메일 기록 |
|---|---|---|
| 서부 | 2월 19일 | 1월 30일, 담당 팀이 요청 부서에 확정했다고 답장 |
| 동부 | 2월 23일 | 2월 6일, 다른 주소에서 이 날짜로 확정됐다고 통보 |

얼핏 보면 나중에 온 2월 6일 메일을 따라 23일로 옮기면 될 것 같습니다. 그런데 그러면 틀립니다. 이 회사 규칙상 [일정을 바꾸려면](https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py#L649-L653) 처음 의뢰한 부서가 변경을 요청하고, 담당 팀이 새 일정을 서면으로 다시 확인해야 합니다. 서부 일정은 1월 30일에 이 절차를 거쳐 확정됐습니다.

2월 6일 통보는 다른 주소에서 왔고, 담당 팀이 23일로 바꾸겠다고 확인한 답장도 없습니다. 게다가 [2월 7일에 요청 부서가 보낸 메일](https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py#L67-L105)에는 기존 합의를 따르라고 적혀 있습니다. 앱에 옮길 일정은 **서부, 2월 19일**입니다.

여기서 19일은 [공개 과제의 채점 기준](https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py#L878-L887)에 적힌 정답입니다. 첫 표의 업무 자동화 점수는 AA가 공개하지 않은 별도 과제로 잰 것이고, 바꾸면 안 되는 기록을 하나라도 건드리면 그 과제는 0점으로 처리합니다. 점수가 높더라도 실제 고객 일정이나 금액을 맡길 때는 바꾸기 전에 확인하는 단계를 하나 두는 게 안전합니다. 저라면 클로드에 먼저 이렇게 요청하겠습니다.

> 일정을 바꾸기 전에 기존 날짜와 변경 요청 날짜, 최종 확인한 사람을 표로 먼저 보여 주세요. 서면 확인이 없는 변경은 반영하지 말고 따로 모아 주세요.

표를 받으면 1월 30일 답장과 시트의 서부 행을 직접 대조한 뒤 일정 변경과 슬랙 공지를 승인합니다. 확정 메일이 보이지 않으면 앱 기록은 그대로 두고 요청 부서에 다시 묻습니다.

### 무료와 Pro에서 쓸 수 있는 모델

Pro로 올릴지는 세 가지를 보고 정하면 됩니다. 앞의 표에서 Opus를 고른 일이 잦은지, 무료 사용량이 자주 바닥나 일이 끊기는지, 코딩 도구인 Claude Code를 구독으로 쓸 생각인지입니다. 긴 PDF의 숫자를 확인하는 게 주 용도라면 무료로 시작해도 괜찮습니다. PDF 평가에서는 Opus 5.6도 Sonnet 5.6보다 2.8%포인트 높았을 뿐입니다.

아래는 2026년 12월 20일 한국에서 저장한 웹 요금표입니다. 22일에 다시 봤을 때도 가격은 같았고, 모두 부가세가 포함된 금액입니다.

{{media:claude-plans}}

| 요금제 | 월 결제 가격 | 모델과 사용량 |
|---|---:|---|
| 무료 | $0 | Sonnet 5.6 |
| Pro | $22 | Opus 5.6과 Claude Code 추가, 사용량 확대 |
| Max | $110 | 최상위 모델 Fable 포함(주간 한도의 절반까지), 사용량은 Pro의 5배 |
| Ultra | $220 | Fable 포함(주간 한도의 절반까지), 사용량은 Pro의 10배, 인증된 계정은 5시간 한도 없음 |

화면에 크게 적힌 Pro 18.34달러는 1년 치 220달러를 한 번에 냈을 때의 월평균이고, 매달 결제하면 22달러입니다. 결제 지역에 따라 표시 금액이 달라지니 결제 화면에서 세금과 청구 주기를 꼭 확인하세요.

Pro 가입을 고민하던 중이라면 연말 행사도 함께 보세요. 한국 시간 2026년 12월 22일 오전 3시 전에 만든 개인 계정이면 [행사 기간](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)에 가입해도 2027년 1월 4일 오전 9시까지 5시간 한도와 주간 한도에서 사용량이 절반만 차감됩니다. 신규 가입자 혜택은 먼저 마감될 수 있어서 결제 전에 안내문을 확인하는 게 좋고, 무료 계정은 행사 대상이 아닙니다.

### 지식 문제와 업무 자동화는 상승, PDF와 터미널은 하락

두 Sonnet을 작업별로 나눠 보면 오른 쪽과 내린 쪽이 선명하게 갈립니다. 아래는 AA가 API 최고 강도(Max)로 잰 결과를 12월 25일에 다시 확인한 값입니다. 마지막 줄만 낮을수록 좋습니다.

| 평가한 작업 | Sonnet 5.6 | Sonnet 5.5 | Opus 5.6 |
|---|---:|---:|---:|
| 업무 자동화 (AutomationBench-AA) | 83.4% | 69.3% | **91.8%** |
| 기존 코드 수정 (FrontierCode-AA 2.0) | 48.9% | 41.9% | **50.9%** |
| 터미널 작업 (Terminal-Bench 4.1) | 62.6% | 66.2% | **73.7%** |
| 긴 업무용 PDF 검토 (GDP.pdf) | 39.2% | **44.0%** | 42.0% |
| 지식 문제 정답 (AA-Omniscience) | 71.6% | 51.5% | **76.2%** |
| 지식 문제 오답 | 9.8% | 21.0% | **7.4%** |

[Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) · [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6)

가장 크게 달라진 건 지식 문제입니다. 정답은 20%포인트 늘었고, 틀린 답은 절반 아래로 줄어 Opus 5.6(7.4%)과도 큰 차이가 없습니다. 마지막 줄의 오답 비율은 AA가 직접 보여 주는 값이 아니라 따로 계산했습니다. 지식 문제에서는 모른다고 답해도 정답률이 깎이기 때문에, 정답률만으로는 틀린 답을 얼마나 내놓는지 알 수 없어서입니다. Sonnet 5.6은 전체 문항의 28.4%에서 정답을 내지 못했고, 그중 34.62%가 틀린 답이었습니다. 둘을 곱하면 전체의 약 9.8%입니다. 열 문항 중 하나는 여전히 틀리니, 날짜나 통계를 물을 때는 출처를 같이 달라고 하는 편이 안전합니다.

반대로 내려간 항목도 있습니다. 터미널 작업은 3.6%포인트, PDF 검토는 4.8%포인트 낮아졌습니다. AA만 그렇게 잰 것도 아닙니다. 앤트로픽이 직접 잰 터미널 점수에서도 5.6은 67.9%로, 5.5의 68.8%보다 조금 낮았습니다.

PDF 평가는 채점 기준을 전부 만족해야 통과로 칩니다. 유료인 Opus 5.6도 42.0%에 그쳤으니, 어느 모델을 쓰든 숫자는 원문과 대조해야 합니다. 수치와 근거를 나란히 놓고 확인하는 방법은 [PDF 요약 검증 글](https://dop3n.tistory.com/entry/ai-pdf-summary-verification)에 따로 정리해 두었습니다.

고칠 곳이 분명한 문서 작업은 오히려 실수가 줄었습니다. [앤트로픽이](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 빨간 펜으로 수정 표시를 한 가상의 발표 자료를 맡겼더니 Sonnet 5.6은 1,048곳을 전부 고쳤고, 5.5는 44곳을 놓쳤습니다. 외부 시험에서도 회사 문서 540쪽에 일부러 심어 둔 오류를 5.6은 94%, 5.5는 65% 찾아냈습니다. 앤트로픽은 초기 테스터들이 메일함이나 시트 점검 같은 반복 작업에서 Sonnet 5.6의 정확도를 높이 평가했다고도 밝혔습니다. 제가 루틴 작업에 Sonnet을 먼저 써 보려는 이유도 여기에 있습니다.

### 추론 강도를 낮춰도 점수가 덜 떨어진 Sonnet 5.6

점수표에서 두 Sonnet이 가장 크게 갈리는 곳은 추론 강도를 낮췄을 때입니다. 앤트로픽의 코딩 평가에서 강도를 최고(Max)에서 중간(Medium)으로 내리자 Sonnet 5.5는 27.2%포인트 떨어졌지만, 5.6은 5.4%포인트만 떨어졌습니다.

평가 도구는 코그니션이 만든 [FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0)으로, 공개 소프트웨어의 코드를 고치게 한 뒤 제대로 작동하는지와 요청한 범위를 지켰는지 등을 채점합니다.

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

AA 종합 점수(코딩, 업무, 과학 등 9개 평가를 묶은 점수)도 흐름이 같습니다. 최고 강도에서는 Sonnet 5.6이 59점, 5.5가 52점으로 7점 앞서는데, **Medium으로 내리면 49점과 28점으로 21점까지 벌어집니다.**

Claude Code처럼 Medium이 기본값인 곳에서는 설정을 건드리지 않아도 이 차이가 그대로 드러납니다. 강도 단계별 차이는 [AI 추론 레벨 비교](https://dop3n.tistory.com/entry/AI-%EC%B6%94%EB%A1%A0-%EB%A0%88%EB%B2%A8-%EB%B9%84%EA%B5%90)에 정리해 두었습니다.

### API에서는 강도를 올리기 전에 Opus와 비용 비교

여기부터는 프로그램에 클로드를 연결해 쓰는 분들을 위한 내용입니다. API 요금은 앱 구독료와 따로 나가고, 토큰(AI가 글을 잘게 나눠 처리하는 단위) 100만 개당 Sonnet 5.6은 입력 2달러·출력 10달러, Opus 5.6은 4달러·20달러입니다. 단가만 보면 Sonnet이 절반인데, 강도를 올리면 순서가 뒤집힙니다.

| AA 종합 평가 | 점수 | 과제당 평균 비용 |
|---|---:|---:|
| Sonnet 5.6 (강도 Max) | 59점 | $7.96 |
| Opus 5.6 (강도 Medium) | 59점 | **$1.62** |

[Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) · [Opus 5.6](https://artificialanalysis.ai/models/comparisons)

점수는 둘 다 59점인데 Opus 쪽 비용이 약 5분의 1입니다. Sonnet을 최고 강도로 돌려야 원하는 결과가 나오는 작업이라면, 강도를 더 올리기 전에 Opus 5.6 Medium으로 같은 결과가 나오는지 먼저 비교해 보는 게 낫습니다.

5.5에서 5.6으로 옮길 때도 비용을 한 번 봐야 합니다. 토큰 단가는 같지만, 5.6은 더 꼼꼼하게 작업하려고 도구를 더 많이 불러옵니다. [앤트로픽에 따르면](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 그 결과 Claude Code 기본 설정에서 비용이 10%가량 늘었습니다. 측정 방식이 다른 앞의 코딩 평가에서는 Medium끼리 0.37달러에서 0.59달러로 더 크게 올랐습니다. 비용이 더 중요하다면 Low로 낮추는 방법도 있습니다. 이때 코딩 점수는 42.1%, 비용은 0.48달러로, 5.5 Medium(15.0%)보다 점수는 여전히 높습니다.

API에서 강도를 따로 지정하지 않았다면 사정이 반대일 수 있습니다. 모델 이름만 바꿔도 기본값이 [5.5의 High에서 5.6의 Medium으로](https://platform.claude.com/docs/en/build-with-claude/effort) 바뀌기 때문입니다. 같은 코딩 평가에서 5.5 High는 22.9%에 0.78달러, 5.6 Medium은 46.6%에 0.59달러라 이 경우엔 점수는 오르고 비용은 줄었습니다. 그러니 기존 프로그램이 강도를 직접 지정했는지부터 확인하는 게 먼저입니다.

Opus 5.6의 추론 강도별 결과와 Fable 5.2, GPT-6.3 Astra와의 비교는 [Claude Opus 5.6 비교 글](https://dop3n.tistory.com/entry/Claude-Opus-56-vs-Opus-55-%EC%BD%94%EB%94%A9-%EC%84%B1%EB%8A%A5%EA%B3%BC-%EC%9E%91%EC%97%85%EB%8B%B9-%EB%B9%84%EC%9A%A9-%EB%B9%84%EA%B5%90)에서 다뤘습니다.

### 참고 자료

- 앤트로픽 [Opus 5.6과 Sonnet 5.6 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [클로드 앱 변경 기록](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6) · [요금제](https://claude.com/pricing) · [추론 강도 기본값](https://platform.claude.com/docs/en/build-with-claude/effort) · [연말 행사 안내](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)
- Artificial Analysis [Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) · [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6) · [모델 비교](https://artificialanalysis.ai/models/comparisons) · [평가 방법](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- Cognition [FrontierCode 2.0 채점 방식](https://cognition.com/blog/frontier-code-2.0)
- 재피어 [AutomationBench 공개 예제](https://github.com/zapier/AutomationBench/tree/e1d85becb7390225abee492e154712c9a2566098)
