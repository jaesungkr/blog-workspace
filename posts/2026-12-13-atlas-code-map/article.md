---
title: "Mac에서 Atlas 코드 지도로 바뀐 파일과 수정된 한 줄 찾기"
slug: atlas-code-map
date: 2026-12-13
category: "Log"
subcategory: "개발 · 디지털"
status: published
format: rich-post-v2
tags: ["Atlas", "Claude Code", "코드 리뷰"]
summary: "공개 Shelf 예제에서 책 대여 기간을 21일에서 28일로 바꾸고 지도에서 해당 파일을 찾습니다."
hero_image: assets/atlas-mac-changed-file.png
published_url: "https://dop3n.tistory.com/193"
sources: ["https://github.com/papapitufo/atlas", "https://www.robimoller.com/blog/article/2026/12/visualizing-code-helps-a-lot", "https://code.claude.com/docs/en/setup"]
---

안녕하세요. dev.log입니다.

동료가 고친 코드를 검토할 때는 수정된 줄을 읽고도 파일을 몇 개 더 열어 보곤 합니다. 숫자 하나가 달라졌다는 건 바로 보여도, 그 숫자를 어느 기능에서 가져다 쓰는지는 그 줄에 적혀 있지 않기 때문입니다. 처음 맡은 앱이라면 Atlas로 코드 지도를 펼쳐 보는 방법이 있습니다. 바뀐 파일이 어떤 기능에 속하는지, 곁에 어떤 파일이 있는지 보면서 어디부터 읽을지 정할 수 있습니다.

Mac에서는 이웃끼리 책을 빌려주는 예제 앱 Shelf로 시험했습니다. 먼저 코드를 읽는 GPT 도구인 Codex에 파일을 역할별로 묶어 달라고 했습니다. Atlas는 그 분류에 따라 ‘도서 대여’, ‘회원권 결제’ 같은 상자를 그리고 서로 연결된 파일을 선으로 이었습니다. 지도가 완성된 뒤 실습자가 책을 빌릴 수 있는 기간을 21일에서 28일로 바꿨습니다. 아래 두 장은 그 변경을 지도에서 찾아 열어 본 Mac 화면입니다.

화면 아래에서 방금 저장한 변경을 고르고 **바뀐 파일 펼치기(Open changes)**를 누르면 해당 파일이 든 상자가 열립니다. 첫 사진에서는 ‘도서 대여’ 안의 ‘대여 규칙’을 보면 됩니다. 대여 한도를 정하는 파일 **limits**에 초록 테두리가 붙어 있습니다. 이 위치를 보고 책 목록을 보여 주는 화면 파일은 일단 건너뛸 수 있습니다.

{{media:changed}}

이제 초록색 파일을 두 번 누릅니다. 첫 사진에서 읽을 파일을 골랐다면, 여기서는 그 안에서 무엇이 달라졌는지 볼 차례입니다. 책을 빌릴 수 있는 일수를 뜻하는 `LOAN_DAYS`가 두 줄에 걸쳐 보입니다. 예전 줄을 빨간색으로, 새 줄을 초록색으로 표시해서 한 자리에서 비교할 수 있습니다.

{{media:diff}}

이 숫자가 실제로 쓰이는 곳을 더 살펴보려면 같은 ‘대여 규칙’ 상자의 **대여 요청 파일(request)**을 열면 됩니다. 이 파일은 대여 기간을 정하는 파일에서 일수를 가져와 반납 예정일을 계산합니다. 동료가 이 변경을 맡겼다면 여기까지 읽고서야 ‘기간을 4주로 바꿨으니 반납일 계산에도 새 값이 쓰이겠구나’ 하고 판단할 수 있습니다.

### 따라 해 보기 · Mac에서 예제 지도 열기

**브라우저에 Shelf 상자가 보이면 기본 실습은 끝입니다.** Git, Node.js, Python 3가 설치된 Mac과 Codex를 준비합니다. 공개 예제를 사용하며 Claude 유료 구독은 필요하지 않습니다.

**1. Mac 터미널에 붙여 넣기**

Mac의 터미널 앱을 열고 아래 다섯 줄을 한 번에 붙여 넣어 실행합니다. 실습에 쓴 Atlas 0.6.0과 책 대여 앱을 준비하는 명령입니다.

```sh
mkdir atlas-book-demo && cd atlas-book-demo
git clone https://github.com/papapitufo/atlas.git atlas
git -C atlas checkout --detach 67528a00599ed5e5750969fcfd84012b5607bf7f
node atlas/demo/make-shelf.mjs "$PWD/seed"
git clone --no-local seed shelf
```

1. `mkdir`로 기존 프로젝트와 분리된 실습 폴더 `atlas-book-demo`를 만들고, 생성에 성공하면 `&&` 뒤의 `cd`로 그 안에 들어갑니다.
2. `git clone`으로 GitHub에 공개된 Atlas 소스를 `atlas` 폴더에 내려받습니다.
3. `git checkout`으로 방금 받은 Atlas 코드를 이 글에서 테스트한 시점에 맞춰 같은 버전으로 실습합니다.
4. `node`로 Atlas에 포함된 예제 생성기를 실행해 현재 폴더 아래의 `seed`에 책 대여 앱 코드와 Git 변경 이력, 제작자의 분류표를 만듭니다.
5. `seed`에서 Git에 기록된 파일과 이력만 `shelf` 폴더로 복제합니다. 제작자의 분류표는 Git에 기록되지 않아 따라오지 않으므로, 다음 단계에서 Codex가 이 폴더의 코드를 직접 분류합니다.

**2. Codex 채팅창에 붙여 넣기**

Codex에서 **atlas-book-demo** 폴더를 열고 채팅창에 아래 문장을 붙여 넣습니다.

> atlas/skills/atlas/SKILL.md의 공식 형식에 맞춰 shelf 앱의 파일을 역할별로 묶어 주세요. ‘도서 대여’ 아래에는 ‘대여 화면’과 ‘대여 규칙’을 구분해 주세요. 제작자의 예제 분류표를 복사하지 말고 shelf/.atlas/model.json만 작성해 주세요. publish는 false, editorUrl은 빈 문자열로 두고 다른 파일은 수정하지 마세요.

Codex가 작업을 마치면 **어느 파일이 어느 상자에 들어가는지 적은 분류표** `shelf/.atlas/model.json`이 생깁니다.

**3. 처음 쓴 터미널로 돌아가 실행하고 브라우저 열기**

아래 두 줄을 실행합니다. 첫 줄은 분류표로 지도를 만들고, 두 번째 줄은 그 지도를 내 Mac에서 열 수 있게 합니다. 지도를 보는 동안 이 터미널 창은 켜 둡니다.

```sh
node atlas/skills/atlas/build.mjs shelf/.atlas/model.json
python3 -m http.server 8764 --bind 127.0.0.1 --directory shelf/.atlas
```

브라우저 주소창에 `http://127.0.0.1:8764/atlas.html`을 입력합니다. **Shelf** 상자가 보이면 성공입니다. 두 번 누르면 안쪽 상자도 펼쳐집니다. 지도만 열어 보려면 여기서 마쳐도 됩니다. [Atlas 공식 예제와 사용법](https://github.com/papapitufo/atlas/tree/67528a00599ed5e5750969fcfd84012b5607bf7f#try-it-on-the-demo)

### 선택 실습 · 책 대여 기간을 21일에서 28일로 바꾸기

앞의 Mac 사진처럼 내가 바꾼 줄까지 지도에서 확인하고 싶을 때만 진행합니다.

**편집기에서 숫자 바꾸기.** `atlas-book-demo` 폴더 안의 `shelf/lib/loans/limits.ts`를 엽니다. `LOAN_DAYS = 21`에서 **21만 28로** 바꾸고 저장합니다.

**두 번째 터미널에서 변경 기록하기.** 첫 터미널은 켜 둔 채, `atlas-book-demo` 폴더에서 새 터미널을 엽니다. 아래 세 줄을 실행하면 수정한 파일이 Git에 변경 기록 한 건으로 저장되고 지도가 다시 만들어집니다.

```sh
git -C shelf add lib/loans/limits.ts
git -C shelf -c user.name="Demo Reader" -c user.email="demo@example.test" commit -m "Extend book borrowing to four weeks"
node atlas/skills/atlas/build.mjs shelf/.atlas/model.json
```

**브라우저에서 바뀐 줄 확인하기.** 지도 페이지를 새로고침합니다. 화면 아래에서 방금 저장한 **Extend book borrowing to four weeks**를 고르고 **바뀐 파일 펼치기(Open changes)**를 누릅니다. ‘도서 대여 → 대여 규칙’ 안의 **limits**를 두 번 눌러 보세요. 빨간 줄에 예전 값 **21**, 초록 줄에 새 값 **28**이 보이면 선택 실습도 끝입니다.
