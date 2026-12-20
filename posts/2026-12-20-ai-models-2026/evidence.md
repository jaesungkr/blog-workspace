# 근거 기록: 2026년 12월 AI 모델 비교

확인일: 2026-12-20 (KST). 확인 주체: Claude(Opus 5.5). 작성자가 직접 시험한 결과는 없다.
점수 원본은 `artifacts/scores.json`, 그래프 생성은 `artifacts/build_charts.py`, 받은 초안은 `artifacts/draft-before.md`.

## 점수

| 주장 | 출처 | 한계 |
|---|---|---|
| 아레나 일반 대화·웹 개발·에이전트·한국어 순위 | arena.ai 각 순위 페이지(Text·한국어 12/18, WebDev·Agent 12/19 집계) | 실시간으로 바뀜. 에이전트 오차는 페이지 원자료 ci에 1000을 곱한 근사치 |
| 아레나 코딩 1,492점·22.70달러, 1,428점·8.23달러 | arena.ai/leaderboard/all의 Coding Index | 작업당 비용은 중앙값, 둘 다 Max |
| 종합 점수와 작업당 비용 | artificialanalysis.ai/leaderboards/models (v5.1) | Claude는 Default Fallback 구성. Helium 소개 글에는 Opus 비용이 11.99달러로 적혀 순위표의 12.22달러와 다름. 순위표 값을 사용 |
| 정답·오답 비율 | AA-Omniscience v1.1 페이지 원자료 | 환각률은 정답이 아닌 응답 중 오답의 비율. 전체 문항 대비 오답은 (1-정답률)×환각률로 계산했고, 정답률에서 이 값을 뺀 결과가 공개 Net Score와 일치 |
| PDF 통과율 37.4~47.6% | GDP.pdf v1.1 페이지 원자료 | Astra 47.6, Sol 44.8, Sonnet 44.0, Fable 43.6, Carbon 41.2, Neon 41.0, Opus 39.4, Helium 37.4 |
| 코딩·과학 연구 비교표 | OpenAI GPT-6.3 Astra 발표 | 개발사가 고른 항목. 항목별 추론 설정 표기 없음 |

## 초안에서 바로잡은 내용

- PDF·표 대조에 Gemini 4 Carbon을 추천했으나 PDF 평가에서는 41.2%로 GPT-6.3 Astra(47.6%)보다 낮아 추천을 바꿈.
- 메일 초안에 GPT-6.2 Sol을 추천했으나 무료 ChatGPT에는 제공되지 않아, 무료와 유료 추천을 나눔.
- Fable 5.2를 "Fable 포함 유료 플랜"으로 적었으나 Pro는 별도 사용 크레딧이 필요함.
- Argon 요청을 Carbon이 처리하는 점을 비용 주의로 설명했으나 12월 1일부터 두 모델의 표준 단가가 같음. 한국어 순위를 읽을 때의 주의로 옮김.
- 영상 확인 후보가 GPT-6.3 Astra뿐이었으나 Gemini 세 모델도 API에서 영상을 입력받음.
- 3월 GPT-5.4 소개, 테니스 영상과 전자기기 설계 시연은 모델 선택에 쓰이지 않아 제외.

## 남은 불확실성

- ChatGPT 무료 모델: 한국 요금 페이지는 "GPT-6", 고객센터 FAQ는 "GPT-5.6 Luna"로 안내가 다름. 본문은 요금 페이지 표기를 따름.
- GPT-6.3 Astra, Fable 5.2, Carbon, Neon, Helium의 한국어 아레나 점수는 아직 없음.
