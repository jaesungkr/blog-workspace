# Gemini Helium vs Hydrogen·Sonnet 5.5·GPT-6.1 Terra, AI 모델 가격과 성능 비교

Gemini Helium은 회의록을 정리하거나 프로그램 오류를 고칠 때 쓰는 구글의 AI 모델입니다. 두 일을 함께 맡긴다면 Helium을 추천합니다. 기존 Gemini Hydrogen과 API 단가가 같고, 독립 기관의 종합 평가에서 과제당 평균 3분을 덜 썼습니다.

회의록 한 건에서 담당자와 마감일을 뽑을 때는 채팅창에 내용을 붙여 넣으면 됩니다. 매일 여러 팀의 회의록을 모아 업무 목록을 만든다면 프로그램에서 AI를 불러 쓰는 API가 편합니다.

### 회의록 1천 건을 정리할 때 드는 API 비용

구글의 두 모델에 앤트로픽의 Claude Sonnet 5.5와 오픈AI의 GPT-6.1 Terra를 더해 계산했습니다. AI가 글을 나눠 읽는 단위를 토큰이라고 합니다. 회의록과 지시문은 입력으로, 답변과 요금이 붙는 추론 과정은 출력으로 계산합니다.

한 건에 입력 1만 토큰, 출력 1천 토큰을 쓴다고 가정했습니다. 1천 건이면 입력 단가의 10배에 출력 단가를 한 번 더합니다. 아래는 2026년 12월 20일 한국 시간 기준으로 캐시와 일괄 처리 할인을 제외한 일반 텍스트 요금입니다. 단가는 100만 토큰 기준이며 금액은 미국 달러입니다.

| 모델 | 입력 | 출력 | 1천 건 예상액 |
|---|---:|---:|---:|
| [Gemini Helium](https://ai.google.dev/gemini-api/docs/pricing) | $1.50 | $7.50 | $22.50 |
| [Gemini Hydrogen](https://ai.google.dev/gemini-api/docs/pricing#gemini-4-hydrogen) | $1.50 | $7.50 | $22.50 |
| [Claude Sonnet 5.5](https://www.anthropic.com/claude-sonnet-5-5) | $2.00 | $10.00 | $30.00 |
| [GPT-6.1 Terra](https://developers.openai.com/api/docs/models) | $1.00 | $5.00 | $15.00 |

**입출력 토큰 수가 같으면 Terra가 가장 저렴합니다.** 실제로는 같은 회의록을 읽어도 모델마다 토큰을 나누는 방식과 답을 내기까지 쓰는 토큰 수가 다릅니다.

[여러 파일의 코드를 고칠 때](https://dop3n.tistory.com/entry/AI에게-코딩을-맡겼는데-왜-더-피곤할까)는 같은 파일을 몇 번 다시 읽는지도 비용에 영향을 줍니다. [구글의 내부 코딩 시험](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)에서 Helium은 Hydrogen보다 파일을 반복해서 읽는 횟수가 54% 적었습니다.

답을 내기 전에 얼마나 깊이 생각할지를 정하는 추론 강도에 따라서도 비용이 달라집니다. 구글이 두 모델 모두 중간(medium)으로 설정했을 때 Helium의 예상 비용은 20~30% 낮았습니다.

### 문서 업무는 Helium, 터미널은 Sonnet 5.5

프로그램 오류를 고치려면 문제가 생긴 파일을 찾아 수정한 뒤 터미널에서 명령어를 실행해 결과를 확인합니다. [구글 딥마인드의 비교표](https://deepmind.google/models/model-cards/gemini-helium/)에는 이 두 작업을 따로 평가한 결과가 있습니다.

SWE-sweep은 프로젝트 안에서 오류를 찾아 고친 정도를 세부 작업별로 가중치를 두어 채점합니다. Terminal-Bench 4.1은 터미널에서 문제를 해결한 비율을, Agents’ Last Exam 1.1은 문서 작성 등 업무 결과물이 채점 기준을 얼마나 충족했는지를 보여 줍니다. 각 행에서 점수가 높을수록 좋습니다.

| 평가 | Helium | Hydrogen | Sonnet 5.5 | Terra |
|---|---:|---:|---:|---:|
| SWE-sweep · mini-SWE | 9.1% | 5.3% | 6.1% | 6.2% |
| Terminal-Bench 4.1 | 60.0% | 59.7% | 63.9% | 53.3% |
| Agents’ Last Exam 1.1 | 74.3% | 67.3% | 68.8% | 65.0% |

**문서 등 업무 평가에서 Helium은 Hydrogen보다 7.0%포인트 앞섰습니다.** 구글이 네 모델 모두에 같은 실행 도구(ALE-Claw)와 5시간의 제한을 두고 122개 과제를 채점했습니다. Hydrogen은 high, Sonnet과 Terra는 xhigh를 썼습니다. [평가 방법서](https://deepmind.google/models/evals-methodology/gemini-helium)는 Helium의 경우 가장 좋은 점수를 낸 설정을 쓴다는 원칙만 밝힙니다.

코드 수정 평가에서는 네 모델이 같은 도구(mini-SWE)로 100개 과제를 풀었습니다. Helium은 구글이 과제당 한 번씩 실행했고, 나머지 세 모델의 최대 추론 설정 결과는 공개 순위표에서 가져왔습니다. [구글의 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)에 따르면 두 Gemini의 추론 강도는 모두 xhigh였습니다. 같은 문제를 여러 AI에 나눠 맡기는 Antigravity CLI로 도구를 바꾸자 Helium 18.9%, Hydrogen 13.5%로 두 모델의 점수가 모두 올랐습니다.

터미널에서는 **Sonnet 5.5가 Helium보다 3.9%포인트 앞섰습니다.** 구글은 두 Gemini를 Antigravity CLI로 과제당 다섯 번 실행해 평균을 냈습니다. Sonnet은 Claude Code, Terra는 Codex로 실행한 공식 순위표 점수입니다. 구글은 각 모델에서 점수가 가장 높은 추론 설정을 우선했고, 이 항목의 모델별 설정명은 따로 밝히지 않았습니다. 모두 규칙을 어긴 시도를 0점으로 처리했으며, 이 비교에는 명령을 실행하는 도구의 차이도 반영돼 있습니다.

### 한 시간에 끝낼 수 있는 작업 수

AI가 초당 몇 토큰을 쓰는지만으로는 코드 수정이 언제 끝날지 알기 어렵습니다. 파일을 읽고 명령을 실행하는 시간까지 포함해야 다음 작업을 언제 시작할지 가늠할 수 있습니다.

독립 평가 기관 Artificial Analysis(AA)는 코딩과 문서 처리 등 9개 평가를 종합한 지수 5.1과 함께 과제당 평균 시간과 비용을 공개합니다. 아래는 각 모델의 최고 추론 단계에서 얻은 결과입니다. 종합 점수는 높을수록 좋습니다.

| 모델과 추론 설정 | 종합 점수 | 초당 출력 토큰 | 한 건당 시간 · 비용 |
|---|---:|---:|---:|
| [Helium xhigh](https://artificialanalysis.ai/models/gemini-helium) | 55 | 247 | 11.2분 · $3.80 |
| [Hydrogen xhigh](https://artificialanalysis.ai/models/gemini-4-hydrogen) | 50 | 198 | 14.2분 · $3.61 |
| [Sonnet 5.5 max](https://artificialanalysis.ai/models/claude-sonnet-5-5) | 52 | 149 | 39.0분 · $12.25 |
| [Terra max](https://artificialanalysis.ai/models/gpt-6-1-terra) | 47 | 53 | 21.1분 · $1.08 |

Sonnet은 AA가 ‘Default Fallback’으로 표시한 기본 대체 설정을 허용한 결과입니다. 모델별 최고 단계에서 쓰는 연산량은 서로 다릅니다.

이 평가에서 Helium은 Hydrogen보다 한 건에 3분 덜 걸렸고 비용은 0.19달러 더 들었습니다. 구글이 중간 강도로 코딩을 맡겼을 때와 달리, 여러 업무를 최고 강도로 풀게 하자 비용 순서가 바뀌었습니다.

한 번에 한 건씩 쉬지 않고 처리한다고 가정해 60분을 평균 시간으로 나누면 **Helium은 시간당 약 5.4건, Terra는 약 2.8건**입니다. 이와 비슷한 작업을 밤새 처리해도 된다면 건당 비용이 낮은 Terra가 유리하고, 앞선 작업이 끝나야 다음 요청을 보낼 수 있는 서비스라면 Helium으로 대기 시간을 줄일 수 있습니다. 여러 건을 동시에 보낼 때는 계정별 요청 한도에 따라 처리량이 달라집니다.

### 한국에서 Gemini Helium을 쓰는 방법

구글은 [12월 18일 Helium을 공개](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/)하고 앱과 API에 순차적으로 적용하기 시작했습니다. [한국에서 지원하는 Gemini 웹 앱](https://support.google.com/gemini/answer/13575153?hl=ko)에서 무료 계정으로 일반 채팅을 하면 Helium과 경량 모델 중 하나를 자동으로 선택합니다. [요금제별 안내](https://support.google.com/gemini/answer/18648722?hl=ko)에 따르면 무료 계정도 태스크 모드에서 Helium을 쓸 수 있고, 일반 채팅에서 직접 선택하려면 Google AI Plus 이상이 필요합니다.

[한국에서 이용할 수 있는 Google AI Studio와 Gemini API](https://aistudio.google.com/docs/available-regions)에서는 [Helium](https://aistudio.google.com/docs/models/gemini-helium)과 [Hydrogen](https://aistudio.google.com/docs/models/gemini-4-hydrogen)을 모두 정식 버전(Stable)으로 제공합니다. Helium을 지정할 때는 `gemini-helium`을 씁니다. [기본 추론 강도](https://aistudio.google.com/docs/whats-new-gemini-helium)는 high입니다. 회의록에서 날짜와 이름만 뽑는 짧은 작업에는 구글이 권하는 minimal로 설정하면 답을 기다리는 시간을 줄일 수 있습니다.

[앤트로픽](https://www.anthropic.com/supported-countries)과 [오픈AI](https://platform.openai.com/docs/supported-countries)도 한국에서 API를 지원합니다. API에서 지정하는 이름은 [`claude-sonnet-5-5`](https://www.anthropic.com/claude-sonnet-5-5)와 [`gpt-6.1-terra`](https://developers.openai.com/api/docs/models/gpt-6.1-terra)입니다. 위 가격표는 두 API의 사용료이며 Claude와 ChatGPT 앱의 월 구독료는 별도입니다.

회의록을 PDF로 받아 처리하던 경우에는 [Hydrogen에서 Helium으로 옮길 때 달라지는 PDF 설정](https://aistudio.google.com/docs/whats-new-gemini-helium#migrate-from-gemini-4-hydrogen)도 확인해야 합니다. Helium은 기본적으로 각 페이지를 288dpi 이미지로 만들어 글자를 읽습니다. PDF에 들어 있는 텍스트를 따로 추출해 이미지와 함께 보내려면 `content_layers`를 `["page_image", "page_text"]`로 설정합니다. 이때 추출한 텍스트에도 토큰 요금이 붙습니다.

### 참고 자료

- 구글 [Helium 발표](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) · [모델 카드](https://deepmind.google/models/model-cards/gemini-helium/) · [평가 방법서 PDF](https://deepmind.google/models/evals-methodology/gemini-helium) · [API 가격](https://ai.google.dev/gemini-api/docs/pricing)
- [Claude Sonnet 5.5 발표](https://www.anthropic.com/claude-sonnet-5-5) · [OpenAI 모델별 가격](https://developers.openai.com/api/docs/models)
- Artificial Analysis [Helium](https://artificialanalysis.ai/models/gemini-helium) · [Hydrogen](https://artificialanalysis.ai/models/gemini-4-hydrogen) · [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Terra](https://artificialanalysis.ai/models/gpt-6-1-terra)
