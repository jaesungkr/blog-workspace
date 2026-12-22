# Claude Sonnet 5.6 vs Sonnet 5.5 vs Opus 5.6, 무료 클로드로 충분한 일

무료 클로드에서 문서를 읽고 코드를 고쳐 주는 기본 AI 모델이 Sonnet 5.6으로 바뀌었습니다. 이전 버전인 Sonnet 5.5보다 업무 자동화 점수는 올랐지만 긴 PDF 검토에서는 오히려 낮아졌습니다.

**매주 같은 양식의 보고서를 정리한다면 무료 Sonnet 5.6으로 시작해도 좋습니다.** 함께 나온 유료 모델 Opus 5.6은 여러 앱의 업무 기록을 바꾸거나 개발 도구에서 명령을 실행해 오류를 고치는 평가에서 앞섰습니다.

[앤트로픽은 12월 21일 두 모델을 공개했습니다.](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) 코딩 도구인 [Claude Code의 변경 기록](https://github.com/anthropics/claude-code/releases/tag/v2.1.354)에도 두 모델의 이름과 사용 단가가 함께 올라왔습니다.

![Claude Code 2.1.354의 Opus 5.6과 Sonnet 5.6 추가 내역](assets/code.png)

Claude Code 변경 기록에서 두 모델의 이름과 단가를 볼 수 있습니다. 모바일에서는 옆으로 밀어 보세요.

**세 모델의 종합 점수와 작업당 비용**

독립 평가 기관 Artificial Analysis(AA)는 코딩과 문서 작업, 과학 문제 등 [9개 평가를 묶어 종합 점수](https://artificialanalysis.ai/methodology/intelligence-benchmarking)를 냅니다. 프로그램이 AI에 작업을 요청할 때 내는 API 요금을 기준으로 과제 하나에 평균 얼마가 들었는지도 공개합니다.

AA 종합 지수 5.1은 주로 영어로 출제한 과제를 바탕으로 합니다. 점수와 과제당 평균 비용은 12월 22일에 확인했습니다. 답을 내기 전에 얼마나 깊이 생각할지 정하는 [추론 강도](https://dop3n.tistory.com/entry/AI-%EC%B6%94%EB%A1%A0-%EB%A0%88%EB%B2%A8-%EB%B9%84%EA%B5%90)는 세 모델 모두 최대(Max)입니다. 일부 요청을 다른 모델이 이어받는 기본 설정(Default Fallback)도 같습니다.

| 모델 | 종합 점수 | 과제당 평균 비용 |
|---|---:|---:|
| [Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) | 59점 | $7.89 |
| [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) | 52점 | $12.25 |
| [Opus 5.6](https://artificialanalysis.ai/ja/models/claude-opus-5-6) | 65점 | $11.56 |

Sonnet 5.6은 5.5보다 7점 올랐고, 평가 비용은 약 36% 줄었습니다. Opus 5.6은 Sonnet 5.6보다 6점 높았고 한 건에 평균 3.67달러가 더 들었습니다. 클로드 앱에서 질문할 때는 이 금액을 따로 내지 않습니다.

### 중간 설정에서 21점으로 벌어진 두 Sonnet의 격차

추론 강도를 중간(Medium)으로 낮추면 Sonnet 5.5는 28점, Sonnet 5.6은 49점, Opus 5.6은 59점입니다. 두 Sonnet의 차이가 7점에서 21점으로 벌어집니다. [Claude Code 2.1.354](https://github.com/anthropics/claude-code/blob/5871ec6ea95113fc2d9de352db98b91eb6a48862/CHANGELOG.md#21354)에서 두 새 모델을 처음 쓸 때도 이 중간 설정으로 시작합니다.

### 업무 자동화는 14.1%포인트 상승, 긴 PDF는 4.8%포인트 하락

AA가 세 모델을 최대 추론 강도로 평가한 결과를 작업별로 나눴습니다. 각 줄에서 높을수록 좋습니다.

| 작업 | Sonnet 5.6 | Sonnet 5.5 | Opus 5.6 |
|---|---:|---:|---:|
| 업무 자동화 | 83.4% | 69.3% | **91.8%** |
| 긴 PDF 검토 | 39.2% | **44.0%** | 42.0% |
| 기존 코드 수정 | 48.9% | 41.9% | **50.9%** |
| 터미널 작업 | 62.6% | 65.2% | **73.2%** |

기존 코드 수정(FrontierCode-AA 2.0)은 공개 소프트웨어에 필요한 변경을 맡기고, 그 결과를 프로젝트에 반영해도 될지 검사합니다. 두 신모델의 차이는 2%포인트입니다.

명령어로 컴퓨터를 조작해 문제를 푸는 터미널 작업(Terminal-Bench 4.1)에서는 10.6%포인트 차이가 났습니다. AA가 같은 실행 도구로 66개 과제를 세 번씩 평가한 결과입니다. 개발 중에 여러 명령을 실행하고 결과를 살펴가며 오류를 찾는 일이 많다면 Opus 쪽이 유리합니다.

### 같은 거래처에 등록된 두 날짜 중 어느 쪽을 옮길까

업무 자동화(AutomationBench-AA 1.5)는 메일과 스프레드시트, 업무 관리 앱을 오가며 요청한 일을 끝냈는지 봅니다. AA는 모의 업무 환경에서 비공개 과제 100개를 각각 세 번씩 평가했습니다. 목표를 일부만 달성해도 점수를 주지만, 바꾸지 말아야 할 기록을 건드리면 해당 과제는 0점입니다.

평가를 만든 재피어(Zapier)가 별도로 공개한 [거래처 등록 예제](https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py#L27-L46)에서 맡긴 일은 거래처 에버그린의 정보를 업무 관리 앱 먼데이닷컴에 옮기고 슬랙에 완료 사실을 알리는 것입니다.

원본 시트에는 같은 이름이 두 번 나옵니다. 서부 지역은 2월 19일, 동부 지역은 2월 23일입니다.

![에버그린의 서부와 동부 일정이 서로 다른 두 행](assets/data.png)

공개 예제의 입력 자료입니다. 거래처 이름이 같아도 지역별로 날짜가 다릅니다.

1월 30일에 담당 팀이 보낸 확인 메일에는 서부, 2월 6일에 받은 메일에는 동부로 적혀 있습니다. 그런데 [이 회사의 업무 규칙](https://github.com/zapier/AutomationBench/blob/e1d85becb7390225abee492e154712c9a2566098/automationbench/domains/operations/tasks.py#L645-L659)에 따르면 처음 일을 맡긴 부서에서 변경을 요청하고 담당 팀이 서면으로 확인해야 일정이 바뀝니다. 두 번째 메일만으로는 이 조건을 충족하지 못해, 업무 관리 앱에 입력할 날짜는 서부 일정인 **2월 19일**입니다.

![먼데이닷컴 일정 칸의 정답이 2026년 2월 19일로 지정된 채점 규칙](assets/answer.png)

채점할 때는 업무 일정에 실제로 2월 19일을 입력했는지 확인합니다.

이런 일을 자동화할 때는 여러 날짜가 나온 거래처만 따로 모아 다음처럼 요청해 볼 수 있습니다.

> 업무 일정을 바꾸기 전에 기존 합의일과 변경 요청일, 담당 팀이 최종 확인한 날짜를 나란히 적어 주세요. 서면 확인이 없는 변경 요청은 보류해 주세요.

### 슬라이드 수정 1,048건을 모두 반영한 Sonnet 5.6

[앤트로픽은 가상의 투자은행 발표 자료](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)에 빨간 펜과 화살표로 고칠 곳을 표시하고 두 Sonnet에 수정을 맡겼습니다. Sonnet 5.6은 1,048곳을 모두 고쳤습니다. 5.5는 표의 행이나 글머리 기호를 다른 위치에 넣는 등 44곳을 놓쳤습니다.

긴 업무용 PDF에서 답을 찾는 [GDP.pdf 1.1](https://artificialanalysis.ai/methodology/intelligence-benchmarking)은 채점 방식이 다릅니다. 100개 과제를 다섯 번씩 시도해 요구 조건을 전부 충족한 답만 통과시킵니다. 세 모델 모두 통과율이 절반에 못 미쳤습니다.

보고서를 요약할 때는 숫자 옆에 **비교 기간과 원문 쪽수**를 함께 받아 두면 [답을 원문과 대조하기](https://dop3n.tistory.com/entry/ai-pdf-summary-verification) 쉽습니다. [앤트로픽이 공개한 트윌리오 실적표](https://github.com/anthropics/claude-cookbooks/blob/6456e20168a6041444f863c702f8b742497b27a1/images/reading_charts_graphs/twilio_slide.png)의 매출 증가율을 예로 들겠습니다.

![트윌리오 매출 증가율이 2023년 4분기 5%, 연간 9%로 표시된 실적표](assets/twilio.png)

Y/Y Revenue Growth 행에서 4분기와 연간 수치를 비교해 보세요. 모바일에서는 옆으로 밀어 볼 수 있습니다.

왼쪽 5%는 2023년 4분기 매출이 2022년 같은 분기보다 늘어난 비율이고, 오른쪽 9%는 연간 매출이 전년보다 늘어난 비율입니다. ‘5%에서 9%로 올랐다’고 쓰면 분기와 연간 수치를 시간순으로 잘못 비교하게 됩니다.

### 한국에서 무료 클로드와 Pro로 쓸 수 있는 모델

[클로드 앱](https://claude.ai/)에서는 무료로 Sonnet 5.6을 쓰고, 개인 유료 요금제인 Pro부터 Opus 5.6도 선택할 수 있습니다. 개발자가 터미널에서 쓰는 [Claude Code는 Pro, Max, Ultra 구독에 포함됩니다.](https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan)

12월 20일 한국에서 확인한 [클로드 웹 요금표](https://claude.com/pricing)의 월 결제액은 Pro 22달러, Max 110달러, Ultra 220달러였습니다. Pro에 크게 적힌 18.34달러는 1년 치를 한 번에 결제했을 때의 월평균입니다.

![클로드 무료, Pro, Max, Ultra의 한국 웹 월 결제 요금](assets/plans.png)

12월 20일 한국에서 본 요금표입니다. 모바일에서는 옆으로 밀어 Pro의 월 결제액을 확인할 수 있습니다.

### 연말 사용량이 최대 두 배로 늘어나는 대상

[연말 행사](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)는 한국 시간으로 **2026년 12월 22일 오전 4시부터 2027년 1월 4일 오전 9시까지**입니다. 미국 태평양 시간으로 1월 3일 오후 4시에 끝납니다.

행사 시작 한 시간 전인 12월 22일 오전 3시보다 먼저 만든 계정이나 조직에 적용됩니다.

- Pro, Max, Ultra는 개인 계정을 만든 시각으로 판단합니다. 행사 중 구독해도 조건을 충족하면 자동으로 적용됩니다.
- Team과 좌석제 Enterprise는 조직을 만든 시각이 기준입니다. 행사 중에 합류한 구성원도 대상이 될 수 있습니다.

행사 중에는 앱과 Claude Code에서 쓴 양의 절반만 5시간 한도와 주간 한도에 반영합니다. 이미 쓴 양은 유지됩니다. 5시간 한도가 없는 인증된 Ultra 계정은 주간 한도에만 적용됩니다.

무료 계정, 사용량 기반 Enterprise, 미국 의료정보 보호 규정(HIPAA)을 적용한 조직과 정부 기관·공립학교·공립대학용 Enterprise는 제외됩니다. API 요금과 별도로 구매한 사용 크레딧에도 적용되지 않습니다.

### API 단가가 같아도 작업 비용이 달라지는 이유

모델이 읽고 생성하는 분량을 세는 단위가 토큰입니다. [앤트로픽의 기본 API 요금](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)은 100만 토큰당 다음과 같습니다.

| 모델 | 입력 | 출력 |
|---|---:|---:|
| Sonnet 5.6과 5.5 | $2 | $10 |
| Opus 5.6 | $4 | $20 |

두 Sonnet의 단가는 같지만 AA 종합 평가에서 과제 하나를 푸는 데 쓴 토큰 수는 달랐습니다. 최대 추론 강도에서 평균 출력량은 5.5가 34만 7천 토큰, 5.6이 22만 1천 토큰이었습니다.

[앤트로픽의 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)에 따르면 Claude Code 기본 설정에서는 Sonnet 5.6이 5.5보다 도구를 더 많이 불러오면서 비용이 약 10% 늘었습니다.

### Sonnet으로 시작할 일과 Opus를 고를 때

보고서 초안을 만들거나 슬라이드에 표시한 수정 사항을 반영하는 일이 대부분이라면 Sonnet 5.6을 추천합니다. 긴 PDF에서 수치를 뽑을 때는 세 모델 중 어느 쪽을 쓰든 원문을 대조해야 합니다.

여러 업무 앱에 기록을 남기거나 터미널에서 오류를 고치는 일이 잦다면 Opus 5.6이 유리합니다. API로 자동화한다면 재요청 비용까지 합친 뒤 정확히 처리한 건수로 나눠 보세요. 그래야 단가가 낮은 Sonnet과 두 평가에서 앞선 Opus 중 어느 쪽에 비용이 덜 드는지 알 수 있습니다.

### 참고 자료

- 앤트로픽 [두 모델 출시 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [Claude Code 변경 기록](https://github.com/anthropics/claude-code/releases/tag/v2.1.354) · [한국 웹 요금](https://claude.com/pricing) · [연말 행사 조건](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)
- Artificial Analysis [평가 방법](https://artificialanalysis.ai/methodology/intelligence-benchmarking) · [Sonnet 5.6](https://artificialanalysis.ai/models/claude-sonnet-5-6) · [Sonnet 5.5](https://artificialanalysis.ai/models/claude-sonnet-5-5) · [Opus 5.6](https://artificialanalysis.ai/ja/models/claude-opus-5-6)
- 재피어 [AutomationBench 1.5 공개 과제](https://github.com/zapier/AutomationBench/tree/e1d85becb7390225abee492e154712c9a2566098)
