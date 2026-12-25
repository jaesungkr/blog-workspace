---
title: "AI와 모바일 게임 만들기 (3) 스카이다이브와 이야기하고 Codex Goal에 맡기기"
slug: game-devlog-part-03
date: 2026-12-25
category: "Log"
subcategory: "개발 · 디지털"
status: published
format: rich-post-v2
tags: [AI 게임 개발, Unity, 모바일 게임, 개발일지, Little Tide]
summary: "스카이다이브와 참고 화면을 고르고 Codex에 같은 목표로 두 번 작업을 맡겼습니다. 개발 중인 리틀 타이드의 홈과 무기 상점이 어떻게 달라졌는지 비교했습니다."
hero_image: assets/home-after.png
published_url: "https://dop3n.tistory.com/entry/AI%EC%99%80-%EB%AA%A8%EB%B0%94%EC%9D%BC-%EA%B2%8C%EC%9E%84-%EB%A7%8C%EB%93%A4%EA%B8%B0-3-%EC%8A%A4%EC%B9%B4%EC%9D%B4%EB%8B%A4%EC%9D%B4%EB%B8%8C%EC%99%80-%EC%9D%B4%EC%95%BC%EA%B8%B0%ED%95%98%EA%B3%A0-Codex-Goal%EC%97%90-%EB%A7%A1%EA%B8%B0%EA%B8%B0"
sources: ["https://dop3n.tistory.com/172", "https://dop3n.tistory.com/173", "https://dop3n.tistory.com/196", "https://developers.openai.com/codex/use-cases/follow-goals/"]
---

리틀 타이드는 지금도 개발 중입니다. 요즘은 잠수하러 가기 전에 들르는 홈과 무기 상점을 다듬고 있습니다.

스카이다이브와 함께 다른 게임에서 참고할 화면을 일곱 장 골라 Codex에 보여 줬습니다. 이 정도면 꽤 달라지겠지 싶었는데, 처음 받아 본 화면은 전과 거의 똑같았습니다. 결국 같은 Goal로 한 번 더 작업을 맡겼습니다.

### 스카이다이브와 참고 화면 고르기

가칭 ‘리틀 타이드(Little Tide)’는 잠수 헬멧을 쓴 고양이로 바닷속을 탐험하는 모바일 게임입니다. 무사히 탈출하면 바다에서 모은 장비를 가져올 수 있습니다. [1편](https://dop3n.tistory.com/172)과 [2편](https://dop3n.tistory.com/173)을 쓴 뒤에는 잠수 전후에 쓰는 화면을 만들다가 한동안 손을 놓고 있었습니다.

다시 시작하면서 [스카이다이브(Skydive)](https://dop3n.tistory.com/196)와 함께 지난 작업 기록부터 열어 봤습니다. 스카이다이브는 제 컴퓨터 화면을 보면서 대화하고 클릭이나 입력도 대신해 주는 챗GPT 기능입니다. 마지막으로 손보던 건 홈에서 무기를 바꾸는 기능이었습니다. 게임을 실행해 보니 상점에서는 벌써 무기 다섯 종류를 팔고 있었습니다.

이번에는 다른 게임에서 상점에 들어가 물건을 고르는 과정을 살펴보기로 했습니다. 스카이다이브가 화면을 찾아오면 제가 눈에 띄는 부분을 짚어 가며 다음에 볼 화면을 골랐습니다.

{{media:references}}

가장 먼저 눈에 들어온 건 Cozy Grove의 상점이었습니다. 물건을 고르면 바로 옆에 설명과 가격이 나오고, 그 뒤로 가게와 나무도 그대로 보입니다. Hello Kitty Island Adventure는 메뉴 그림이 큼직해서 어디를 눌러야 할지 금방 짐작할 수 있었고, Pokémon에서는 캐릭터 옆에 놓인 주문서에 시작 버튼이 있었습니다. 리틀 타이드의 가게 그림을 키우고 잠수 준비 수첩에 시작 버튼을 넣을 때 이 두 화면을 참고했습니다.

Botworld Adventure에서는 로봇을 처음 고를 때와 나중에 키울 때 어떤 정보를 보여 주는지 비교했습니다. 도감은 Alba를, 수집한 물건을 정리하는 화면은 Animal Crossing: Pocket Camp를 참고했습니다.

### 같은 Goal을 다시 맡긴 이유

Codex의 [Goal](https://developers.openai.com/codex/use-cases/follow-goals/)은 목표와 함께 어디까지 확인해야 일이 끝나는지 알려 주면 여러 번에 걸쳐 작업을 이어 가는 기능입니다. 저는 게임 프로젝트 폴더에서 Codex CLI를 열고, 챗GPT 대화창에 적어 둔 요청을 옮겼습니다. 모델은 GPT-6.3-Astra, 추론 강도는 high로 설정했습니다.

먼저 홈에서 잠수를 시작하거나 상점으로 들어가는 과정을 다듬어 달라고 했습니다. 고양이와 청록색 바다는 그대로 두고, 작은 휴대폰에서도 메뉴를 쉽게 누를 수 있도록 터치 영역은 가로세로 44pt를 목표로 잡았습니다. 작업을 마치면 게임을 직접 빌드해 무기를 사고 장착한 뒤 잠수하는 과정까지 확인해 달라고 했습니다.

{{media:codex-goal}}

첫 작업이 끝나고 비교 페이지를 열었더니 수정 전 사진 자리에 물음표가 떠 있었습니다. 홈에서 상점을 찾고 잠수를 시작하는 과정이 어떻게 달라졌는지 보려면 예전 화면부터 따로 찾아야 했습니다.

그래서 같은 Goal을 이어 가며 요청을 더 구체적으로 적었습니다. 처음에 고른 일곱 장과 리틀 타이드를 직접 비교해 달라고 했습니다. 특히 홈에서 각 메뉴로 들어가는 과정을 먼저 다듬어 달라고 강조했습니다. 비교 페이지도 고치고, 게임을 실행해 같은 장면을 수정 전후로 한 장씩 남겨 달라고 했습니다.

### 홈과 무기 상점의 변화

두 번째 작업을 맡기기 직전과 작업을 마친 뒤에 홈과 무기 상점을 각각 찍었습니다. 두 번 모두 Mac에서 개발 빌드를 실행하고 창 크기를 844×390으로 맞췄습니다.

{{media:home-before}}

{{media:home-after}}

예전에는 홈 아래쪽 버튼에 적힌 글자를 읽고 상점을 찾았습니다. 지금은 고양이 옆의 빨간 지붕이 먼저 눈에 들어옵니다. 오른쪽에 따로 있던 장착 무기 정보와 잠수 시작 버튼은 ‘잠수 준비’ 수첩 한 곳에 모았습니다.

{{media:shop-before}}

{{media:shop-after}}

상점에서는 무기 다섯 종류를 카드로 펼쳐 놨습니다. 무기 하나를 고르면 카드에 노란 테두리가 생깁니다. 오른쪽 수첩에서는 한 줄에 이어 쓰던 피해량과 사거리, 공격 간격을 세 칸으로 나눴습니다.

Mac 개발 빌드에서 구매부터 잠수까지 자동으로 테스트했습니다. 상점에서 산 진주 발사기를 장착하고 잠수하니 무기 카드에 적힌 대로 레벨 4로 시작했습니다.

### 참고 자료

- [Cozy Grove 상점](https://www.gameuidatabase.com/gameData.php?id=1102&autoload=39893)
- [Botworld 선택](https://www.gameuidatabase.com/index.php?set=1&scrn=41&plat=2&autoload=50425)
- [Botworld 성장](https://www.gameuidatabase.com/index.php?set=1&scrn=73&plat=2&autoload=50462)
- [Alba 도감](https://www.gameuidatabase.com/gameData.php?id=1576&autoload=62557)
- [Pocket Camp 보관](https://www.gameuidatabase.com/gameData.php?id=443&autoload=16250)
- [Apple 접근성 가이드](https://developer.apple.com/design/human-interface-guidelines/accessibility)
