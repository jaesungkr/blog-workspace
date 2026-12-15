---
title: "챗GPT 스카이다이브(Skydive), 맥 화면을 보고 클릭과 입력을 대신하는 기능"
slug: chatgpt-skydive-mac
date: 2026-12-15
category: "Log"
subcategory: "AI 개념 · 실전"
status: published
format: rich-post-v2
tags: ["챗GPT", "ChatGPT", "스카이다이브", "Skydive", "Mac", "한영 전환"]
summary: "챗GPT 스카이다이브는 맥 화면을 실시간으로 보며 클릭과 입력을 대신합니다. 차트 메뉴가 열렸을 때 말로 원하는 모양을 지정하거나 마우스를 움직여 직접 고를 수 있습니다."
hero_image: assets/openai-skydive-sidebar.webp
published_url: "https://dop3n.tistory.com/196"
sources: ["https://openai.com/ko-KR/index/meet-skydive/","https://openai.com/index/meet-skydive/","https://help.openai.com/ko-kr/articles/20001745-using-skydive-on-your-mac","https://learn.chatgpt.com/docs/features/skydive","https://support.apple.com/ko-kr/guide/korean-input-method/him001/104/mac/26","https://help.openai.com/en/articles/7947663-chatgpt-supported-countries","https://help.openai.com/en/articles/12642688-chatgpt-rate-card-plus-and-pro-plans#h_a"]
---

안녕하세요. dev.log입니다.

맥용 챗GPT 앱에 추가된 **스카이다이브(Skydive)**는 사용자와 같은 화면을 보며 클릭과 입력을 대신해 주는 기능입니다. 챗GPT가 작업하는 도중에도 말로 요청을 바꿀 수 있습니다.

예를 들어 발표 자료에서 원형 차트를 선택하고 “이걸 막대그래프로 바꿔 줘”라고 부탁해 보세요. 챗GPT가 차트 메뉴를 열었을 때 “아, 가로 막대로 해 줘”라고 덧붙일 수 있습니다. 마음에 드는 모양이 보이면 마우스를 움직여 직접 골라도 됩니다.

같은 슬라이드를 보면서 옆 사람에게 편집을 부탁하는 것과 비슷합니다. 메뉴를 보며 원하는 모양을 정하면 처음에 설명할 내용도, 나중에 고칠 부분도 줄일 수 있습니다.

[OpenAI의 설명](https://openai.com/index/meet-skydive/)에 따르면 기존 챗GPT는 컴퓨터를 조작할 때 시스템에 화면 캡처를 요청했습니다. 그 이미지를 보고 버튼을 누른 뒤에는 새 캡처를 받아 어떤 메뉴가 열렸는지 확인했습니다. 스카이다이브는 메뉴가 열리는 동안에도 맥 화면 전체를 실시간 영상으로 계속 받습니다. 음성 대화를 켜 두면 메뉴를 보며 덧붙이는 말도 그때그때 챗GPT에 전달됩니다.

처음에는 연습용 파일을 준비하고 Mac용 ChatGPT를 엽니다. 왼쪽 사이드바 맨 아래에서 [프로필 오른쪽의 회색 버튼](https://openai.com/index/meet-skydive/)을 누르면 설정을 시작합니다.

{{media:sidebar}}

### Skydive 버튼이 보이지 않을 때

2026년 12월 15일 현재 [한국](https://help.openai.com/en/articles/7947663-chatgpt-supported-countries)에서 Skydive를 쓸 수 있는 개인 요금제는 **Pro 100·200·500**입니다. 회사에서 ChatGPT Business를 쓴다면 **Premium** 좌석을 배정받아야 합니다. [OpenAI 도움말](https://help.openai.com/ko-kr/articles/20001745-using-skydive-on-your-mac)에 따르면 Plus와 Business Standard에서는 쓸 수 없고, Windows도 아직 지원하지 않습니다.

버튼이 보이지 않으면 먼저 Pro 계정으로 로그인했는지 확인하세요. 회사 계정이라면 Premium 좌석이 있는 워크스페이스를 선택했는지 살펴보세요. 앱 메뉴에서 **Check for Updates**를 눌러 새 버전이 있으면 설치합니다. 이미 최신 버전인 경우에도 앱을 완전히 종료했다가 다시 여세요. OpenAI가 [순차적으로 배포하고 있어](https://learn.chatgpt.com/docs/features/skydive#access) 대상 계정에도 버튼이 늦게 나타날 수 있습니다.

[ChatGPT Learn의 미리보기](https://learn.chatgpt.com/docs/features/skydive#get-started)에서는 계정에 기능이 열리기 전에도 프로필 옆 버튼과 마이크를 누르는 순서를 볼 수 있습니다. ‘Preview only’라고 적힌 모의 체험이라 내 화면이나 마이크에 접근하지 않습니다. 작성 당시 Mac이 오프라인이라 실제 앱 동작과 계정별 배포 여부는 확인하지 못했습니다.

### Mac에서 처음 설정할 권한과 단축키

화면 접근을 허용하면 Skydive가 작업 중인 Mac 화면 전체를 실시간으로 볼 수 있습니다. 다른 창에 띄워 둔 고객 명단이나 메신저 알림까지 보일 수 있으니 화면을 공유하기 전에 민감한 창을 닫고 알림을 잠시 꺼 두세요.

화면을 보고 버튼을 찾을 때와 대신 누를 때는 [Mac에서 허용할 권한](https://help.openai.com/ko-kr/articles/20001745-using-skydive-on-your-mac)이 다릅니다.

- **화면 기록(Screen Recording)**을 허용하면 Skydive가 화면을 보면서 메뉴와 버튼을 찾습니다.
- **손쉬운 사용(Accessibility)**은 대신 클릭하거나 키보드로 입력할 때 필요합니다. macOS 버전에 따라 Device Control and Data Access로 표시될 수 있습니다. 목록에 Skydive가 없으면 설정 안내 창에서 아이콘을 목록으로 끌어다 놓고 스위치를 켭니다.
- **마이크**는 말로 요청할 때만 허용합니다.

[OpenAI](https://openai.com/index/meet-skydive/)는 Skydive에서 화면 이미지와 영상, 마이크 음성을 저장하지 않는다고 밝혔습니다. 다만 안전 점검에서 문제가 감지되면 사용자가 입력하거나 말한 내용의 기록, 화면을 글로 요약한 내용, Skydive가 수행한 동작 기록을 보관할 수 있습니다.

설정을 마치고 Skydive를 열 때 쓰는 기본 단축키는 **Control + Space**입니다. [Apple의 한국어 입력기 안내](https://support.apple.com/ko-kr/guide/korean-input-method/him001/104/mac/26)를 보면 이 키로 이전 입력 소스를 선택할 수도 있습니다. 한·영 전환에 이미 쓰고 있다면 프로필 옆 버튼으로 여세요. 단축키를 따로 지정하려면 ChatGPT의 **Settings → Keyboard shortcuts → Skydive → Open Skydive**에서 다른 조합을 고르면 됩니다.

### 연습용 슬라이드 한 장만 바꾸기

[OpenAI 도움말의 차트 예시](https://help.openai.com/ko-kr/articles/20001745-using-skydive-on-your-mac)를 두 장의 슬라이드로 연습해 볼 수 있습니다. 첫 장에 앱의 차트 기능으로 원형 차트를 하나 넣고 슬라이드를 복제하세요. 두 장을 똑같이 만들어 두면 어느 장이 바뀌었는지 바로 비교할 수 있습니다. 두 번째 장에서 차트를 선택한 다음 화면 위쪽의 Skydive 입력란에 이렇게 적어 보세요.

> 클릭하거나 입력하지 말고, 지금 선택한 차트의 종류를 바꾸는 버튼만 화면에 표시해 주세요.

버튼 위치를 알았다면 직접 눌러도 됩니다. 편집까지 맡기고 싶을 때만 이어서 요청하세요.

> 두 번째 슬라이드에서 선택한 원형 차트만 가로 막대그래프로 바꿔 주세요. 항목 이름과 값은 그대로 두고, 첫 번째 슬라이드는 손대지 마세요.

두 장을 번갈아 보며 첫 장은 원형 그대로이고 둘째 장만 가로 막대로 바뀌었는지 살펴보세요. 차트 모양만 보고는 숫자까지 같다고 판단하기 어려우니 두 차트의 데이터 표를 열어 항목별 값도 대조합니다.

말로 부탁할 때는 문장을 끝내기도 전에 Skydive가 움직일 수 있어 ‘두 번째 슬라이드만’처럼 범위부터 말하는 게 좋습니다. [OpenAI의 설명](https://openai.com/index/meet-skydive/)에 따르면 메시지 전송이나 파일 영구 삭제 같은 일부 동작 전에 잠시 멈춰 확인을 요청합니다. 클릭할 때마다 승인을 기다리지는 않습니다.

### 작업을 멈추고 음성 연결 끊기

[Mac 도움말](https://help.openai.com/ko-kr/articles/20001745-using-skydive-on-your-mac)에 따르면 마우스를 움직이거나 다른 앱에 글을 입력하면 Skydive가 잠시 멈출 수 있습니다. 일부 동작은 계속될 수 있고, 마우스에서 손을 떼면 다시 움직이기도 합니다. 지금 하는 작업을 끝내려면 **Stop**을 누르세요. 1초 안에 Esc를 두 번 눌러도 되지만, 입력란에 커서가 깜빡일 때는 작성 중인 글이 지워질 수 있어 Stop을 쓰는 편이 안전합니다.

Stop을 눌러도 Skydive는 열려 있습니다. [음성 연결을 끊으려면 파형 버튼](https://learn.chatgpt.com/docs/features/skydive#interrupt-and-steer)을 누르세요. 앱까지 닫으려면 Mac의 앱 막대인 Dock에서 [Skydive 아이콘](https://openai.com/index/meet-skydive/)을 마우스 오른쪽 버튼으로 클릭하고 **Quit**을 선택합니다.

{{media:dock}}

화면 접근 권한까지 거두려면 Mac의 **시스템 설정 → 개인정보 보호 및 보안**에서 화면 기록 항목을 열고 Skydive 스위치를 끕니다. 손쉬운 사용과 마이크 권한도 각 항목에서 따로 끌 수 있습니다.

### 요금제별 Skydive 사용 시간

[OpenAI가 발표한 주당 시간](https://openai.com/index/meet-skydive/)은 ChatGPT와 Codex가 함께 쓰는 한도를 전부 Skydive에 쓴다고 가정한 값입니다. Skydive 전용 시간이 추가로 주어지지는 않습니다. ChatGPT Work나 Codex에서 한도를 일부 썼다면 남은 시간도 그만큼 줄어듭니다.

모델 속도(**Model speed**)의 초기 설정은 모두 Default입니다. [Pro 500에서만 쓸 수 있는 Fastest](https://help.openai.com/en/articles/12642688-chatgpt-rate-card-plus-and-pro-plans#h_a)를 선택하면 한도가 더 빨리 줄어듭니다.

| 요금제 | 모델 속도 | 주당 예상 시간 |
|---|---|---:|
| Pro 100 | Default | 5시간 |
| Pro 200 | Default | 10시간 |
| Pro 500 | Default | 25시간 |
| Pro 500 | Fastest | 2.7시간 |
| Business Premium | Default | 5시간 |

화면에서 클릭을 따라가기 어렵다면 Skydive 설정의 **Action speed**를 기본값인 Balanced에서 Deliberate로 바꿔 보세요. 클릭과 타이핑이 느려집니다. 이렇게 조절해도 모델 속도는 그대로입니다.

글을 입력하거나 Skydive가 듣기 시작하면 [사용량이 집계됩니다](https://help.openai.com/ko-kr/articles/20001745-using-skydive-on-your-mac). 말을 하지 않고 슬라이드를 읽는 동안에도 듣기 모드가 켜져 있으면 한도가 줄어듭니다. 편집을 마치고 혼자 발표 연습을 할 때는 파형 버튼을 눌러 음성 연결을 끊어 두세요.
