---
title: "네이버 AI 비서 버드, 피클·dots와 뭐가 다를까"
slug: naver-bird-ai-assistant
date: 2026-12-18
category: "Trends"
subcategory: "AI 뉴스 · 테크 · 산업"
status: published
format: rich-post-v2
tags: [네이버 버드, Bird, AI 비서, AI 에이전트, 피클, 닷츠, 네이버 예약]
summary: "네이버 예약과 네이버페이에서 버드가 대신한 일, 지도 앱을 직접 열었을 때와 비교해 달라지는 점, 피클·닷츠·듀엣의 연결 범위를 살펴봅니다."
hero_image: assets/bird-booking-v1.png
published_url: "https://dop3n.tistory.com/entry/%EB%84%A4%EC%9D%B4%EB%B2%84-AI-%EB%B9%84%EC%84%9C-%EB%B2%84%EB%93%9C-%ED%94%BC%ED%81%B4%C2%B7dots%EC%99%80-%EB%AD%90%EA%B0%80-%EB%8B%A4%EB%A5%BC%EA%B9%8C"
sources:
  - https://navercorp.com/media/pressReleasesDetail?seq=10035002
  - https://help.naver.com/service/30057/contents/25871?lang=ko
  - https://help.naver.com/service/30057/contents/25873?lang=ko
  - https://help.naver.com/service/5620/contents/11595?lang=ko&osType=MOBILE
  - https://help.naver.com/service/5637/contents/24772?lang=ko&osType=COMMONOS
  - https://www.yna.co.kr/view/AKR20261216091500017
  - https://www.pickle.com/ko/terms-of-service
  - https://maily.so/insightlog/posts/3jrkl2jnz51
  - https://openai.com/ko-KR/index/bringing-dots-to-more-people-in-chatgpt/
  - https://www.shinsegaegroupnewsroom.com/gmarket-launches-shopping-service-featuring-ai-agent-dots/
  - https://support.claude.com/en/articles/17631495-get-started-with-claude-duet
  - https://www.smartbizn.com/news/articleView.html?idxno=162671
  - https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=01282486645679504
  - https://biz.chosun.com/it-science/ict/2026/12/16/VLRXU4SKAVHIXFV7AVVLIITP4A/
  - https://rankrapp.com/ko/charts/kr/
  - https://www.fnnews.com/news/202612161411510515
  - https://www.newspim.com/news/view/20261218000923
  - https://apps.apple.com/kr/app/%EB%B2%84%EB%93%9C-ai-%EC%96%BC%EB%A6%AC%EB%B2%84%EB%93%9C/id6838129845
  - https://play.google.com/store/apps/details?hl=ko&id=com.naver.nep
  - https://help.naver.com/service/30057/contents/25854?lang=ko
  - https://help.naver.com/service/30057/contents/25904?lang=ko
---

안녕하세요. dev.log입니다.

이데일리 기자가 12월 16일 출시된 네이버 AI 비서 **버드(Bird)**에 눈썹 왁싱 예약을 찾아 달라고 했습니다. 버드는 처음엔 일정이 보이지 않는다고 답했습니다. 기자가 매장 이름과 네이버에서 예약했다는 사실을 알려 주자, 버드는 기존 예약을 찾아 다른 날짜로 바꿨습니다. [네이버 출시 발표](https://navercorp.com/media/pressReleasesDetail?seq=10035002), [이데일리 예약 변경 체험기](https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=01282486645679504)

예약을 잡거나 물건을 사는 일은 다른 AI 비서에도 맡길 수 있습니다. 출시 직후 체험기를 읽으며 버드가 평소 쓰는 네이버 기능을 어디까지 대신 다뤘는지 살펴봤습니다.

{{media:bird-suggestions}}

### 예약번호와 주문번호가 나오기까지

네이버 지도에는 이미 예약할 수 있는 가게를 찾는 탭이 있습니다. 네이버 캘린더의 ‘예약 캘린더’에는 확정된 예약과 변경·취소 내역이 자동으로 반영됩니다. 버드를 쓰면 가게마다 빈 시간을 찾아보거나 예약 내역을 열어 날짜를 바꾸는 일을 맡길 수 있습니다. [네이버 지도 예약탭](https://help.naver.com/service/5637/contents/24772?lang=ko&osType=COMMONOS), [네이버 예약 캘린더](https://help.naver.com/service/5620/contents/11595?lang=ko&osType=MOBILE)

네이버가 소개한 미용실 예시에서는 버드가 자주 가던 매장의 빈 시간대를 찾아줍니다. 이용자가 승인하면 예약을 확정하고, 일정과 길 안내까지 챙깁니다. [네이버 출시 발표](https://navercorp.com/media/pressReleasesDetail?seq=10035002), [예약 확정 전 확인 안내](https://help.naver.com/service/30057/contents/25871?lang=ko)

{{media:booking-flow}}

연합뉴스 기자가 추천받은 식당은 예약 페이지를 열어 보니 점심 예약이 이미 마감돼 있었습니다. 자리가 남은 곳을 찾아 달라고 다시 부탁하자 버드는 후보를 새로 보여 줬습니다. 기자는 식당과 메뉴를 고르고 개인정보를 확인한 뒤 예약번호를 받았습니다. [연합뉴스 식당 예약 사례](https://www.yna.co.kr/view/AKR20261216091500017)

친구도 버드를 쓰면 서로 공개한 빈 시간을 바탕으로 약속을 제안할 수 있습니다. [버드 친구 기능 안내](https://help.naver.com/service/30057/contents/25904?lang=ko)

{{media:bird-plan}}

같은 기자가 귀마개를 주문했을 때는 별도로 쇼핑 앱을 열지 않았습니다. 버드가 상품과 배송지, 결제수단을 한 화면에 보여 줬고, 기자가 네이버페이 결제를 승인하고 인증을 마치자 주문번호가 나왔습니다. [연합뉴스 네이버페이 주문 사례](https://www.yna.co.kr/view/AKR20261216091500017), [버드 결제 도움말](https://help.naver.com/service/30057/contents/25873?lang=ko)

{{media:bird-shopping}}

### 피클은 전화, 닷츠는 G마켓, 듀엣은 지메일

전화로 가능한 시간을 물어보는 일은 피클(Pickle)이 맡을 수 있습니다. 인사이트로그 사용기에서 피클은 정비소에 전화를 걸어 희망 날짜가 어렵다는 답을 듣고 다른 날짜와 준비물을 물었습니다. 사용자는 이후 예약 완료 문자를 받았습니다. 버드는 연합뉴스 기자가 식당에 대신 전화해 달라고 요청했을 때 전화번호를 안내했습니다. [피클 이용약관](https://www.pickle.com/ko/terms-of-service), [인사이트로그 정비소 사례](https://maily.so/insightlog/posts/3jrkl2jnz51), [연합뉴스 식당 문의 사례](https://www.yna.co.kr/view/AKR20261216091500017)

상품과 쿠폰을 비교해 결제까지 이어가는 일은 닷츠(Dots)도 합니다. G마켓은 이용자가 로그인한 뒤 닷츠가 상품을 장바구니에 담고 쿠폰을 비교할 수 있게 했습니다. 이용자가 구매를 요청하면 등록된 배송지와 결제수단으로 결제 절차를 진행한다는 게 G마켓의 설명입니다. 네이버 계정 로그인 연동은 닷츠와 피클 등 외부 비서에 제한됐다고 조선비즈는 보도했습니다. [G마켓 발표](https://www.shinsegaegroupnewsroom.com/gmarket-launches-shopping-service-featuring-ai-agent-dots/), [조선비즈 보도](https://biz.chosun.com/it-science/ict/2026/12/16/VLRXU4SKAVHIXFV7AVVLIITP4A/)

클로드 듀엣(Claude Duet)은 연결한 지메일과 구글 캘린더를 살피고, 이용자가 승인하면 연결된 계정으로 메일을 보낼 수 있습니다. 버드도 스마트비즈 체험기에서 구글 일정과 메일을 읽고 초안을 만들었습니다. 기자는 버드가 띄운 브라우저에서 구글 로그인 인증을 했고, 메일을 보내려면 발송 버튼도 직접 눌러야 했습니다. [클로드 듀엣 도움말](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet), [스마트비즈 체험기](https://www.smartbizn.com/news/articleView.html?idxno=162671)

버드와 피클은 공개 사용 사례를, 닷츠와 듀엣은 각 서비스의 공식 안내를 표에 옮겼습니다.

| 평소 쓰는 곳 | 비서 | 공개 사례나 도움말에서 확인한 일 |
| --- | --- | --- |
| 네이버 예약·네이버페이 | 버드 | 네이버 예약을 바꾸고, 이용자 승인과 인증을 거쳐 주문했습니다. |
| 전화로 예약을 받는 곳 | 피클 | 정비소에 전화해 가능한 날짜와 준비물을 물었습니다. |
| G마켓 | 닷츠 | 로그인한 계정의 쿠폰을 비교하고 요청을 받으면 결제를 진행할 수 있습니다. |
| 지메일·구글 캘린더 | 듀엣 | 연결한 메일과 일정을 확인하고, 승인받은 메일을 보낼 수 있습니다. |

### 버드 출시 첫 주 평가

12월 18일 오후 8시 랭커 집계에서 버드는 국내 무료 앱 순위에서 **아이폰 3위, 구글 플레이 5위**였습니다. 같은 날 한국 앱스토어 평점은 **5점 만점에 4.5점**이었고 평가 107개가 등록돼 있었습니다. 공개 후기에는 지도·페이·메일을 함께 쓰기 편하다는 반응과 처리 속도가 빨라졌으면 한다는 의견이 있었습니다. [국내 무료 앱 순위](https://rankrapp.com/ko/charts/kr/), [한국 앱스토어 평가 및 리뷰](https://apps.apple.com/kr/app/%EB%B2%84%EB%93%9C-ai-%EC%96%BC%EB%A6%AC%EB%B2%84%EB%93%9C/id6838129845)

파이낸셜뉴스 기자가 토요일 저녁에 가족과 갈 식당을 찾자, 버드는 최근 1년치 네이버 예약 내역 20건을 참고해 강남의 중식당 세 곳을 추천했습니다. 기자가 이후 추천받은 식당 한 곳에 오후 7시 3인 예약을 요청하니 홀과 룸이 모두 가능하다고 안내했습니다. 기자는 홀을 고른 뒤 예약번호를 받았습니다. 평소 어떤 식당을 찾는지 다시 설명하거나 지도 앱을 따로 열 필요가 없었습니다. [파이낸셜뉴스 식당 예약 체험기](https://www.fnnews.com/news/202612161411510515)

뉴스핌 기자도 기존 예약 내역에서 단골 미용실을 찾고 원하는 디자이너의 빈 시간을 안내받았습니다. 대화로 선택지를 하나씩 고르던 기자는 답답해서 직접 입력할 예약 화면을 열어 달라고 했습니다. 서울발 부산행 KTX를 요청했을 때는 열차편이 바로 나왔습니다. 필수 동의를 마치고 보니 빈자리가 없었고, 다른 열차를 찾아 달라고 한 뒤에는 몇 분을 더 기다렸습니다. [뉴스핌 미용실·열차 예약 체험기](https://www.newspim.com/news/view/20261218000923)

이데일리 기자는 버드가 감바스 재료를 컬리N마트 장바구니에 담는 데 약 5분을 기다렸습니다. 더 싸게 담아 달라고 하자 버드는 예상 금액이 5,570원 줄었다고 답했습니다. 바뀐 장바구니에는 글루텐프리 파스타 대신 밀로 만든 마카로니가 들어 있었습니다. [이데일리 장보기 체험기](https://www.edaily.co.kr/News/Read?mediaCodeNo=257&newsId=01282486645679504)

조선비즈가 소개한 인천발 오사카행 5인 항공권 조회도 약 5분이 걸렸습니다. 가장 싸다고 나온 항공권은 특정 카드 이용 실적을 채워야 그 가격에 살 수 있었습니다. 장보기에서는 바뀐 재료를, 항공권에서는 할인을 받을 수 있는지 다시 살펴야 했습니다. [조선비즈 항공권 조회 사례](https://biz.chosun.com/it-science/ict/2026/12/16/VLRXU4SKAVHIXFV7AVVLIITP4A/)

네이버는 쿠폰을 적용한 가격 비교와 예약 가능한 객실의 가격 조회 등 일부 작업에서 버드가 다른 비서보다 **최대 약 8배 빨랐다**고 밝혔습니다. 공개 발표에는 비교 대상과 작업별 소요 시간이 없습니다. 체험기에서 약 5분이 걸린 장바구니 구성과 항공권 조회는 별개의 작업이라 이 발표만으로 속도를 비교하기는 어렵습니다. [네이버 속도 발표](https://navercorp.com/media/pressReleasesDetail?seq=10035002)

### 가입 대기와 개인정보 처리

앱 이름은 ‘버드 - AI 얼리버드’입니다. 만 19세 이상 개인 네이버 계정으로 실명 인증과 휴대전화 본인 인증을 거쳐 이용합니다. 대기 화면이 뜨면 입장 알림을 신청해 두세요. 초대 링크는 버드를 이미 쓰는 친구에게 받을 수 있습니다. [앱스토어](https://apps.apple.com/kr/app/%EB%B2%84%EB%93%9C-ai-%EC%96%BC%EB%A6%AC%EB%B2%84%EB%93%9C/id6838129845), [구글 플레이](https://play.google.com/store/apps/details?hl=ko&id=com.naver.nep), [입장 순서 안내](https://help.naver.com/service/30057/contents/25854?lang=ko)

{{media:bird-controls}}

네이버는 요청을 처리하고 답변을 만들기 위해 이용자가 입력하거나 요청한 정보와 그 처리 과정에서 나온 정보를 미국의 오픈AI와 구글에 위탁한다고 안내합니다. 두 업체는 맡은 일을 마칠 때마다 해당 정보를 지체 없이 파기합니다. 어떤 요청에서 연결한 메일의 원문이 전송되는지는 안내에 나와 있지 않습니다. [버드 개인정보 처리 안내 6항](https://help.naver.com/service/30057/contents/25904?lang=ko)

식당 한 곳을 예약할 땐 지금처럼 직접 지도에서 바로 하는 게 편합니다. 가게 몇 곳의 빈 시간을 알아보고 예약까지 한 번에 잡아 준다면 버드를 써 봐도 괜찮아 보입니다.
