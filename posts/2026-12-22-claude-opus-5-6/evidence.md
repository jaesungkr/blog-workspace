# 근거 지도: Claude Opus 5.6 vs Opus 5.5, 코딩 성능과 작업당 비용 비교

확인일 2026-12-22 (KST). 조사와 계산은 Claude가 했고 모델을 직접 시험한 결과는 없다.

| ID | 본문에서 쓸 주장 | 유형 | 상태 | 출처·측정 기준 | 한계 |
|---|---|---|---|---|---|
| C01 | Opus 5.6 공개일 2026-12-21, API $4/$20, 5.5와 같은 단가 | 공식 | 확인 | 앤트로픽 발표문 | 없음 |
| C02 | FrontierCode 2.0. Opus 5.6 Low 56.2%·$1.28, Medium 56.0%·$1.35, High 55.7%·$1.82, Xhigh 57.6%·$3.12, Max 56.0%·$12.68. Opus 5.5 14.8%·$0.75, 31.4%·$1.70, 36.3%·$2.42, 44.7%·$5.18, 47.3%·$12.87. Fable 5.2 35.3%·$2.10, 38.8%·$2.48, 46.2%·$6.72, 50.2%·$14.19, 48.2%·$44.70 | 회사 발표 | 확인 | 발표문 그래프의 점 라벨을 브라우저로 직접 읽음. 비용은 시도 한 번 기준 | 앤트로픽이 공개한 값 |
| C03 | FrontierCode-AA 2.0의 Opus 5.6. Low 54.3%, High 53.2%, Xhigh 53.2%, Max 50.9% | 독립 검증 | 확인 | AA 평가 페이지와 모델 페이지 | 초안의 Medium 52.9%는 페이지에서 찾지 못해 뺌 |
| C04 | 채점 방식. 오픈소스 과제, 필수 조건 미달은 0점, 나머지는 가중 점수 | 공식 | 확인 | Cognition 글 | 가중치는 공개되지 않음 |
| C05 | AA 종합 지수 5.1. Opus 5.6 Medium 59·$1.62, Xhigh 62·$3.48, Max 65·$11.56. Opus 5.5 45·$2.91, 54·$7.40, 55·$12.22. Fable 5.2 54·$4.61, 59·$18.26, 62·$32.63. Opus 5.6 Low 59·$1.44. Astra Medium 54·$1.20, Xhigh 59·$3.37 | 독립 검증 | 확인 | Opus 5.6과 Astra는 AA 비교표, Opus 5.5와 Fable 5.2는 AA 제공사 페이지 | 발표문의 Opus 5.6 비용($1.91 등)은 앤트로픽 추정치라 AA 값을 사용 |
| C06 | 작업별 점수, Opus는 Max. FrontierCode-AA 50.9/46.9/48.1, Terminal-Bench 4.1 73.2/59.1/63.6, AutomationBench-AA 91.8/64.7/84.5, GDP.pdf 42.0/39.4/47.8 (Opus 5.6/Opus 5.5/Astra) | 독립 검증 | 확인 | AA 모델 페이지 | Astra 페이지는 종합 점수와 비용을 Max로, 작업별 평가 목록을 Persistent로 표시함. 본문에 Persistent 표기를 밝힘 |
| C07 | 정답률 76.20/65.50/66.23%, 환각 없음 비율 69.05/49.66/33.66%. 전체 문항 대비 오답 7.4/17.4/22.4% | 독립 검증 + 계산 | 확인 | AA-Omniscience v1.1. 오답 = (1 - 정답률) × 환각률 | 오답 비율은 AA가 직접 표시한 값이 아님. Gemini 4 Carbon 58%·5%는 12월 20일 총정리의 같은 계산 |
| C08 | BenchCAD 2.1 91.4%와 65.3%, 144조각 퍼즐 5회 모두 13~17분·5.5 미완성, 정원 계획 시연 | 회사 발표 | 확인 | 발표문의 `Opus 5.6` 탭과 Garden planner 항목을 브라우저로 직접 읽음. 퍼즐 영상 설명 `144-piece jigsaw puzzle`, 정원 설명 `each planned the same garden in Claude Sheets, week by week` | 앤트로픽이 고른 시연 |
| C09 | 앤트로픽이 잰 Terminal-Bench 4.1 73.0%와 69.2% | 회사 발표 | 확인 | 발표문의 `Opus 5.6` 탭 | AA와 실행 환경이 다름 |
| C10 | Claude Code 2.1.354의 기본 모델, Medium 시작, 저장한 강도 미승계, `/effort`, `/model claude-opus-5-5`, Enterprise 관리자 허용 | 공식 | 확인 | 초안에 첨부된 변경 기록 캡처(`artifacts/draft-before/release.png`), 클로드 변경 기록 | GitHub 페이지는 이번에 열리지 않아 캡처로 대조 |
| C11 | 연말 행사 기간과 대상, 한도 초기화 1회와 기한 12월 24일 오후 11시 59분(태평양 시간) | 공식 | 확인 | 고객센터 19096155 | 조기 종료될 수 있음. 사용 크레딧을 켠 계정에는 초기화가 보이지 않을 수 있음 |
| C12 | Pro 월 결제 $22, Pro에서 Fable은 사용 크레딧으로 결제 | 공식 | 확인 | 12월 20일 한국 접속 화면 | 12월 22일 한국 접속으로 claude.com/ko/pricing을 다시 확인해 같음 |

## 미해결 항목


## #205 검토안 추가 근거
- C13. C02의 동일 차트로 계산. 1.35/1.70과 C05의 1.62/2.91로 각각 20.59%, 44.33% 절감. Low 100회와 Medium 추가 5회 또는 6회 가정. 각 시도 비용 고정, 같은 100건 통과, Medium 추가 재시도 없음. 관측 실패율 아님.
- C14. AA https://artificialanalysis.ai/models/comparisons 비교표 Medium 열 대조. Opus 5.6/Astra 순으로 FrontierCode-AA 2.0 52.9/44.8, GDP.pdf 1.1 41.0/45.2, AutomationBench-AA 1.5 82.1/71.3. C03에서 보류했던 Medium 값을 표에서 확인. Max/Persistent 수치는 원표에 유지.
- C15. 공식 행사 안내에서 인증 Ultra는 주간 한도만 적용, 초기화는 기준 시각 이전에 추가한 좌석만 해당함을 확인.

## 2026-12-25 개편 추가 근거

점수와 비용은 새로 바꾸지 않았다. C02~C15의 12월 22~23일 확인값을 그대로 쓴다.

| ID | 본문에서 쓸 주장 | 유형 | 상태 | 출처·확인일 | 한계 |
|---|---|---|---|---|---|
| C16 | 저장한 5.5 강도 미승계, 5.5 선택 이동, 설정 파일 모델 ID 유지, `/model claude-opus-5-5` | 공식 | 확인 | Claude Code CHANGELOG 2.1.354 원문(raw.githubusercontent.com), 2026-12-25 | GitHub 릴리스 페이지는 403이라 같은 내용의 CHANGELOG로 대조 |
| C17 | `/effort status`, 프로젝트 설정의 `effortLevel`은 5.6에도 적용(사용자 설정 파일의 최상위 키는 무시), Enter는 기본값 저장, `s`는 이번 세션만 | 공식 | 확인 | https://code.claude.com/docs/en/model-config , 2026-12-25 | `s`는 2.1.257 이상. 환경변수와 조직 상한이 있으면 그 값이 우선 |
| C18 | 파일을 건너뛰거나 테스트를 돌리지 않거나 중간에 멈추면 강도, 다 알고 시도했는데 틀리면 더 큰 모델 | 공식 | 확인 | https://claude.com/resources/articles/claude-model-and-effort-level-in-claude-code (2026-07-07), 2026-12-25 확인 | 5.6 출시 전 글이라 일반 원칙으로만 사용 |
| C19 | 모델 ID만 바꾸면 400 오류 가능. 5.5에서 옮길 때 데이터 보존 조건과 이전 대화 수정 여부 확인 | 공식 | 확인 | https://platform.claude.com/docs/en/models/opus-5-6/migration-guide , 2026-12-25 | 30일 보존. 별도 자격이 있는 조직은 예외 |
| C20 | 5.5 Low 100회 75달러 + 5.6 Medium 재시도 44건 134.40달러, 45건 135.75달러. 5.5 Medium 100회 170달러. 12.68/1.35=9.39 | 계산 | 확인 | C02의 시도당 비용 | 시도 비용 고정, Medium 1회 재시도로 통과 가정. 점수 14.8%는 통과율이 아님 |
| C21 | tomlkit 0.15.3에서 추가한 값이 주석에 들어감. 기존 테스트 852개 통과, 값 보존 검사 52개 중 44개 실패, 수정본은 52개 통과 | 재현 | 확인 | artifacts/tomlkit-755/ , 2026-12-25 | 실행 주체 Claude. 버그 1건의 사례이고 모델 시험 아님 |
| C22 | Fable 5.2의 과제당 비용은 Opus 5.6의 2.8~5.2배 | 계산 | 확인 | C05의 같은 강도끼리 4.61/1.62=2.85, 18.26/3.48=5.25, 32.63/11.56=2.82 | AA 종합 지수 기준 |
| C23 | 저자는 GPT와 Claude를 함께 쓰고 Opus 5.6의 작업물을 선호 | 저자 진술 | 확인 | 2026-12-25 저자 지시 | 이유와 세부 경험은 알려지지 않아 쓰지 않음 |
| C24 | Low는 결과를 매번 확인하는 작은 수정, Medium은 범위가 분명한 일상 개발, High는 기존 코드의 버그 수정처럼 검증이 중요한 일에 권장. 환경변수 `CLAUDE_CODE_EFFORT_LEVEL`이 최우선 | 공식 | 확인 | https://code.claude.com/docs/en/model-config 의 강도별 용도 표와 적용 순서, 2026-12-25 | 권장 용도이며 강도별 성공률 자료가 아님 |
| C25 | 강도는 생각하는 정도와 함께 읽는 파일, 확인 작업까지 정함 | 공식 | 확인 | C18과 같은 글 | 없음 |
| C26 | 두 강도의 재시도 건수 차이가 5건 이하면 Low, 6건 이상이면 Medium이 저렴 | 계산 | 확인 | 128+1.35a < 135+1.35b 이면 a-b < 5.19 | C13과 같은 가정. Medium 실패분도 Medium으로 한 번씩 다시 맡긴다고 봄 |
| C27 | Fable 5.2 정답률 79%·오답 12%((1-0.79133)×0.59265=12.37%), Gemini 4 Carbon 정답률 58%·오답 5% | 독립 검증 | 확인 | 2026-12-20-ai-models-2026 본문과 artifacts/scores.json의 AA-Omniscience 기록, 2026-12-20 | 이번에 AA를 다시 열지 못함 |

정원 화면 정정: 28주 차의 5.6 표에는 자라는 작물이 없고 거둘 작물이 호박뿐이다. 본문과 alt의 "밭마다 작물을 그리고"를 보이는 그대로 "초록 잎과 꽃"으로 고쳤다. 이미지 파일은 그대로다.

### 이번에 직접 열지 못한 주소

환경의 네트워크 허용 목록에 없어 접속하지 못했고, 저자가 설정을 바꾸지 않고 기존 근거를 쓰기로 했다.

| 주소 | 확인하지 못한 주장 |
|---|---|
| https://artificialanalysis.ai/models/claude-opus-5-6 , /models/comparisons , /providers/anthropic | C03, C05~C07, C14의 값이 12월 25일에도 같은지. Sonnet 5.6 글의 12월 25일 감사에는 Opus 5.6의 Terminal-Bench 4.1이 73.7%로 적혀 있어 이 글의 73.2%와 다르다 |
| https://cognition.com/blog/frontier-code-2.0 | C04의 채점 설명 재확인 |
| https://dop3n.tistory.com/205 | 현재 공개 화면과 보관 HTML의 일치 |
| https://blog.kakaocdn.net (이미지 2개) | 원격 이미지와 로컬 원본의 해시 |
| https://developers.google.com/search/docs/fundamentals/creating-helpful-content?hl=ko | 문서 원문. 저자가 전달한 기준(고유 가치, 충분한 설명, 정확한 근거와 실제 경험의 구분, 순위 조작 목적 금지)을 적용 |
