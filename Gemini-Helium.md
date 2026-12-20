# Gemini Helium 성능과 가격, Hydrogen에서 바꿔도 될까?

Gemini Helium은 구글이 2026년 12월 18일 공개한 AI 모델입니다. API 단가는 한 달 전에 나온 Hydrogen과 같고, 독립 평가에서는 같은 추론 강도로 작업을 21~27% 빨리 끝냈습니다.

Hydrogen을 쓰고 있었다면 Helium으로 바꾸는 쪽을 추천합니다. 다만 **모델 이름만 바꾼다고 요금이 줄지는 않습니다.** 비용을 아끼려면 AI가 답하기 전에 얼마나 깊이 생각할지 정하는 추론 강도도 함께 낮춰야 합니다. PDF를 API로 처리한다면 바뀐 기본 설정도 확인해야 합니다.

### Hydrogen보다 빨라졌지만 요금은 비슷한 이유

두 모델의 API 단가는 입력 100만 토큰당 $1.50, 출력 100만 토큰당 $7.50입니다. 토큰은 AI가 글을 나눠 읽고 쓰는 단위이고, 답을 내기 전에 생각하면서 쓴 토큰도 출력 요금에 들어갑니다. 단가가 같으니 실제 비용은 토큰을 얼마나 쓰는지에 달려 있습니다. [구글 API 가격](https://ai.google.dev/gemini-api/docs/pricing)

독립 평가 기관 Artificial Analysis(AA)는 코딩, 업무, 과학 등 9개 평가를 묶어 종합 점수를 매기고, 과제 하나에 든 평균 시간과 비용도 공개합니다. 점수는 높을수록 좋습니다. 12월 20일에 확인한 결과입니다.

| 추론 강도 | Helium | Hydrogen |
|---|---:|---:|
| medium | 40점 · 3.0분 · $0.91 | 36점 · 4.1분 · $0.90 |
| high (기본값) | 50점 · 6.6분 · $2.28 | 47점 · 9.0분 · $2.17 |
| xhigh | 55점 · 11.2분 · $3.80 | 50점 · 14.2분 · $3.61 |

추론 강도가 같으면 Helium의 점수가 3~5점 높고 시간도 덜 걸립니다. 비용은 거의 같거나 5%쯤 더 듭니다. [Helium 결과](https://artificialanalysis.ai/models/gemini-helium) · [Hydrogen 결과](https://artificialanalysis.ai/models/gemini-4-hydrogen)

비용 차이는 점수가 같은 설정끼리 놓고 볼 때 드러납니다. **Helium high는 Hydrogen xhigh와 같은 50점을 받으면서 시간은 절반 이하, 비용은 37% 적게 들었습니다.** 구글이 출력 토큰을 40% 넘게 줄였다고 발표한 것도 Helium의 기본 설정을 Hydrogen의 최고 점수와 비교한 결과입니다. Hydrogen을 xhigh로 쓰던 작업이라면 Helium high부터 시험해 볼 만합니다. [구글 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)

[AI에게 코딩을 맡길 때](https://dop3n.tistory.com/entry/AI에게-코딩을-맡겼는데-왜-더-피곤할까)는 같은 파일을 몇 번 다시 읽는지도 비용에 영향을 줍니다. 구글은 내부 코딩 시험에서 Helium이 파일을 반복해서 읽는 횟수가 54% 적었고, medium으로 썼을 때 예상 비용이 20~30% 낮았다고 밝혔습니다. 반면 아래에서 소개할 개인 실험에서는 두 모델을 모두 high로 두고 간단한 버그를 고치게 하자 Helium이 26% 더 비쌌습니다. 코딩 비용은 맡기는 작업에 따라 달라질 수 있습니다.

표의 시간은 AI가 답을 만드는 데 걸린 시간이라, 코드를 고친 뒤 테스트가 돌아가는 시간 등은 따로 더해야 합니다. [지난달 Hydrogen 글](https://dop3n.tistory.com/entry/Gemini-4-Hydrogen-%EB%B9%84%EA%B5%90-Claude-Sonnet-55%C2%B7GPT-61-Terra%EC%99%80-%EC%84%B1%EB%8A%A5%C2%B7%EA%B0%80%EA%B2%A9-%EC%B0%A8%EC%9D%B4)에는 Hydrogen xhigh를 54점으로 적었는데, 그 뒤 AA가 평가 구성을 v5.1로 바꾸면서 50점이 됐습니다.

### 업무 메모를 보고서로 정리할 때 medium과 high

회의록 정리에 참고할 만한 실험도 있습니다. 일본 블로그 플랫폼 note에 올라온 글로, Claude Code에서 작동하는 AI가 Helium, Hydrogen과 상위 모델 Neon에 같은 과제를 세 번씩 맡기고 결과를 적었습니다. 그중 하나가 일부러 오류를 넣은 업무 메모로 주간 보고서를 쓰는 과제입니다. [실험 글](https://note.com/iam_lima/n/nc277a7d2d9c8?hl=en)

| 모델과 추론 강도 | 평균 시간 | 한 건당 비용 | 날짜와 안 맞는 요일 |
|---|---:|---:|---|
| Helium medium | 5.6초 | $0.0105 | 3번 중 2번은 본문에서 바로잡지 못함 |
| Helium high | 8.5초 | $0.0168 | 3번 모두 지적 |
| Hydrogen high | 11.1초 | $0.0155 | 3번 모두 지적 |

Helium을 medium으로 낮추면 Hydrogen high보다 32% 저렴했지만 요일 오류를 놓쳤습니다. 같은 보고서를 1천 건 만든다고 단순 계산하면 medium은 약 $10.5, high는 약 $16.8입니다. 이미 지난 일정을 앞으로 할 일처럼 적은 실수는 모든 모델이 반복했습니다. 과제 하나를 세 번씩 돌린 작은 실험이지만, **날짜와 담당자가 중요한 문서라면 high로 쓰고 사람이 한 번 더 확인하는 편이 안전합니다.**

Helium에는 medium보다 가벼운 low와 minimal도 있습니다. 구글은 생각을 거의 하지 않는 minimal을 정보 추출이나 분류처럼 짧은 작업에 권합니다. AA 종합 점수는 21점까지 떨어지므로 정해진 칸에 이름이나 날짜를 옮기는 정도로 쓰는 것이 좋습니다. [추론 강도별 용도](https://aistudio.google.com/docs/whats-new-gemini-helium#understanding-thinking-levels)

Hydrogen보다 나빠진 항목도 있습니다. AA의 지식 문제에서 정답을 맞히지 못했을 때, 모른다고 하지 않고 틀린 답을 내놓은 비율은 high 기준으로 Hydrogen이 9%, Helium이 16%였습니다. 사실을 묻는 질문이라면 출처를 함께 확인해야 합니다.

### 터미널 작업은 Sonnet 5.5, 비용은 GPT-6.1 Terra

비슷한 가격대의 다른 회사 모델과도 비교했습니다. AA 결과는 각 모델을 가장 높은 추론 강도로 돌린 것입니다. 아래 세 평가는 구글이 모델 카드에 실은 수치이며, 모두 높을수록 좋습니다.

| 비교 항목 | Helium | Claude Sonnet 5.5 | GPT-6.1 Terra |
|---|---:|---:|---:|
| 100만 토큰당 입력 · 출력 | $1.50 · $7.50 | $2 · $10 | $1 · $5 |
| AA 종합 점수 | 55 | 52 | 47 |
| AA 과제당 시간 · 비용 | 11.2분 · $3.80 | 39.0분 · $12.25 | 21.1분 · $1.08 |
| 업무 자동화 (AutomationBench 1.5) | 52.0% | 35.0% | 24.0% |
| 코드 오류 찾아 고치기 (SWE-sweep) | 9.1% | 6.1% | 6.2% |
| 터미널 작업 (Terminal-Bench 4.1) | 60.0% | 63.9% | 53.3% |

**여러 단계를 거치는 업무 자동화에서는 Helium이 가장 앞섰습니다.** AutomationBench는 과제 100개를 다섯 번씩 맡겨 다섯 번 모두 성공한 비율을 잽니다. 자동화 서비스 회사 Zapier가 운영하는 공개 순위표의 점수입니다.

명령어를 입력해 프로그램을 실행하고 문제를 해결하는 터미널 작업은 Sonnet 5.5가 3.9%포인트 높았습니다. Helium은 구글의 Antigravity CLI, Sonnet은 Claude Code, Terra는 Codex로 실행했기 때문에 도구의 차이도 섞여 있습니다. SWE-sweep에서는 세 모델이 같은 도구를 썼지만 Helium 점수는 구글이 직접 쟀고, 나머지는 공개 순위표에서 가져왔습니다. [구글 모델 카드](https://deepmind.google/models/model-cards/gemini-helium/) · [평가 방법](https://deepmind.google/models/evals-methodology/gemini-helium)

급하지 않은 일을 싸게 많이 처리하려면 Terra가 낫습니다. AA 과제당 비용이 Helium의 30%도 되지 않습니다. 강도를 모두 high로 맞춰도 Terra는 $0.31로 가장 저렴하고, Sonnet은 $1.98, Helium은 $2.28입니다. 이때 점수는 Helium이 50점, 나머지 두 모델이 38점입니다. 같은 high라도 생각하는 양은 모델마다 다릅니다. [Sonnet 결과](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Terra 결과](https://artificialanalysis.ai/models/gpt-6-1-terra) · [추론 강도를 고르는 기준](https://dop3n.tistory.com/entry/AI-%EC%B6%94%EB%A1%A0-%EB%A0%88%EB%B2%A8-%EB%B9%84%EA%B5%90)

### 긴 문서에 강해졌지만 PDF 설정은 확인

긴 입력을 다루는 능력도 크게 나아졌습니다. GraphWalks는 25만 6천~100만 토큰 분량에 흩어진 연결 관계를 따라가는 시험인데, 구글이 잰 점수가 Hydrogen 58.5%에서 Helium 86.8%로 올랐습니다. Sonnet 5.5는 77.9%, Terra는 76.0%였습니다. 회의록으로 시험한 결과는 아니지만, 몇 달 치 기록을 한꺼번에 넣고 결정이 어떻게 바뀌었는지 찾을 때 시험해 볼 만합니다.

API로 PDF를 보낼 때는 조심해야 합니다. Hydrogen은 PDF 안의 텍스트를 페이지 이미지와 함께 읽었지만, Helium은 기본 설정에서 이미지만 봅니다. 한 개발자가 아주 작은 글씨(4.5pt)로 64자리 문자열을 넣은 PDF를 시험했더니 기본 설정에서는 글자를 잘못 읽었고, 텍스트를 함께 보내자 정확히 읽었습니다. 추론에 쓰는 토큰이 줄어 비용도 $0.159에서 $0.014로 내려갔습니다. [PDF 시험 결과](https://dev.to/aleksei_aleinikov/gemini-helium-explained-opus-55-score-at-31-of-the-cost-thinking-levels-and-the-api-traps-2043)

계약서나 정산표처럼 글자 하나가 중요한 문서라면 `content_layers`를 `["page_image", "page_text"]`로 지정하면 됩니다. 추출한 텍스트에도 입력 요금이 붙습니다. [PDF 설정 안내](https://aistudio.google.com/docs/whats-new-gemini-helium#migrate-from-gemini-4-hydrogen)

### 한국에서 Gemini Helium을 쓰는 방법

회의록 한두 건이라면 Gemini 앱에 붙여 넣으면 됩니다. 매일 여러 건을 자동으로 처리할 때는 프로그램에서 AI를 불러 쓰는 API가 편합니다.

| 이용 방법 | Helium을 쓰는 방식 |
|---|---|
| Gemini 앱 무료 계정 | 채팅에서는 질문에 따라 Helium이나 경량 모델을 자동으로 선택, 태스크 모드에서는 Helium 사용 |
| Google AI Plus 이상 | 채팅에서도 Helium을 직접 선택 |
| Gemini API · Google AI Studio | 모델 이름에 `gemini-helium` 입력, 무료 등급 있음 |

앱에서 Helium을 직접 고르고 사고 수준을 따로 정하지 않으면 ‘낮음’으로 설정됩니다. 복잡한 문서를 맡길 때는 ‘중간’이나 ‘높음’으로 바꿔 주세요. API의 기본값은 high입니다. 회사나 학교 계정은 계약에 따라 쓸 수 있는 모델이 다릅니다. [앱 모델 안내](https://support.google.com/gemini/answer/18648722?hl=ko) · [API 지원 지역](https://aistudio.google.com/docs/available-regions)

**회사 회의록을 API 무료 등급에 넣는 것은 피해야 합니다.** 무료 등급에 보낸 내용은 구글의 제품 개선에 쓰일 수 있고, 유료 등급은 쓰이지 않습니다. 결과를 바로 받지 않아도 된다면 유료 등급의 Batch API로 입출력 단가를 절반으로 줄일 수 있습니다. [등급별 조건과 가격](https://ai.google.dev/gemini-api/docs/pricing)

Hydrogen에서 옮긴다면 쓰던 문서 몇 건을 Helium high와 medium으로 각각 돌려 보세요. medium에서도 날짜와 숫자가 모두 맞으면 강도를 낮춰 비용을 줄이고, 틀린 곳이 나오면 high를 유지하면 됩니다.

### 참고 자료

- 구글 [Helium 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [모델 카드](https://deepmind.google/models/model-cards/gemini-helium/) · [평가 방법서 PDF](https://deepmind.google/models/evals-methodology/gemini-helium) · [개발자 안내](https://aistudio.google.com/docs/whats-new-gemini-helium) · [API 가격](https://ai.google.dev/gemini-api/docs/pricing)
- [Claude Sonnet 5.5 발표](https://www.anthropic.com/claude-sonnet-5-5) · [OpenAI 모델별 가격](https://developers.openai.com/api/docs/models)
- Artificial Analysis [Helium](https://artificialanalysis.ai/models/gemini-helium) · [Hydrogen](https://artificialanalysis.ai/models/gemini-4-hydrogen) · [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Terra](https://artificialanalysis.ai/models/gpt-6-1-terra)
- 사용자 실험 [Helium·Hydrogen·Neon 비교](https://note.com/iam_lima/n/nc277a7d2d9c8?hl=en) · [추론 강도와 PDF 시험](https://dev.to/aleksei_aleinikov/gemini-helium-explained-opus-55-score-at-31-of-the-cost-thinking-levels-and-the-api-traps-2043)
