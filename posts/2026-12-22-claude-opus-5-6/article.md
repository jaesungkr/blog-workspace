---
title: "Claude Opus 5.6 vs Opus 5.5, 코딩 성능과 작업당 비용 비교"
slug: claude-opus-5-6
date: 2026-12-22
category: "Log"
subcategory: "AI 모델 · 비교"
status: reviewing
format: rich-post-v2
tags: [Claude Opus 5.6, Claude Opus 5.5, Claude Fable 5.2, GPT-6.3 Astra, AI 모델 비교, Claude Code, 클로드]
summary: "Opus 5.5·Fable 5.2·GPT-6.3 Astra를 쓰던 사람이 Claude Opus 5.6으로 옮길 일과 그대로 둘 일을 나누고, Claude Code 추론 강도 설정과 다시 맡기는 횟수에 따른 비용을 계산했습니다."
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
  - https://code.claude.com/docs/en/model-config
  - https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code
  - https://platform.claude.com/docs/en/models/opus-5-6/migration-guide
  - https://github.com/python-poetry/tomlkit/commit/3cbff92ce475dbf130bfd15ca4bb5609fac9d70d
---

AI에 맡긴 코드가 제대로 돌아가지 않으면 어디가 틀렸는지 설명하고 다시 맡기느라 시간과 비용이 한 번 더 듭니다. 2026년 12월 21일 나온 Claude Opus 5.6은 코드 수정 평가에서 이전 버전인 Opus 5.5보다 높은 점수를 받았고, 기본 설정에서는 한 번 맡기는 비용도 줄었습니다.

{{media:opus-launch}}

Opus는 앤트로픽이 만든 Claude 모델 가운데 하나로, 코딩처럼 여러 단계를 거치는 일에 주로 씁니다. 코드를 직접 읽고 고쳐 주는 앤트로픽의 도구 Claude Code도 대부분의 요금제에서 Opus 5.6을 기본 Opus로 씁니다. **지금 Opus 5.5를 쓰고 있다면 5.6으로 바꾸고, 추론 강도는 기본값인 Medium에서 시작하는 것을 추천합니다.** 추론 강도는 AI가 얼마나 깊이 생각하고, 파일을 얼마나 읽고, 결과를 얼마나 확인할지 정하는 설정입니다. Low, Medium, High, Xhigh, Max 순으로 높아지는데, 5.6은 Max까지 올려도 코딩 점수가 Medium과 같았습니다.

저는 GPT와 Claude를 함께 쓰고 있고, 작업물은 Opus 5.6 쪽을 더 좋아합니다. 아래 추천은 앤트로픽과 독립 평가 기관 Artificial Analysis(AA)가 공개한 점수와 비용을 비교해 정했습니다. 표에 나오는 Fable 5.2는 앤트로픽의 최상위 모델이고, GPT-6.3 Astra는 ChatGPT를 만든 OpenAI의 모델입니다.

| 지금 쓰는 모델 | Opus 5.6으로 옮길 일 | 그대로 둘 일 |
|---|---|---|
| Opus 5.5 | Claude Code에서 하는 코드 수정 | 모델을 고정해 두고 검증까지 마친 자동화 |
| Fable 5.2 | 여러 파일에 걸친 코드 수정 | 직접 검증할 수 있는 지식 조사, Opus 5.6이 계속 막히는 문제 |
| GPT-6.3 Astra | 코드 수정, 업무 자동화 | 긴 PDF 검토, 비용을 가장 낮춰야 하는 일 |

AA가 코딩을 포함한 아홉 가지 평가를 묶어 낸 종합 점수를 Medium끼리 비교하면, 5.6은 5.5보다 14점, Fable 5.2보다 5점 높습니다. 과제 하나를 푸는 데 든 평균 비용은 5.5보다 44% 적고 Fable의 약 3분의 1입니다. 프로그램에 모델을 연결해 쓴 만큼 내는 API 요금으로 계산한 값입니다. 구독으로 쓴다면 이 금액을 내는 대신 5시간 한도와 주간 한도에서 쓴 만큼 차감됩니다.

### 강도를 올려도 그대로인 코딩 점수

강도를 Medium보다 높일 필요가 없다고 본 근거는 [앤트로픽 발표문](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)에 실린 [FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0) 결과입니다. FrontierCode는 여러 모델에 공개 소프트웨어의 코드를 고치게 하고 같은 기준으로 채점하는 시험, 즉 벤치마크입니다. 고친 코드가 제대로 작동하는지, 기존 기능을 망가뜨리지 않았는지, 요청한 범위를 지켰는지 등을 보고 필수 조건을 하나라도 어긴 과제는 0점으로 처리합니다. 나머지 과제에는 부분 점수를 주기 때문에, 점수가 56%여도 100건 중 몇 건을 끝냈는지는 알 수 없습니다.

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

Opus 5.5를 쓸 때는 어려운 코드를 맡기면서 강도를 올릴 이유가 있었습니다. Medium에서 Max로 올리면 점수가 31.4%에서 47.3%로 올랐기 때문입니다. **Opus 5.6은 Medium과 Max가 똑같이 56.0%이고, 비용만 1.35달러에서 12.68달러로 늘어납니다.** Max로 한 번 돌릴 돈이면 Medium으로 아홉 번을 맡길 수 있습니다. 그래프에서 뺀 두 단계 중 High는 55.7%에 1.82달러, 점수가 가장 높은 Xhigh는 57.6%에 3.12달러였습니다.

AA가 [자체 환경에서 진행한 코딩 평가](https://artificialanalysis.ai/evaluations/frontiercode-2-0)에서도 강도를 올렸을 때 점수가 뚜렷하게 오르지 않았습니다. [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6)은 Low 54.3%, [Medium 52.9%](https://artificialanalysis.ai/models/comparisons), High와 Xhigh 53.2%, Max 50.9%였습니다. 앤트로픽과 시험 환경이 달라 두 곳의 점수끼리는 비교하지 않았습니다.

점수만 보면 Low도 Medium에 뒤지지 않고 비용은 더 적습니다. 그래도 Medium에서 시작하라고 권하는 이유는, 이 점수가 여러 과제의 평균이라 내가 맡긴 일에서 Low가 더 자주 틀리는지는 알려 주지 않기 때문입니다. [Claude Code 공식 문서](https://code.claude.com/docs/en/model-config)도 새 기능 구현처럼 범위가 분명한 일상 개발에 Medium을, 이름 바꾸기처럼 사람이 결과를 매번 확인하는 작은 수정에 Low를 권합니다. 같은 문서는 기존 코드의 버그 수정에 High를 권하지만, 앞의 두 평가에서는 High의 점수가 Medium보다 뚜렷하게 높지 않았습니다. 버그 수정도 Medium으로 먼저 맡기고, 확인을 빠뜨렸을 때 High로 올리면 됩니다.

### Claude Code를 업데이트한 뒤 확인할 설정

Claude Code 2.1.354부터 대부분의 요금제에서 기본 Opus가 5.6으로 바뀌었습니다. [변경 기록](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)에 따르면 5.5에 저장해 둔 추론 강도는 넘어오지 않습니다. 5.5를 Xhigh로 쓰던 사람도 업데이트하면 Medium에서 시작하니, 예전 값으로 되돌리기 전에 평소 하던 작업을 Medium으로 먼저 맡겨 보세요.

프로젝트 설정 파일에 직접 적어 둔 값은 이렇게 초기화되지 않습니다. 업데이트한 뒤 변경 기록과 [설정 문서](https://code.claude.com/docs/en/model-config)를 바탕으로 아래 네 가지를 확인하세요.

- **현재 강도:** `/effort status`를 입력하면 지금 적용된 강도가 나옵니다.
- **프로젝트 설정:** 프로젝트의 `.claude/settings.json`에 `effortLevel`을 적어 두었다면 5.6에도 그 값이 적용됩니다. 5.5에 맞춰 `xhigh`로 고정했던 프로젝트는 그 줄을 지우거나 `medium`으로 바꿉니다. 환경변수 `CLAUDE_CODE_EFFORT_LEVEL`을 지정했다면 그 값이 가장 먼저 적용됩니다.
- **모델 지정:** 계정에 저장한 5.5 선택은 5.6으로 옮겨지고, 설정 파일에 적은 모델 ID는 그대로 남습니다. 5.5로 돌아가려면 `/model claude-opus-5-5`를 입력합니다.
- **회사 계정:** Enterprise에서는 관리자가 새 모델을 허용해야 쓸 수 있습니다.

Medium으로 맡긴 결과가 틀렸다면 Claude가 무엇을 빠뜨렸는지부터 봅니다. 앤트로픽은 [모델과 강도를 고르는 안내 글](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code)에서 파일을 건너뛰었거나, 테스트를 돌리지 않았거나, 고치다 중간에 멈췄을 때 강도를 올리라고 설명합니다. 필요한 내용을 다 알고 제대로 시도했는데도 틀렸다면 더 큰 모델로 바꾸라고 합니다. 5.6이 나오기 전인 7월에 쓴 안내라 모델을 바꾸라는 조언은 지금 점수와 함께 봐야 합니다. 한 단계 위인 Fable 5.2보다 Opus 5.6의 코딩 점수가 높기 때문입니다. 모델을 바꾸기 전에 요청에 빠진 조건이 없는지 먼저 보세요.

강도를 올릴 때는 `/effort`를 열어 단계를 고른 뒤 `s`를 누르면 이번 세션에만 적용됩니다. Enter를 누르면 그 값이 저장돼 다음 작업도 같은 강도로 시작합니다. 어려운 버그 하나에만 Xhigh를 쓰려면 `s`를 누르세요. 단계별 차이는 [Claude 모델 비교와 Effort](https://dop3n.tistory.com/entry/Claude-모델-비교-및-Effort)에 정리해 두었습니다.

작업 중에 이전 모델이 대신 답할 때도 있습니다. 생물학, 보안, 암호 해독, LLM 사전학습 연구와 관련된 일부 요청은 안전장치가 이전 모델로 넘기기 때문입니다. [앤트로픽은](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 관련 없는 작업이 함께 걸리는 경우도 있다고 밝혔습니다.

API로 돌리는 자동화는 모델 ID를 5.6으로 바꾸기 전에 확인할 것이 있습니다. [앤트로픽의 이전 안내](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)에 따르면 ID만 바꾼 요청은 오류로 끝날 수 있습니다. 5.5에서 옮긴다면 데이터를 30일 동안 보관하는 조건에 맞는지, 코드가 이전 대화를 고쳐서 다시 보내는지 먼저 확인하세요.

### 100건 중 6건을 더 틀리면 사라지는 Low의 이득

Low로 내려서 돈을 아낄 수 있는지는 다시 맡기는 횟수에 달려 있습니다. API 단가는 5.5와 5.6이 똑같이 100만 토큰당 입력 4달러, 출력 20달러입니다. 토큰은 AI가 글을 나눠 처리하는 단위입니다. 같은 수정을 한 번 더 맡기면 토큰도 한 번 더 쓰므로, 단가가 같아도 일을 끝내는 데 드는 돈은 달라집니다.

앞의 그래프에서 5.6 Low는 Medium보다 한 번에 7센트 저렴합니다. 코드 수정 100건을 한 번씩 맡기면 Low는 128달러, Medium은 135달러입니다. 이제 Medium은 100건을 모두 통과하고, Low는 몇 건이 테스트에서 떨어져 Medium으로 한 번씩 다시 맡겼다고 가정해 보겠습니다. 다시 맡긴 수정이 5건이면 총 134.75달러로 아직 Low가 저렴합니다. **6건이 되면 136.10달러로, 처음부터 Medium에 맡긴 것보다 비싸집니다.** Medium에서도 떨어지는 수정이 있다면 두 강도의 실패 건수 차이로 보면 됩니다. Low가 5건까지 더 틀리는 동안은 Low가, 6건부터는 Medium이 저렴합니다.

공개된 점수로는 Low가 실제로 더 자주 떨어지는지 알 수 없습니다. 오타나 이름 바꾸기처럼 틀릴 일이 드문 수정은 Low에 맡겨도 손해 볼 가능성이 작고, 여러 파일을 함께 고치는 일은 실패 건수를 세어 본 뒤 내리는 것이 안전합니다.

5.5를 남겨 둘지도 같은 방법으로 따져 볼 수 있습니다. 그래프에서 가장 저렴한 설정은 한 번에 0.75달러인 5.5 Low입니다. 100건을 여기에 먼저 맡기고 떨어진 것만 5.6 Medium으로 넘긴다고 해 보겠습니다. 44건을 넘기면 총 134.40달러로 아직 저렴하고, 45건이면 135.75달러로 뒤집힙니다. 단순한 수정만 모아 돌리는 자동화라면 남겨 둘 수 있습니다. 대신 코딩 점수가 14.8%에 그친 설정이니 실제로 몇 건이 떨어지는지 세어 봐야 합니다. 5.5를 Medium으로 쓰고 있었다면 한 건도 다시 맡기지 않아도 170달러가 들어, 비용 때문에 남겨 둘 이유는 없습니다.

두 계산은 앤트로픽이 공개한 평균 비용이 매번 똑같이 들고, 한 번 다시 맡기면 통과한다고 가정한 예시입니다. 실제 실패 횟수는 맡기는 코드마다 다릅니다. 직접 비교하려면 같은 버전의 코드에서 시작해 두 설정에 같은 수정을 맡기고 동일한 테스트를 돌리세요. 그다음 **실패한 시도까지 포함한 총비용을 테스트에 통과한 작업 수로 나누면** 한 건을 끝내는 데 얼마가 들었는지 나옵니다.

### 테스트가 버그를 놓치면 틀어지는 비용 계산

한 건당 비용을 제대로 구하려면 테스트가 틀린 코드를 걸러 줘야 합니다. 12월 23일 수정된 [tomlkit의 버그](https://github.com/python-poetry/tomlkit/commit/3cbff92ce475dbf130bfd15ca4bb5609fac9d70d)는 그러지 못한 사례입니다. tomlkit은 설정 파일의 주석과 줄 모양을 살린 채 값을 고쳐 주는 파이썬 라이브러리입니다. 아래 코드는 포트 번호 목록 끝에 9000을 추가합니다.

```python
import tomlkit

doc = tomlkit.parse("ports = [\n    8000, 8001,  # dev\n]\n")
doc["ports"].append(9000)

print(doc.as_string())
print(tomlkit.parse(doc.as_string())["ports"])
```

12월 25일 기준 최신 배포판인 0.15.3에서 실행한 결과입니다.

```text
ports = [
    8000, 8001,  # dev 9000,
]

[8000, 8001]
```

9000이 주석 안으로 들어가서 파일을 다시 읽으면 8000과 8001만 남습니다. 오류 메시지도 뜨지 않습니다. 수정 직전 코드로 저장소의 기존 테스트를 돌려 보니, 별도 자료가 필요한 파일 하나를 뺀 852개가 모두 통과했습니다. 이 버그를 겨냥해 값을 추가한 파일을 다시 읽어 보는 검사를 만들자 52개 중 44개가 실패했습니다. 수정된 코드는 52개를 모두 통과했습니다. 이 재현은 글을 준비하면서 Claude가 실행했으며 모델 성능 비교에는 쓰지 않았습니다.

AI에게 이 버그를 맡기고 기존 테스트만 돌렸다면, 아무것도 고치지 않은 답까지 통과로 셌을 것입니다. 통과한 작업 수가 부풀면 한 건당 비용은 실제보다 저렴해 보입니다. 그래서 모델이나 강도를 비교하려면 **아직 고치지 않은 코드에서 실패하는 테스트부터 만들어야 합니다.** 수정을 맡길 때 그 테스트를 함께 주면 Claude도 고친 결과를 스스로 확인할 수 있습니다.

### Fable 5.2를 넘어선 종합 점수

코딩 말고 다른 일도 맡긴다면 AA의 [종합 지수 5.1](https://artificialanalysis.ai/methodology/intelligence-benchmarking)을 함께 봅니다. 앞에서 말한 아홉 가지 평가에는 업무와 과학 문제도 들어 있습니다. 아래는 12월 22일에 확인한 종합 점수와 과제당 평균 비용입니다.

| 추론 강도 | Opus 5.6 | Opus 5.5 | Fable 5.2 |
|---|---:|---:|---:|
| Medium | **59점 · $1.62** | 45점 · $2.91 | 54점 · $4.61 |
| Xhigh | **62점 · $3.48** | 54점 · $7.40 | 59점 · $18.26 |
| Max | **65점 · $11.56** | 55점 · $12.22 | 62점 · $32.63 |

[Opus 5.6](https://artificialanalysis.ai/models/comparisons) · [Opus 5.5와 Fable 5.2](https://artificialanalysis.ai/providers/anthropic)

Fable 5.2는 앤트로픽의 최상위 모델인데도 세 강도 모두 Opus 5.6보다 점수가 낮고, 비용은 Opus 5.6의 2.8~5.2배였습니다. 같은 59점을 받는 데 Opus 5.6은 Low에서 1.44달러, Medium에서 1.62달러를 썼고 GPT-6.3 Astra는 Xhigh에서 3.37달러, Fable 5.2는 Xhigh에서 18.26달러를 썼습니다.

[12월 20일에 올린 AI 모델 총정리](https://dop3n.tistory.com/entry/2026%EB%85%84-AI-%EB%AA%A8%EB%8D%B8-%EC%B4%9D%EC%A0%95%EB%A6%AC-GPT%C2%B7Claude%C2%B7Gemini-%EC%88%9C%EC%9C%84%EC%99%80-%EC%9E%91%EC%97%85%EB%B3%84-%EC%B6%94%EC%B2%9C)에서는 여러 파일에 걸친 코드 수정에 Fable 5.2를 추천했습니다. 새 점수와 비용을 보면 이 일도 Opus 5.6에 먼저 맡기는 것이 낫습니다. 이 글에서 비교한 코딩 점수 중 Fable이 Opus 5.6보다 높은 항목은 없었습니다. Fable은 Opus가 같은 문제에서 계속 막힐 때 다른 풀이를 받아 보거나, 뒤에서 볼 지식 조사에 쓰면 됩니다. Pro 요금제에서는 구독료와 별도로 [사용 크레딧](https://claude.com/pricing)을 사야 Fable을 쓸 수 있으니 먼저 꺼낼 이유가 더 적습니다. Opus 5.6은 Pro 구독에 포함되고, 한국에서 본 Pro의 월 결제 가격은 부가세를 포함해 22달러입니다.

종합 점수는 코딩 점수와 달리 강도를 Medium보다 높이면 함께 올랐습니다. Medium에서 Xhigh로 올리면 3점이 오르고 평균 비용은 두 배를 넘습니다. 코딩 밖의 일을 Medium으로 맡겼는데 결과가 모자랐다면 그때 Xhigh를 써 보세요.

### 긴 PDF 검토에는 Astra 유지

GPT-6.3 Astra를 쓰고 있다면 전부 옮길 필요는 없습니다. Astra Medium은 과제당 1.20달러로 Opus 5.6 Low의 1.44달러보다 저렴합니다. 종합 점수는 54점으로 5점 낮지만, 긴 PDF 검토에서는 같은 Medium의 Opus 5.6보다 높습니다. AA의 작업별 점수를 보면 어떤 일을 남길지 정할 수 있습니다.

아래 표도 12월 22일에 확인한 값입니다. Opus 두 모델은 강도를 Max로 두고 쟀고, Astra는 AA 페이지에 Persistent로 표시된 결과입니다. 마지막 줄의 오답 비율만 낮을수록 좋습니다.

| 평가한 작업 | Opus 5.6 | Opus 5.5 | GPT-6.3 Astra |
|---|---:|---:|---:|
| 기존 코드 수정 (FrontierCode-AA 2.0) | **50.9%** | 46.9% | 48.1% |
| 터미널 작업 (Terminal-Bench 4.1) | **73.2%** | 59.1% | 63.6% |
| 업무 자동화 (AutomationBench-AA) | **91.8%** | 64.7% | 84.5% |
| 긴 업무용 PDF 검토 (GDP.pdf) | 42.0% | 39.4% | **47.8%** |
| 지식 문제 정답 (AA-Omniscience) | **76.2%** | 65.5% | 66.2% |
| 지식 문제 오답 | **7.4%** | 17.4% | 22.4% |

[Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6) · [Opus 5.5](https://artificialanalysis.ai/models/claude-opus-5-5) · [GPT-6.3 Astra](https://artificialanalysis.ai/models/gpt-6-3-astra)

[둘 다 Medium으로 평가한 결과](https://artificialanalysis.ai/models/comparisons)에서도 앞서는 쪽은 같습니다. 코드 수정은 Opus 5.6이 52.9%, Astra가 44.8%였고 업무 자동화는 각각 82.1%, 71.3%였습니다. 긴 PDF 검토에서는 Astra가 45.2%로 Opus 5.6의 41.0%보다 높았습니다.

PDF 검토는 채점 기준을 모두 충족해야 통과로 치는 평가라 가장 높은 Astra도 절반을 넘지 못했습니다. 계약서나 보고서에서 숫자를 뽑는다면 어느 모델을 쓰든 쪽수를 함께 받아 [원문과 대조](https://dop3n.tistory.com/entry/ai-pdf-summary-verification)해야 합니다.

두 Opus의 차이가 가장 큰 작업은 업무 자동화입니다. 메일과 스프레드시트, 업무 관리 앱을 오가며 맡긴 일을 끝내는지 보고, 바꾸면 안 되는 기록을 건드린 과제는 0점으로 처리합니다. 여기서 5.6이 5.5보다 27.1%포인트 높았습니다. 터미널 작업에서도 AA 점수는 14%포인트 벌어졌지만 앤트로픽이 잰 결과는 73.0%와 69.2%로 4%포인트가 채 되지 않습니다. 시험 환경에 따라 차이가 크니, 터미널 작업이 많다면 평소 하던 일로 두 모델을 비교해 보세요.

지식 문제에서 5.6은 5.5보다 **정답이 늘고 오답은 17.4%에서 7.4%로 줄었습니다.** 정답을 내지 못한 23.8% 중 30.95%를 틀리게 답해 전체 문항으로는 약 7.4%입니다. 12월 20일 총정리에서 확인한 Fable 5.2는 정답률이 79%로 조금 더 높은 대신 오답이 12%였고, Gemini 4 Carbon은 정답률이 58%인 대신 오답이 5%에 그쳤습니다. 받은 답을 직접 검증할 수 있다면 Fable을, 틀린 답이 섞이면 곤란하면 Carbon을, 정답을 많이 얻으면서 오답도 줄이려면 Opus 5.6을 고르면 됩니다.

### 같은 정원을 맡겼을 때 달라진 결과물

대시보드나 웹페이지를 만드는 일이라면 결과 화면도 직접 비교해 보는 것이 좋습니다. 앤트로픽은 [발표문](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)에서 두 모델에 같은 정원의 재배 계획을 Claude Sheets로 만들게 했습니다. 몇 주 차인지 입력하면 그때 심고 거둘 작물이 그림에 나타납니다.

{{media:garden-compare}}

앤트로픽이 고른 28주 차 화면을 보면 두 모델 모두 호박을 거둘 때라고 안내합니다. 5.5에도 나무와 연못이 있지만 호박밭을 뺀 나머지 밭은 노란 무늬로만 채웠습니다. 5.6은 나머지 밭도 초록 잎과 꽃으로 채우고 단풍 든 나무와 온실을 더했습니다.

앤트로픽이 함께 공개한 공간 이해 시험에서도 차이가 났습니다. 도면을 보고 부품을 설계하는 BenchCAD 2.1 점수가 65.3%에서 91.4%로 올랐습니다. 화면을 보며 마우스로 144조각 퍼즐을 맞추는 시험에서는 Opus 5.6이 다섯 번 모두 13~17분 만에 끝냈고, 5.5는 제한 시간 안에 한 번도 완성하지 못했습니다.

### 1월 4일까지 절반만 차감되는 사용량

5.6으로 바꿔 볼 생각이라면 연말 행사 기간이 시험해 보기 좋습니다. 유료 요금제에서는 한국 시간으로 **12월 22일 오전 4시부터 2027년 1월 4일 오전 9시까지** 사용량이 절반만 차감됩니다. 5시간 한도와 주간 한도에 자동으로 적용됩니다. 5시간 한도가 없는 인증 Ultra 계정은 주간 한도에만 적용됩니다. 이미 쓴 양은 그대로 남습니다. [행사 안내](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)

| 혜택 | 대상 | 기한 (한국 시간) |
|---|---|---|
| 사용량 절반 차감 | 12월 22일 오전 3시 전에 만든 Pro·Max·Ultra 계정, Team과 좌석제 Enterprise 조직 | 1월 4일 오전 9시 |
| 한도 초기화 1회 | 12월 22일 오전 3시 전에 시작한 요금제와 그 전에 추가한 좌석 | 12월 25일 오후 4시 59분 |

한도 초기화는 12월 25일 오후 4시 59분까지 설정의 사용량 메뉴에서 직접 눌러야 합니다. 그 뒤에 읽고 있다면 사용량 절반 차감만 받을 수 있습니다. 계정이 12월 22일 오전 3시 전에 있었다면 행사 중에 유료로 가입해도 사용량 혜택을 받습니다. 앤트로픽이 신규 가입자 대상 혜택을 먼저 마감할 수 있으니 결제하기 전에 행사 안내를 확인하세요.

무료 계정과 API, 별도로 산 사용 크레딧, 사용량제 Enterprise는 대상에서 빠집니다. HIPAA 설정을 켠 조직과 정부 기관, 공립학교, 공립대학의 Enterprise도 제외됩니다. 무료 계정에서도 쓸 수 있는 Sonnet 5.6으로 충분한 일은 [Claude Sonnet 5.6 비교 글](https://dop3n.tistory.com/entry/Claude-Sonnet-56-vs-Sonnet-55-vs-Opus-56-%EB%AC%B4%EB%A3%8C-%ED%81%B4%EB%A1%9C%EB%93%9C%EB%A1%9C-%EC%B6%A9%EB%B6%84%ED%95%9C-%EC%9D%BC)에서 따로 다룹니다.

### 참고 자료

이 글은 AI의 도움을 받아 앤트로픽과 AA의 공개 평가를 비교했습니다. AA 점수와 비용은 12월 22일에 확인한 값이고, 12월 25일에 Claude Code 설정 안내와 재시도 비용 계산, tomlkit 재현 결과를 더했습니다.

- 앤트로픽 [Opus 5.6과 Sonnet 5.6 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [클로드 앱 변경 기록](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6) · [Claude Code 변경 기록](https://github.com/anthropics/claude-code/releases/tag/v2.1.354) · [요금제](https://claude.com/pricing) · [연말 행사 안내](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)
- Artificial Analysis [모델 비교](https://artificialanalysis.ai/models/comparisons) · [Opus 5.6](https://artificialanalysis.ai/models/claude-opus-5-6) · [Opus 5.5](https://artificialanalysis.ai/models/claude-opus-5-5) · [GPT-6.3 Astra](https://artificialanalysis.ai/models/gpt-6-3-astra) · [코드 수정 평가](https://artificialanalysis.ai/evaluations/frontiercode-2-0) · [평가 방법](https://artificialanalysis.ai/methodology/intelligence-benchmarking)
- Cognition [FrontierCode 2.0 채점 방식](https://cognition.com/blog/frontier-code-2.0)
- Claude Code [모델과 강도 설정 문서](https://code.claude.com/docs/en/model-config) · [모델과 강도 고르기](https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code) · Claude API [Opus 5.6 이전 안내](https://platform.claude.com/docs/en/models/opus-5-6/migration-guide)
- tomlkit [버그 수정 커밋](https://github.com/python-poetry/tomlkit/commit/3cbff92ce475dbf130bfd15ca4bb5609fac9d70d)
