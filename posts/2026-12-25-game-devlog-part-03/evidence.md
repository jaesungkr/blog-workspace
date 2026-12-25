# 근거 지도: AI와 모바일 게임 만들기 (3) 스카이다이브와 이야기하고 Codex Goal에 맡기기

본문의 작업 경험은 작성자가 확정한 원고를 따릅니다. C01~04는 최초 게시 당시 자료다. C01, C02의 기존 사진은 artifacts/original에 보관했다.

| ID | 본문에서 쓸 주장 | 유형 | 상태 | 출처·측정 기준 | 한계 |
|---|---|---|---|---|---|
| C01 | 홈에 고양이, 장착 무기, 잠수 시작 버튼, 주요 메뉴가 있음 | 사용자 제공 | 확인 | `artifacts/original/home-before-goal.png` | 정지 화면으로만 확인 |
| C02 | 상점에 무기 다섯 종류가 보임 | 사용자 제공 | 확인 | `artifacts/original/shop-before-goal.png` | 정지 화면으로만 확인 |
| C03 | 참고 화면 일곱 장을 모음 | 사용자 제공 | 부분 확인 | `assets/reference-screens.png` | 일곱 장은 보이지만 ChatGPT 초안과 미전송 상태는 이미지에 나오지 않음 |
| C04 | Codex CLI에 `/goal`과 이미지 일곱 장을 전달해 작업이 진행 중임 | 사용자 제공 | 확인 | `assets/codex-goal-running.png` | 화면에 `Git 이력이 없는 작업 폴더`라는 Codex 응답이 있음 |
| C05 | 홈의 상점 아이콘과 잠수 준비 수첩 배치 변화 | 실행 | 확인 | artifacts/captures/home-{before,after}.png | 같은 무기와 잔액 |
| C06 | 무기 카드에서 가격과 이름을 함께 표시하고, 오른쪽에는 피해량과 사거리, 공격 간격을 나누어 표시함 | 실행 | 확인 | artifacts/captures/shop-{before,after}.png | 같은 조건, 구매 시험은 별도 |
| C08 | 진주 발사기 구매·장착 후 잠수 시 레벨 4로 시작, 취소·중복 구매와 버튼 측정 | 자동 시험 | 확인 | artifacts/checks.txt 및 targets.csv | Mac 개발 빌드, 가상 입력. iPhone 미확인 |

첫 결과에 대한 평가, 비교 페이지의 물음표와 재작업 요청은 작성자 대화와 Verification/Tidebook/README.md에 근거한다. 도입부의 생각은 그 평가를 풀어 썼다. 홈과 상점 사진은 실제 플레이어에서 저장한 원본이다.
