# Claude Opus 5.6 vs Opus 5.5, 코딩 성능과 작업당 비용 비교


Claude Opus 5.6은 여러 파일에서 오류를 찾아 코드를 고치고 설계도를 읽는 AI 모델입니다. 앤트로픽의 코딩 평가에서 기본 설정 점수가 5.5의 31%에서 56%로 올랐고 API 단가는 그대로입니다.

**여러 파일에 걸친 버그를 고친다면 Opus 5.6을 기본 설정으로 쓰는 걸 추천합니다.** 같은 날 나온 Sonnet 5.6은 입력과 출력 단가가 각각 절반이라 짧은 수정을 자주 맡길 때 유리합니다.

[앤트로픽이 12월 21일 발표한 결과](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)입니다. 코딩은 공개 프로젝트의 코드를 얼마나 잘 고쳤는지, 도면은 그림을 보고 부품 모양과 배치 등을 얼마나 정확히 구현했는지 평가했습니다. 두 점수 모두 높을수록 좋습니다. API는 프로그램에서 AI를 불러 쓰는 방식입니다. 요금은 AI가 읽고 쓰는 단위인 토큰 100만 개당 미국 달러로 표시했습니다.

| 평가 항목 | Opus 5.6 | Opus 5.5 | Sonnet 5.6 |
|---|---:|---:|---:|
| 코딩 기본 설정 | **56%** | 31% | 47% |
| 도면과 3D 설계 | **91.4%** | 65.3% | 82.0% |
| API 입력 | $4 | $4 | $2 |
| API 출력 | $20 | $20 | $10 |

코딩은 FrontierCode 2.0의 Medium, 도면은 도구를 쓴 BenchCAD 2.1의 Max 결과입니다.

### Claude Code의 기본값 Medium과 Xhigh의 차이

[Claude Code 2.1.354 변경 기록](https://github.com/anthropics/claude-code/blob/5871ec6ea95113fc2d9de352db98b91eb6a48862/CHANGELOG.md#L3-L8)에 따르면 대부분의 요금제에서 Opus를 선택하면 5.6이 열립니다. 계정에서 5.5를 골라 뒀다면 5.6으로 바뀝니다. 설정 파일에 모델 ID를 직접 지정했다면 그 값이 유지됩니다. Enterprise에서는 관리자가 먼저 허용해야 합니다.

![Claude Code 변경 기록에서 Opus 5.6과 Sonnet 5.6의 가격과 Medium 설정을 안내하는 네 항목](assets/release.png)

Claude Code 2.1.354에서 새 모델과 기본 추론 강도를 안내합니다. 모바일에서는 좌우로 밀어 읽을 수 있습니다.

답을 내기 전에 얼마나 깊이 검토할지 정하는 옵션을 [추론 강도](https://dop3n.tistory.com/entry/AI-%EC%B6%94%EB%A1%A0-%EB%A0%88%EB%B2%A8-%EB%B9%84%EA%B5%90)라고 합니다. 5.5에서 저장한 강도는 새 모델로 넘어오지 않습니다. Claude Code에서 5.6은 Medium으로 시작하며 `/effort`로 바꿀 수 있습니다.

첫 표의 [FrontierCode 2.0](https://cognition.com/blog/frontier-code-2.0)은 코드가 작동하는지, 테스트가 충분한지, 요청한 범위만 고쳤는지에 각각 비중을 두고 채점합니다. 필수 조건을 하나라도 어기면 0점입니다. **25%포인트 차이**에는 이렇게 매긴 부분 점수도 포함됩니다.

앤트로픽이 추론 강도를 Xhigh로 높였을 때 Opus 5.6은 57.6%, Sonnet 5.6은 52.1%를 받았습니다. 두 모델의 점수 차이는 Medium에서 9%포인트, Xhigh에서 5.5%포인트입니다. [같은 강도라도](https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6) 모델마다 실제 추론량은 달라집니다.

### Opus 5.5로 만든 운동 기록 앱, Low와 Max의 차이

[앤트로픽의 운동 기록 앱 시연](https://claude.dev/blog/spending-your-effort/)에서는 모델을 **Opus 5.5로 고정**하고 추론 강도만 바꿨습니다. 기능을 일일이 지정하지 않고 같은 앱을 만들어 달라고 했습니다.

![Low에서 1분 30초 만에 만든 운동 기록 입력란과 녹색 막대그래프](assets/low.png)

Opus 5.5의 Low 결과입니다. 모바일에서는 옆으로 밀어 주간 운동량을 볼 수 있습니다.

Low에서는 운동 이름과 무게, 횟수를 입력하는 칸 옆에 주간 운동량을 막대그래프로 보여 줍니다. 1분 30초가 걸렸습니다.

![Max에서 67분 만에 만든 운동별 기록과 날짜별 변화 그래프](assets/max.png)

같은 Opus 5.5의 Max 결과입니다. 모바일에서는 옆으로 밀어 기록 변화를 볼 수 있습니다.

67분이 걸린 Max 결과에는 운동 종목과 기간을 고르는 메뉴가 있습니다. 벤치프레스 기록이 몇 달 동안 어떻게 변했는지 따로 볼 수 있습니다. 필요한 기능이 이미 정해져 있다면 처음부터 ‘종목별로 지난 3개월 기록을 보여 주세요’라고 적을 수 있습니다.

### 도면을 보고 부품을 만드는 BenchCAD 평가

[BenchCAD 2.1](https://benchcad.com/)은 도면이나 여러 각도에서 본 그림으로 부품을 만들고 조립하는 일 등을 평가합니다. 예를 들어 아래 그림에서 너트의 윗면만 보면 가운데 구멍이 반대편까지 이어지는지 알기 어렵습니다. 아래쪽에서 본 그림까지 맞춰 봐야 합니다.

![육각 너트의 윗면과 아랫면을 네 방향에서 본 모습](assets/nut.png)

BenchCAD가 공개한 연습용 육각 너트입니다. 가운데 구멍이 반대쪽까지 뚫려 있습니다.

이 그림은 [BenchCAD 제작진이 공개한 예시](https://github.com/BenchCAD/BenchCAD-main/blob/83883c84424389e3f83bdb6c422286335f813088/Vision2Code/test_data/steps/hex_nut_000006_s20260505.png)입니다. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)으로 제공됩니다. 첫 표의 점수는 별도로 마련한 여섯 종류의 과제 100개를 Claude Code에서 평가한 결과입니다.

[앤트로픽의 Opus 5.6 시연](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6)에는 클로드가 화이트보드 그림처럼 그린 공동 텃밭 스케치가 나옵니다. Opus 5.6은 이 그림을 보고 물 주는 일정을 관리하는 앱 시제품을 만들었습니다. 앤트로픽은 5.6이 이전보다 자료를 더 꼼꼼히 읽고 작업 결과를 더 자주 확인한다고 설명합니다.

쇼핑몰 개발이라면 주문 흐름도와 [서로 연결된 파일](https://dop3n.tistory.com/193)을 함께 주고 배송비를 대조해 달라고 요청할 수 있습니다. 흐름도에는 3만 원 이상 무료 배송이라고 적혀 있는데 서버는 3만 원을 초과해야 배송비를 뺀다면 30,001원짜리 주문은 정상으로 보입니다. 이때는 **정확히 30,000원인 주문**에서 화면에 표시된 배송비와 서버가 청구한 배송비가 모두 0원인지 확인해야 합니다.

### Opus 5.6과 GPT-6.3 Astra의 작업별 점수

독립 평가 기관 [Artificial Analysis의 비교표](https://artificialanalysis.ai/models/comparisons)에서 두 모델의 추론 강도를 Xhigh로 맞춘 결과입니다. 터미널 작업은 명령어로 프로그램을 설치하거나 오류를 고치는 일이고, PDF 검토는 긴 업무 문서에서 요구 사항을 모두 충족한 비율입니다.

| Xhigh에서 평가한 작업 | Opus 5.6 | GPT-6.3 Astra |
|---|---:|---:|
| 코드 수정 | **53.2%** | 44.6% |
| 터미널 작업 | **68.7%** | 66.7% |
| 업무용 PDF 검토 | 41.8% | **47.0%** |

여기서 쓴 [FrontierCode-AA 2.0](https://artificialanalysis.ai/evaluations/frontiercode-2-0)은 Artificial Analysis가 자체 환경에서 실행한 평가입니다. 앞에서 본 앤트로픽의 57.6%와는 실행 환경이 다릅니다.

터미널 작업은 Terminal-Bench 4.1, PDF는 [GDP.pdf 1.1](https://artificialanalysis.ai/evaluations/gdp-pdf)로 측정했습니다. PDF에서는 Astra도 절반 넘게 실패했습니다. 보고서에서 금액을 뽑을 때는 원문 쪽수를 함께 받아 대조하는 편이 좋습니다.

### Opus 기본 설정의 건당 비용, 2.91달러에서 1.62달러로

[Artificial Analysis](https://artificialanalysis.ai/models/comparisons)는 코딩과 문서 검토 등 아홉 가지 평가를 종합해 점수를 냅니다. 아래 금액은 각 평가에서 실제로 쓴 토큰에 요금을 적용한 뒤, 평가별 비중을 반영해 계산한 과제 한 건의 평균 비용입니다. [Opus 5.5](https://artificialanalysis.ai/providers/anthropic)도 같은 종합 지수 5.1을 기준으로 비교했습니다.

| 추론 강도 | Opus 5.6 | Opus 5.5 | GPT-6.3 Astra |
|---|---:|---:|---:|
| Medium | **59점 · $1.62** | 45점 · $2.91 | 54점 · $1.20 |
| Xhigh | **62점 · $3.48** | 54점 · $7.40 | 59점 · $3.37 |
| Max | **65점 · $11.56** | 55점 · $12.22 | 61점 · $8.06 |

두 Opus는 일부 요청을 다른 모델이 대신 처리할 수 있는 기본 설정으로 평가했습니다.

Medium에서 5.6은 5.5보다 14점 높고 한 건에 1.29달러 덜 들었습니다. 평가와 같은 비율로 업무 100건을 처리한다고 가정하면 291달러에서 162달러로 줄어듭니다.

5.6에서 Xhigh를 Max로 올리면 종합 점수는 3점 오르고 건당 비용은 8.08달러 늘어납니다. 이때 코드 수정 점수는 오히려 53.2%에서 50.9%로 내려갔습니다. Medium에서도 코드 수정 점수는 52.9%로 Xhigh와 0.3%포인트 차이였습니다.

### 한국에서 Opus 5.6을 쓰는 요금제

[클로드 앱](https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6)의 무료 계정은 Sonnet 5.6으로 시작합니다. 개인 계정에서 Opus 5.6은 Pro부터 고를 수 있습니다. 아래는 12월 20일 한국에서 확인한 [웹 결제 가격](https://claude.com/pricing)입니다.

![한국 요금표에 표시된 Free, Pro, Max, Ultra 가격과 Pro 월 결제 22달러 안내](assets/plans.png)

12월 20일 한국에서 본 클로드 웹 요금표입니다. 모바일에서는 옆으로 밀어 Pro 아래의 월 결제액을 확인할 수 있습니다.

Pro에 크게 적힌 18.34달러는 1년 치 220달러를 한꺼번에 낼 때의 월 환산액입니다. **한 달씩 결제하면 22달러**입니다. Max는 월 110달러, Ultra는 월 220달러입니다.

### 연말 사용량 최대 2배 적용 대상

아이폰에서 안내한 [연말 행사](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)는 한국 시간 2026년 12월 22일 오전 4시부터 **2027년 1월 4일 오전 9시**까지입니다. 미국 태평양 시간으로는 1월 3일 오후 4시에 끝납니다.

행사 중에는 새로 쓴 양의 절반만 5시간 한도와 주간 한도에 반영합니다. 인증된 Ultra는 주간 한도만 적용됩니다. 웹과 앱, 구독으로 쓰는 Claude Code에 자동으로 적용되며 API와 별도 크레딧은 제외됩니다.

- Pro·Max·Ultra는 한국 시간 12월 22일 오전 3시 전에 만든 개인 계정이 대상입니다. 행사 중 유료로 가입해도 됩니다.
- Team과 좌석제 Enterprise는 같은 시각 전에 만든 조직이 대상입니다. 행사 중 추가된 좌석도 포함됩니다.
- 무료 계정, 사용량제 Enterprise, HIPAA 설정을 켠 조직과 정부·공립학교·공립대용 Enterprise는 제외됩니다. 약관에 따라 조기 종료될 수 있습니다.

### 작업별로 먼저 고를 모델

코드 수정은 기본 설정의 점수와 비용을, 문서 검토는 같은 추론 강도에서의 통과율을 기준으로 골랐습니다.

| 맡길 일 | 먼저 쓸 모델 | 선택 이유 |
|---|---|---|
| 여러 파일의 오류 수정 | Opus 5.6 Medium | 5.5보다 기본 설정의 코딩 점수가 높고 시도당 비용도 낮았습니다. |
| 짧은 수정 반복 | Sonnet 5.6 | 같은 토큰 수로 처리하면 비용이 Opus의 절반입니다. |
| 긴 업무 문서 대조 | GPT-6.3 Astra | Xhigh에서 PDF 통과율이 5.2%포인트 높았습니다. |

수정 요청을 반복하는 API 작업이라면 재시도 비용까지 더해야 합니다. 할인 없이 한 번에 쓰는 입력과 출력 토큰 수가 각각 같다면, Sonnet으로 두 번 만에 고치는 비용은 Opus로 한 번에 고치는 비용과 같습니다.

### 참고 자료

- 앤트로픽 [Opus 5.6과 Sonnet 5.6 발표](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) · [개발자 문서](https://platform.claude.com/docs/en/models/opus-5-6/overview) · [Claude Code 변경 기록](https://github.com/anthropics/claude-code/blob/5871ec6ea95113fc2d9de352db98b91eb6a48862/CHANGELOG.md#L3-L8)
- 클로드 [요금제](https://claude.com/pricing) · [연말 행사 약관](https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion)
- 독립 평가 [Artificial Analysis 비교표](https://artificialanalysis.ai/models/comparisons) · [FrontierCode 채점 방식](https://cognition.com/blog/frontier-code-2.0) · [BenchCAD](https://benchcad.com/)
