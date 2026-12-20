# 근거 지도: Gemini Helium vs Opus 5.5 vs GPT-6.2 Sol, 쓰던 AI를 바꿀 만할까?

확인일 2026-12-20 (KST). 조사와 계산은 Claude가 했고 세 앱을 직접 시험한 결과는 없다.

| ID | 본문에서 쓸 주장 | 유형 | 상태 | 출처·측정 기준 | 한계 |
|---|---|---|---|---|---|
| C01 | Helium 공개일 2026-12-18 | 공식 | 확인 | Google 발표 글 | 없음 |
| C02 | 종합 점수·시간·비용. Helium xhigh 54.8·11.2분·$3.80, high 49.8·6.6분·$2.28. Opus 5.5 max 55.1·28.9분·$12.22, medium 44.7·8.2분·$2.91. Sol max 53.8·11.7분·$1.14, medium 47.9·4.5분·$0.47 | 독립 검증 | 확인 | Artificial Analysis Intelligence Index v5.1 모델 페이지 원자료. 시간은 AI 생성 시간 | Claude는 Default Fallback 구성. AA의 Helium 소개 글은 Opus 비용을 $11.99로 적음. 모델 페이지 값을 사용 |
| C03 | API 기본값 high(Helium), medium(Opus 5.5, Sol). Fable 5.2 62점, GPT-6.3 Astra 61점 | 독립 검증 | 확인 | AA 모델 페이지의 Default effort와 점수 | 앱의 기본값과 다름 |
| C04 | 작업별 점수. FrontierCode-AA 2.0 40.2/46.9/44.4, Terminal-Bench 4.1 61.6/59.1/60.1, AutomationBench-AA 85.2/64.7/68.9, GDP.pdf 37.4/39.4/44.8 (Helium/Opus/Sol) | 독립 검증 | 확인 | AA 원자료, 모두 최고 추론 강도 | AutomationBench-AA는 부분 점수(partial score). API 기본값의 FrontierCode는 Sol 41, Helium 37, Opus 33으로 순서가 다름 |
| C05 | 웹 개발 1,819/1,755/1,755, 일반 대화 1,504/1,496/1,465 (Opus/Helium/Sol) | 독립 검증 | 확인 | AI 아레나 2026-12-20 화면. Sol 일반 대화는 저장소의 `posts/2026-12-20-ai-models-2026` 같은 날 기록 | 이용자 선호 투표이며 실시간으로 바뀜. 일반 대화 오차 Opus ±5, Helium ±10. Helium의 한국어 순위는 아직 없음(같은 날 기록의 not_listed) |
| C06 | 정답률 55.9/65.5/61.6%, 환각률 18.1/50.3/55.4%. 전체 문항 대비 오답 8.0/17.4/21.3% | 독립 검증 + 계산 | 확인 | AA-Omniscience v1.1. 오답 = (1 - 정답률) × 환각률 | 환각률은 맞히지 못한 응답 중 오답 비율. 오답 비율은 AA가 직접 표시한 값이 아님 |
| C07 | 파일 지원. Claude 앱 문서·이미지, ChatGPT 음성은 유료, 영상은 GPT-6.3 Astra. Gemini 무료 영상 5분·음성 10분, AI Pro부터 1시간·3시간 | 공식 | 확인 | 각 고객센터 문서 | 앱과 지역에 따라 달라질 수 있음 |
| C08 | 요금제. AI Plus 7,500원, AI Pro 29,000원, Claude Pro 월 결제 $22(부가세 10% 포함), ChatGPT Go 13,000원, Plus 29,000원 | 공식 | 확인 | 한국 접속 화면. Claude 페이지에 `가격에 10% 부가세 포함` 표기 | 환율과 가격은 바뀔 수 있음 |
| C09 | 무료 Gemini는 채팅 자동 선택, 태스크 Helium. AI Plus부터 채팅에서 Helium 선택. 직접 고르면 사고 수준이 낮음으로 시작 | 공식 | 확인 | Gemini 앱 도움말 18648722 | 예고 없이 바뀔 수 있다고 안내됨 |
| C10 | ChatGPT 무료와 Go의 채팅 기본 모델 GPT-6 Luna, Plus에서 GPT-6.2 Sol과 GPT-6.3 Astra. Claude 무료 Sonnet 5.5, Pro부터 Opus | 공식 | 확인 | OpenAI 모델 안내, Claude 요금 비교표 | 배포 상태에 따라 화면이 다를 수 있음 |
| C11 | API 단가 Helium $1.50/$7.50, Opus 5.5 $4/$20, Sol $2/$10 | 공식 | 확인 | 각 회사 가격 페이지 | 100만 토큰 기준 |
| C12 | 업무 메모 보고서 실험. high는 잘못된 요일을 3회 모두 지적, medium은 3회 중 2회 본문에서 바로잡지 못함 | 사용자 시험 | 확인 | note.com/iam_lima 공개 실험 | 조건별 3회, 일본어 사용자의 개인 실험 |
| C13 | Helium PDF 기본값은 페이지 이미지만 읽음. content_layers로 텍스트 추가. 무료 등급 내용은 제품 개선에 사용 가능 | 공식 | 확인 | Google 개발자 문서와 가격 페이지 | 텍스트를 추가하면 입력 비용이 늘 수 있음 |
| C14 | Hydrogen 대비 같은 추론 강도에서 점수 3~5점 높고 시간 21~27% 짧음. 단가는 같음 | 독립 검증 + 계산 | 확인 | AA medium 40/36, high 50/47, xhigh 55/50. 시간 3.0/4.1, 6.6/9.0, 11.2/14.2분 | medium·high·xhigh만 비교. xhigh 환각률은 8%에서 18%로 늘었고 본문에 함께 적음(AA Helium 소개 글) |

## 미해결 항목

없음. 한국어 성능 비교와 직접 시험은 글의 범위에서 제외했다.
