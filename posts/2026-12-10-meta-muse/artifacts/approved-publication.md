---
title: "메타 뮤즈, 인스타그램 운영사가 만든 AI 개인 비서"
slug: meta-muse
date: 2026-12-10
category: "Log"
subcategory: "AI 개념 · 실전"
status: reviewing
format: rich-post-v2
hero_image: ""
published_url: ""
tags: [메타뮤즈, Meta Muse, AI 에이전트]
summary: "약속 변경 메일을 예로 들어 메타 뮤즈에 맡길 일과 승인 범위를 살펴보고, 한국어 화면과 국내 스토어 표기를 확인했습니다."
sources:
  - https://about.fb.com/ko/news/2026/09/introducing-muse-the-worlds-first-personal-ai-agent-built-for-everyone/
  - https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/
  - https://apps.apple.com/kr/developer/meta-platforms-inc/id284882218
  - https://apps.apple.com/kr/app/meta-muse/id6760173601
  - https://www.meta.com/ko-kr/help/superintelligence/1303670544995562/
  - https://about.fb.com/ko/news/2026/04/introducing-muse-spark-msls-first-model-purpose-built-to-prioritize-people/
  - https://play.google.com/store/apps/details?hl=ko&id=com.facebook.aura
---

안녕하세요. dev.log입니다.

요즘 AI 개인 비서 [피클](https://dop3n.tistory.com/174)이 한창 인기입니다. 한 사용자는 피클에 정비소로 전화해 자동차 점검 날짜를 잡아 달라고 부탁했고, 예약 확인 문자를 받았습니다. [정비 예약을 맡긴 사용자의 기록](https://maily.so/insightlog/posts/3jrkl2jnz51)

인스타그램과 페이스북을 운영하는 메타도 **메타 뮤즈(Meta Muse)**라는 개인 비서 앱을 내놨습니다. Gmail을 연결한 뮤즈에는 메일 답장 초안을 부탁할 수 있습니다. 구글 캘린더를 연결하면 약속 시간을 옮기는 일도 맡길 수 있습니다. [메타의 뮤즈 소개](https://about.fb.com/ko/news/2026/09/introducing-muse-the-worlds-first-personal-ai-agent-built-for-everyone/)

### 답장 초안과 발송 권한

한국어 대화 화면에는 Gmail과 Google Calendar 연결을 제안하는 카드가 나란히 있었습니다. Gmail 카드에는 받은편지함 확인과 답장 초안 작성이, Google Calendar 카드에는 일정 추가와 수정, 시간 옮기기가 적혀 있었습니다. 약속 변경 메일 한 통을 처리하더라도 답장에는 메일함을, 날짜를 바꾸는 데에는 캘린더를 쓰는 셈입니다.

*캡처 1 · 대화 탭에서 받은 앱 연결 제안. 대체 텍스트 - Gmail과 Google Calendar 카드에 각 앱을 연결하면 맡길 수 있는 일이 표시돼 있습니다.*

메타의 공식 안내에 따르면 메일 읽기만 허용하고 발송 권한은 주지 않을 수 있습니다. 뮤즈가 언제 다시 승인을 요청하는지는 작업과 권한 설정에 따라 달라집니다. 한 번만 허용하거나 작업이 끝날 때까지 같은 동작을 허용할 수 있고, 일부 동작은 특정 사이트나 연결한 앱에서 계속 허용할 수도 있습니다. 구매는 매번 승인이 필요합니다. [메타의 권한·승인 안내](https://www.meta.com/en-gb/help/superintelligence/1385290430137537/) · [뮤즈 고객 센터](https://www.meta.com/ko-kr/help/superintelligence/1303670544995562/)

### 아이디어 탭의 요청 예시

구체적으로 무엇을 부탁할지 떠오르지 않을 때는 **아이디어** 탭에 있는 카드가 예시가 됩니다. 제 화면에는 주말 이벤트 티켓 준비하기, 구매 옵션 비교하기, 구독 찾아 취소하기가 보였습니다. 이 화면에서 확인한 것은 요청 예시까지입니다.

*캡처 2 · 아이디어 탭의 요청 예시. 대체 텍스트 - 구독 취소, 주말 이벤트 티켓 준비, 구매 옵션 비교를 제안하는 카드가 보입니다.*

맡길 일은 내가 이미 저장해 둔 것에서도 찾을 수 있습니다. 메타가 소개한 예로는 인스타그램의 요리 릴스가 있습니다. 같은 계정 센터에 인스타그램 계정이 연결돼 있으면, 저장한 레시피 릴스를 보고 장보기 목록을 만들어 달라고 할 수 있다는 설명입니다. 장을 보러 가기 전에 영상을 되감아 가며 재료를 받아 적는 일을 맡기는 셈입니다. [메타가 소개한 요리 릴스 활용법](https://about.fb.com/news/2026/11/muse-is-rolling-out-to-more-people-around-the-world-muse-does-the-work-you-stay-in-control/)

### 꾸준히 챙길 목표와 피드에 남기는 지침

이번 주말 티켓처럼 한 번 맡길 일을 고를 때는 아이디어가 어울립니다. 운동처럼 오래 두고 챙기고 싶은 일이 있다면 **목표** 탭에 등록할 수 있습니다. 제가 본 등록 화면에는 건강, 관계, 재무, 진로, 관심사, 생산성, 기타가 있었습니다. 아직 등록한 목표가 없어 추적 중인 항목은 0건이었습니다.

*캡처 3 · 목표를 등록하기 전의 화면. 대체 텍스트 - 추적 중인 목표가 0건으로 표시되고 건강과 관계 등을 포함한 일곱 가지 분야가 나열돼 있습니다.*

**피드**에는 앞으로 올라올 게시물에 적용할 지침을 적는 곳이 있었습니다. 예를 들어 운동을 꾸준히 하겠다는 계획은 목표에 등록하고, 피드에서 보고 싶은 운동 관련 내용은 지침에 적는 식입니다. 제가 피드를 열었을 때는 아직 준비 중이라는 안내가 떠 있어서 실제로 어떤 게시물이 올라오는지까지는 볼 수 없었습니다.

*캡처 4 · 첫 게시물을 기다리는 피드. 대체 텍스트 - 피드가 준비 중이라는 안내와 향후 게시물에 적용할 지침 입력란이 보입니다.*

### 한국 앱스토어에서 찾을 이름은 Meta Muse

2026년 12월 10일 기준, 애플 한국 앱스토어의 Meta Platforms 개발자 페이지에는 **Meta Muse**가 ‘최신 출시 앱’으로 올라와 있습니다. 상세 페이지에는 ‘개인 AI 에이전트’라고 적혀 있습니다. 개발자는 Meta Platforms, Inc.이며 한국어를 지원합니다. 아이폰은 iOS 18.0 이상이 필요하고, 연령 등급은 19+입니다. 다운로드 가격은 무료이고 앱 내 구입이 있습니다. [애플 한국 개발자 페이지](https://apps.apple.com/kr/developer/meta-platforms-inc/id284882218) · [Meta Muse 상세 페이지](https://apps.apple.com/kr/app/meta-muse/id6760173601)

같은 개발자 목록에 있는 **Meta AI**는 별도의 AI 어시스턴트 앱입니다. 이름이 비슷한 **Muse Spark**는 메타가 4월에 발표한 AI 모델입니다. 구글 플레이에서 이 개인 비서를 찾을 때의 이름은 **Muse from Meta**입니다. [메타의 Muse Spark 발표](https://about.fb.com/ko/news/2026/04/introducing-muse-spark-msls-first-model-purpose-built-to-prioritize-people/) · [구글 플레이의 Muse from Meta](https://play.google.com/store/apps/details?hl=ko&id=com.facebook.aura)

스토어에서 확인한 것은 앱의 등록 정보이고, 제가 직접 열어 본 것은 한국어로 표시된 대화·아이디어·목표·피드 탭입니다. 이 두 가지로 한국의 모든 계정에서 앱을 설치하고 같은 기능을 쓸 수 있는지까지 알 수는 없습니다.
