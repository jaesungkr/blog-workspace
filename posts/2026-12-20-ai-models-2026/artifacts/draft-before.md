# 2026년 AI 모델 총정리, 회의록부터 코딩까지 작업별 추천

AI 모델은 채팅 앱에서 요청을 읽고 답을 만드는 프로그램입니다. 회의 메모에서 결정 사항과 할 일을 추릴 때는 평소 쓰는 앱의 기본 모델로 시작하면 됩니다.

담당자에게 보낼 메일을 쓰기 전에 메모를 붙여 넣고 이렇게 요청해 보세요.

> 회의에서 확정한 일만 담당자별로 정리해 주세요. 기한을 정하지 않은 일은 ‘미정’으로 표시하고, 제안만 나온 안건은 따로 모아 주세요.

그런데 발표자가 화면의 숫자를 가리키며 “이걸로 바꾸죠”라고 했다면 받아쓴 글만으로는 어떤 값을 말했는지 알기 어렵습니다. 이때는 회의 녹화본에서 **발표자의 말과 그때 화면에 나온 숫자**를 함께 확인해야 합니다.

### 12월에 쓸 AI 모델, 작업별 추천

OpenAI의 ChatGPT에서는 GPT를, 앤트로픽의 Claude에서는 소네트(Sonnet), 오퍼스(Opus), 페이블(Fable)을 선택할 수 있습니다. 구글은 앱과 모델에 모두 Gemini라는 이름을 씁니다.

2026년 12월 20일 한국 시간 기준으로 세 회사의 주요 범용 모델 가운데 작업에 필요한 기능을 공식 문서에서 확인한 사례를 골랐습니다. 개발자가 프로그램에서 모델을 불러 쓰는 방식은 API라고 합니다.

| 맡길 일 | 먼저 쓸 모델 | 선택한 이유 |
|---|---|---|
| 메일 초안과 짧은 요약 | [GPT-6.2 Sol](https://help.openai.com/en/articles/20001275-agentic-tools-in-chatgpt) 또는 [Claude Sonnet 5.5](https://www.anthropic.com/claude/sonnet) | Sol은 짧은 답을 바로 받는 Instant를 지원하고, Sonnet은 요청 범위가 분명한 일상 업무에 맞습니다. |
| 녹화한 발표에서 수치 확인 | [GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) | 개발자용 Responses API의 [영상 분석 도구](https://developers.openai.com/api/docs/guides/tools-video-understanding)로 발표자의 말과 화면 변화를 함께 확인할 수 있습니다. |
| 여러 파일에 걸친 오류 수정 | [Claude Opus 5.5](https://www.anthropic.com/claude/opus) 또는 [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 두 모델 모두 개발 도구를 써서 여러 단계에 걸쳐 코드를 고치는 작업에 맞습니다. |
| 여러 보고서의 표와 그래프 대조 | [Gemini 4 Carbon](https://ai.google.dev/gemini-api/docs/models) | PDF와 사무용 문서, 이미지를 함께 읽고 복잡한 내용을 분석합니다. |
| 문의 메일을 건별로 분류하는 자동화 | [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 비슷한 요청을 대량으로 처리할 때 응답 속도와 비용을 고려해 설계한 모델입니다. |

예를 들어 회사에서 쓰는 회의록 프로그램에 Responses API의 영상 분석 도구가 연결돼 있다면, 녹화본을 올리고 “수정하기로 한 금액과 그 말이 나온 시각을 함께 적어 주세요”라고 요청할 수 있습니다. 답변에 적힌 시각으로 이동하면 화면에 나온 금액과 대조하기 쉽습니다.

### AI가 만든 예산표와 전자기기 설계도

3월에 나온 [GPT-5.4](https://openai.com/index/introducing-gpt-5-4/)는 문서와 발표 자료, 스프레드시트를 직접 만들고 수정하는 기능을 강화했습니다. 회의에서 예산이 바뀌었다면 새 금액을 반영해 예산표를 고치고 발표 자료까지 만드는 식입니다.

앤트로픽은 [6월에 Claude Fable 5를 공개하며](https://www.anthropic.com/news/claude-fable-5-mythos-5) 여러 단계가 서로 얽힌 작업에 강하다고 설명했습니다. 11월에는 회로 설계를 바꾸면 기기 외형까지 손봐야 하는 실험을 공개했습니다.

[앤트로픽과 Diode의 실험](https://www.anthropic.com/research/claude-electronics-design)에서 Fable 5.2는 음성 비서 기기를 설계하면서 회로기판에 부품을 어떻게 배치해야 케이스에 들어갈지 따졌습니다. 실제 기기는 Diode가 조립했습니다.

[음성 비서 기기 설계와 조립 사진 보기](https://www.anthropic.com/research/claude-electronics-design)

### 녹화 영상 속 소리까지 읽는 Astra

9월에 [GPT-6 Astra](https://openai.com/index/gpt-6-astra/)가 등장한 뒤 OpenAI는 같은 달에 Sol과 Luna를 추가했습니다. 12월 11일에 공개된 [GPT-6.3 Astra](https://learn.chatgpt.com/docs/whats-new/gpt-63-astra)는 작업에 쓸 수 있는 자료의 범위를 넓혔습니다. OpenAI는 AI로 만든 테니스 경기 영상에서 라켓이 공을 치는 소리와 선수의 움직임을 토대로 공의 궤적을 추정한 [시연](https://openai.com/index/introducing-gpt-6-3-astra/)을 공개했습니다.

### 한국에서 쓸 수 있는 앱과 API

[OpenAI](https://help.openai.com/en/articles/7947663-chatgpt-supported-countries)와 [앤트로픽](https://www.anthropic.com/supported-countries), 구글의 [Gemini 웹 앱](https://support.google.com/gemini/answer/13575153?hl=en)과 [Gemini API](https://ai.google.dev/gemini-api/docs/available-regions)는 모두 한국을 지원합니다. 같은 앱에서도 요금제와 배포 시점에 따라 선택 목록이 달라집니다.

구글은 Gemini 4 Carbon을 처음 발표할 때 일부 보안 기관에만 접근을 허용했습니다. 아래 표에서 Carbon의 발표일과 유료 개발자에게 API를 개방한 날짜가 다른 이유입니다.

날짜는 각 회사가 공지한 2026년 월·일입니다. [구글](https://aistudio.google.com/docs/changelog)이 정식 제공(GA)으로 명시한 날과 [OpenAI](https://developers.openai.com/api/docs/changelog)·앤트로픽이 API 사용을 시작할 수 있다고 알린 날을 구분했습니다. 한국 계정마다 기능이 열린 날짜는 다를 수 있습니다.

| 모델 | 발표일 | API 제공일 | 일반 앱 이용 조건 |
|---|---|---|---|
| [GPT-6.2 Sol](https://openai.com/index/introducing-gpt-6-2-astra-sol/) | 11/17 | 11/17 제공 | ChatGPT Plus·Pro·Enterprise·Edu 등 |
| [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/) | 12/11 | 12/11 제공 | Plus·Pro·Business·Edu·Enterprise 순차 배포 |
| [Claude Sonnet 5.5](https://www.anthropic.com/news/claude-sonnet-5-5) | 9/28 | 9/28 제공 | 무료 포함 |
| [Claude Opus 5.5](https://www.anthropic.com/news/claude-opus-5-5) | 9/22 | 9/22 제공 | Pro·Max·Ultra·Team·Enterprise |
| [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) | 11/9 | 11/9 제공 | Fable 포함 유료 플랜 |
| [Gemini 4 Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/) | 10/28 | 11/10 정식 | [Google AI Ultra](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) |
| [Gemini 4 Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) | 11/18 | 11/18 정식 | Google AI Pro·Ultra |
| [Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) | 12/18 | 12/18 정식 | Gemini 앱 순차 배포 |

기존 프로그램에서 Gemini 4 Argon을 쓰고 있다면 비용을 계산할 때 주의할 점이 있습니다. [구글의 API 문서](https://ai.google.dev/gemini-api/docs/models)에 따르면 12월 15일부터 기존 프로젝트가 `gemini-4-argon`으로 보낸 요청은 Carbon이 처리하고 요금도 Carbon 단가로 계산합니다.

### 내 컴퓨터에서 실행할 공개 모델

회의 자료를 외부 서비스에 올릴 수 없는 환경이라면 모델 파일을 내려받아 직접 실행하는 방법도 있습니다. 공개 모델 중에서는 휴대기기와 PC에 맞춰 여러 크기로 나온 [구글 Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)를 골랐습니다.

구글은 4월 2일 학습 결과를 담은 파일인 **가중치**를 아파치 2.0 라이선스로 공개했습니다. 기기에 맞는 모델과 실행 프로그램을 따로 설치해야 합니다. 회의 녹음을 글로 바꾸는 과정까지 외부 전송을 막아야 한다면 음성 변환도 기기 안에서 처리하는지 확인해야 합니다.

### 참고 자료

- OpenAI [GPT-5.4](https://openai.com/index/introducing-gpt-5-4/) · [GPT-6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/)
- 앤트로픽 [Claude Fable 5.2](https://www.anthropic.com/claude-fable-and-mythos-5-2) · [전자기기 설계 실험](https://www.anthropic.com/research/claude-electronics-design)
- 구글 [Gemini 모델별 지원 형식](https://ai.google.dev/gemini-api/docs/models) · [Gemma 4](https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/)
