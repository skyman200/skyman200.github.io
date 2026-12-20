---
Title: "[바이브 코딩 실전기 44편] 29분 58초에 올린 네 파일, 9,950바이트 — 블로그 RSS를 남의 프록시로 읽는 첫 홈페이지, 오늘 열면 '비포 & 애프터' 칸이 비어 있다 | 김강훈 교수"
URL: "https://skyman200.github.io/vibe-coding/redcore-pilates-site/"
Markdown: "https://skyman200.github.io/vibe-coding/redcore-pilates-site/index.md"
Author: "김강훈 (동의과학대학교 교수 · DIT AI 허브센터 팀장)"
Description: "레드코어 필라테스의 첫 홈페이지(저장소 skyman200/redcore-pilates-site, 공개). 2025-11-02 23:01:06~23:31:04 KST 29분 58초·커밋 7개(모두 GitHub 웹 UI, verified true)·파일 4개 310줄 9,950바이트(index.html 80줄 2,972B·yangsan.html 60줄 2,216B·hwamyoung.html 60줄 2,222B·css/style.css 110줄 2,540B). CSS 규칙 23개(미디어쿼리 5개 포함)·선언 87개·색 13개·변수 2개 미사용, 100vh 히어로+overflow hidden, 배경은 via.placeholder.com 1920×1080(8,050B), 첫 커밋의 ../images/hero.jpg는 저장소에 없었다. 세 페이지 모두 네이버 블로그 RSS(102KB·50건)를 제3자 프록시 api.allorigins.win으로 읽는다. 2026-12-20 실측: 프록시는 522/500/500(응답 19.3초·브라우저 13.4초) → '비포 & 애프터' 칸 0개, 지점 페이지도 빈칸(오류 문구 없음). 프록시가 응답한다고 가정해 실제 RSS를 넣으면 최신 3건이 뜨고 '비포/애프터' 필터 일치 0건(폴백), YANGSAN 5건·HWAMYOUNG 3건. 그러나 blogthumb 이미지는 Referer가 있으면 403(613B, ERR_BLOCKED_BY_ORB), no-referrer면 200(155,956B·365px). 390×667에서 피드가 뜨면 카드 678px가 뷰포트를 넘어 위 5px·아래 5px가 잘리고 스크롤 불가(docH 667). robots.txt·sitemap.xml·favicon 404(9,379B), description·OG·JSON-LD 없음, HTTP 200·gzip 1,333B·last-modified 2025-11-02 14:31:35 GMT. 메뉴 PHYSIO THERAPY는 마지막 커밋에서 hwamyoung.html→yangsan.html로 되돌아갔고, 주소는 공식 증산역로 163 재승프라자 605호와 다르게 '중산연로 163 재송프라자 605호'로 남아 있다."
Published: "2026-12-20"
Updated: "2026-12-20"
Site: "https://skyman200.github.io"
---

Vibe Coding Case 44 · redcore-pilates-site (skyman200.github.io/redcore-pilates-site/)

# [바이브 코딩 실전기 44편] 29분 58초에 올린 네 파일, 9,950바이트 — 블로그 RSS를 남의 프록시로 읽는 첫 홈페이지, 오늘 열면 '비포 & 애프터' 칸이 비어 있다

2025년 11월 2일 23시 01분 06초에 첫 파일이 올라왔고, 23시 31분 04초에 마지막 커밋이 들어왔습니다. **29분 58초**, 커밋 7개, 파일 4개, 310줄, 9,950바이트. 레드코어 필라테스의 첫 홈페이지 `redcore-pilates-site`가 그렇게 만들어졌습니다. 1년이 지난 오늘(2026-12-20) 이 주소는 GitHub Pages에서 HTTP 200으로 열립니다. 그러나 화면 아래 **'비포 & 애프터'** 칸은 비어 있습니다 — 블로그 글을 끌어오는 중계 서버가 오늘 오류를 내고, 코드는 그 오류를 조용히 삼키기 때문입니다.

**작성자** 김강훈 교수 (동의과학대학교 물리치료과 교수·학과장 / DIT AI 허브센터 팀장)

**발행일** 2026년 12월 20일

**대상** `skyman200/redcore-pilates-site` (공개 저장소) · `skyman200.github.io/redcore-pilates-site/` · **근거** 저장소 커밋·파일 실측 + 2026-12-20 16:32~16:45 KST HTTP·브라우저 실측

> **근거의 범위.** 이 글은 세 종류의 문장을 섞지 않습니다. ① **저장소 기록** — 공개 저장소 `skyman200/redcore-pilates-site`를 클론해 직접 읽은 커밋 7개·파일 4개와 GitHub API가 돌려준 메타데이터. ② **오늘 실측** — 2026-12-20 16:32~16:45 KST에 운영 주소와 그 코드가 부르는 외부 주소들에 직접 요청한 응답, 그리고 원격 브라우저(1920×945)와 로컬 헤드리스 크로미움(1920×945·1440×900·390×844·390×667)에서 렌더하며 잰 값. ③ **실험** — 중계 서버가 응답하지 않는 오늘이어도 "응답하던 날 화면이 어땠을지"를 보려고, 로컬 브라우저에서 그 요청 하나만 실제 RSS 응답으로 바꿔 렌더해 본 결과(본문에서 **모의 응답**이라고 적습니다). ③은 실제 운영 상태가 아니라 재현 실험입니다. ④ **미확인** — 실제 방문자 수, 1년 사이 이 사이트를 본 사람, 중계 서버의 장애 이력, 네이버 검색 노출. 미확인은 "확인하지 않았다"고 적었습니다.

이 연재에는 이미 재활·필라테스 센터의 **두 번째** 사이트(26편 `redcoretraining`, 2025-11-26 시작)가 나왔습니다. 이번 44편은 그보다 **24일 앞선 첫 번째 홈페이지**입니다. 규모는 비교가 안 될 만큼 작습니다 — 9,950바이트, 310줄. 그런데 작은 파일 네 개가 오늘 어떤 식으로 동작하고, 어디서 조용히 멈추는지가 이 네 파일 안에 다 들어 있습니다.

## 01 한눈에 — 커밋 7개, 파일 4개, 310줄, 9,950바이트

| 항목 | 저장소 기록 (2025-11-02) | 오늘 실측 (2026-12-20) |
| --- | --- | --- |
| 저장소 | `skyman200/redcore-pilates-site` · **공개** · 비포크 · 13 KB | GitHub API: `visibility: public` · `size: 13` · `fork: false` · `description: null` · `homepage: null` · topics 0 · license 없음 |
| 만든 시각 | 2025-11-02 22:59:52 KST(13:59:52Z) | 저장소 생성 **1분 14초 뒤** 첫 커밋 |
| 커밋 | 7개, 2025-11-02 23:01:06~23:31:04 KST | 간격 합계 **29분 58초** · 7개 모두 `verified: true` · 커밋터 `GitHub` |
| 파일 | HTML 3개 + CSS 1개 | **310줄 · 9,950바이트** — `index.html` 80줄 2,972B · `yangsan.html` 60줄 2,216B · `hwamyoung.html` 60줄 2,222B · `css/style.css` 110줄 2,540B |
| 언어 | HTML · CSS | GitHub languages: HTML 7,410B · CSS 2,540B (합이 정확히 9,950B) |
| 배포 | GitHub Pages | `has_pages: true` · `https://skyman200.github.io/redcore-pilates-site/` **HTTP/2 200 · 2,972B** |
| 글 목록 | 네이버 블로그 RSS `redcore2021` | RSS **104,381B · 50건** · 제3자 프록시 `api.allorigins.win` 경유 → 오늘 **실패(522/500)**, 화면에 0건 |
| README · 빌드 · 테스트 · CI | — | **전부 없음** (README 0 · package.json 0 · 테스트 0 · 워크플로 0) |

- **무엇인가**: 레드코어 필라테스(양산점·화명점)의 **첫 홈페이지**입니다. 한 화면짜리 소개(점 이름·두 지점 버튼·메뉴 3개·양산점 연락처)에, 네이버 블로그 글을 실시간으로 끌어와 '비포 & 애프터' 목록으로 보여 주는 스크립트가 붙어 있습니다.
- **어떻게 만들었나**: 7개 커밋의 작성자 표기는 `skyman200 <skyman200@naver.com>`이고 커밋터는 전부 `GitHub <noreply@github.com>`입니다. GitHub API 검증도 7개 모두 `verified: true`(reason `valid`)입니다. 즉 **로컬 터미널이 아니라 GitHub 웹 화면에서 파일을 만들고 고쳐 커밋한 기록**입니다. 43편 `my-dept-home`과 같은 방식입니다.
- **지금 상태**: 코드는 2025-11-02 23:31 이후 **한 번도 바뀌지 않았습니다**. 1년 1개월이 지난 오늘도 같은 9,950바이트가 그대로 200으로 열립니다.

## 02 저장소 — 29분 58초의 일곱 커밋

커밋 로그 전문입니다. 일곱 줄이 전부입니다.

| 해시 | 시각(KST) | 간격 | 제목 | 바뀐 것 |
| --- | --- | --- | --- | --- |
| `167440d` | 23:01:06 | 저장소 생성 +1분 14초 | Create index.html | `index.html` +34줄 |
| `0eab5c8` | 23:02:54 | 1분 48초 | Create style.css | `css/style.css` +110줄 |
| `20dfa3c` | 23:05:14 | 2분 20초 | Update style.css | 1줄 고침 — 배경 `../images/hero.jpg` → `via.placeholder.com` |
| `ec0a22a` | 23:16:25 | 11분 11초 | Update index.html | 5줄 고침 — `href="#"` 다섯 개를 실제 주소로 |
| `6aeedb7` | 23:18:47 | 2분 22초 | Create yangsan.html | `yangsan.html` +60줄 |
| `f62a1f1` | 23:20:50 | 2분 03초 | Create hwamyoung.html | `hwamyoung.html` +60줄 |
| `629eefb` | 23:31:04 | 10분 14초 | Add featured before-after section on homepage | `index.html` +69/−23줄 |

- **합계**: 29분 58초 · 순증 34 + 110 + 0 + 0 + 60 + 60 + 46 = **310줄**. 마지막 커밋이 69줄을 더하고 23줄을 지워(들여쓰기를 걷어내고 스크립트를 붙임) `index.html`이 34줄에서 80줄이 됐습니다.
- **1분 14초**: 저장소 생성(22:59:52 KST) 뒤 첫 커밋까지가 1분 14초입니다. 저장소를 만들고 바로 GitHub 웹 편집기로 첫 파일을 만든 흐름입니다.
- **배경 이미지의 출처가 바뀐다**: 두 번째 커밋 `style.css`는 배경을 `url('../images/hero.jpg')`로 적었습니다. 그런데 이 저장소에는 `images` 폴더도, `hero.jpg`도 **한 번도 들어온 적이 없습니다**. 2분 20초 뒤 세 번째 커밋이 그 줄을 외부 주소 `https://via.placeholder.com/1920x1080`으로 바꿉니다. 실제 센터 사진이 아니라 **빈자리를 채우는 회색 안내판**입니다.
- **3분 동안의 링크**: 첫 `index.html`의 다섯 링크는 전부 `href="#"`였습니다. 11분 뒤 커밋에서 지점 버튼 둘은 `yangsan.html`·`hwamyoung.html`, 메뉴는 `PILATES`→`yangsan.html` · `PHYSIO THERAPY`→`hwamyoung.html` · `INSTAGRAM`→`instagram.com/redcorepilates`로 바뀝니다.
- **그런데 마지막 커밋이 메뉴 하나를 되돌린다**: 지금 `index.html`의 19~20번째 줄을 보면 `PILATES`와 `PHYSIO THERAPY`가 **둘 다 `yangsan.html`**을 가리킵니다. 3번째 커밋에서 화명점으로 연결해 두었던 `PHYSIO THERAPY`가 마지막 커밋에서 양산점으로 바뀐 것입니다. 페이지 전체를 다시 붙여 넣으며 생긴 회귀(regression)로 보입니다 — 추정이지만, 같은 커밋에서 주소 한 글자(중산역로→중산연로)가 고쳐진 것을 보면 손으로 다시 입력한 흔적입니다. 그 결과 화명점 페이지로 가는 길은 큰 버튼 `REDCORE HWAMYOUNG` 하나만 남았습니다.
- **커밋 메시지**: 일곱 개 중 다섯 개가 GitHub 웹 편집기의 기본 문구(`Create ...`, `Update ...`)입니다. 마지막 하나만 `Add featured before-after section on homepage`로 직접 쓴 설명입니다.

## 03 파일 — 310줄의 구성

| 파일 | 줄 | 바이트 | 문자 | 한글 | 인라인 스크립트 |
| --- | --- | --- | --- | --- | --- |
| `index.html` | 80 | 2,972 | 2,876 | 48 | 45줄 1,827자 |
| `yangsan.html` | 60 | 2,216 | 2,172 | 22 | 39줄 1,549자 |
| `hwamyoung.html` | 60 | 2,222 | 2,178 | 22 | 39줄 1,551자 |
| `css/style.css` | 110 | 2,540 | 2,434 | 53 | — |
| **합계** | **310** | **9,950** | **9,660** | **145** | **123줄 4,927자** |

- **탭 0 · CRLF 0 · 전부 LF**입니다. `hwamyoung.html`과 `yangsan.html`은 스크립트 안의 카테고리 문자열(`YANGSAN`↔`HWAMYOUNG`)만 다르고 **나머지는 한 글자도 다르지 않습니다**(치환 비교로 확인).
- **`index.html` 구간**: 1~8줄 `<head>`(doctype·`html lang="ko"`·charset·viewport·title·CSS 링크) · 9~31줄 마크업(히어로·패널·카드·버튼 2·메뉴 3·연락처 2줄·`<h2>비포 & 애프터</h2>`·빈 `#featured`) · 32~78줄 인라인 스크립트 · 79~80줄 닫는 태그.
- **지점 페이지 구간**: 1~8줄 head · 9~18줄 마크업(제목·빈 `#posts`·홈으로 버튼 1개) · 19~58줄 스크립트 · 59~60줄 닫기.
- **정적 태그 세기(`index.html`)**: `div` 7 · `a` 5 · `p` 2 · `h1` 1 · `h2` 1 · `nav` 1 · `span` 1 · `br` 1 · `script` 1 · `link` 1 · `meta` 2. 정적 `<img>`는 **0개**(스크립트 안 정규식에 `<img`라는 글자가 있을 뿐), `main`·`header`·`footer`·`form`·`button`은 **0개**입니다.
- **없는 파일**: README, 라이선스, `package.json`, 빌드 설정, `robots.txt`, `sitemap.xml`, `favicon.ico`, 이미지 폴더. 저장소 안에는 이 네 파일이 전부입니다.

## 04 화면 — 100vh 검은 무대 위 유리 카드 하나

`index.html`의 화면은 `div.hero` 안에 세 겹입니다 — 왼쪽 어두운 패널(`.overlay-left`), 가운데 카드(`.content`), 맨 뒤 배경(`.hero-bg`). CSS는 주석 포함 110줄이고, 주석을 빼면 규칙 **18개** + 미디어쿼리 1개(안쪽 규칙 5개) = **23개 규칙 블록**, 선언 **87개**입니다.

| 항목 | 값 |
| --- | --- |
| 색 | **13개** — 전부 흰색·검정 계열의 `rgba`/`#fff`/`#000`/`#111`. 유채색 0개 |
| CSS 변수 | 4개 정의(`--glass-bg` `--glass-border` `--accent` `--btn-bg`), **쓰이는 것은 2개**, `--glass-bg`·`--btn-bg`는 **0회 사용** |
| `#root` | 선택자 `html,body,#root`에 있으나 페이지에 `#root` 요소 **없음** |
| 글꼴 | 웹폰트 0 — `-apple-system, BlinkMacSystemFont, "Noto Sans KR", "Apple SD Gothic Neo", sans-serif` |
| 둥글기 · 그림자 · 그라데이션 | `border-radius` 2 · `box-shadow` 1 · `linear-gradient` 2 |
| 효과 | `backdrop-filter: blur(6px) saturate(120%)` 1 · `filter: contrast(.9) brightness(.7)` 1 · `transform: scale(1.02)` 1 |
| `transition` · `animation` · `calc()` · `!important` | **각 0** |
| 미디어쿼리 | `@media (max-width:900px)` **1개** — 카드 폭 86%, 패딩 28px, 왼쪽 패널 숨김, 제목 28px 가운데 정렬 |
| 높이 | `html,body,#root{height:100%}` · `body{height:100vh}` · `.hero{height:100vh; overflow:hidden}` · `background:#000` |

**배경은 사진이 아니다.** `.hero-bg`의 `background-image`는 `https://via.placeholder.com/1920x1080`입니다. 오늘 직접 내려받아 보니 HTTP 200 · `image/png` · **8,050바이트**짜리 회색 자리표시 이미지입니다. `filter: contrast(.9) brightness(.7)`로 어둡게 깔려 검은 무대가 되고, 그 위에 왼쪽 42% 너비의 그라데이션 패널(`rgba(0,0,0,.6)`→`.35`)이 로고처럼 놓입니다. 실제 센터 사진·로고·지도는 어디에도 없습니다.

**오늘 잰 카드 크기**(피드가 비어 있는 live 상태)입니다.

| 뷰포트 | 카드 위치·크기 | 왼쪽 패널 | 제목 글자 | 문서 높이 | 가로 넘침 |
| --- | --- | --- | --- | --- | --- |
| 1920×945 | 595,242 · **730×461** | 보임 | 34px | 945 | 없음 |
| 1440×900 | 446,220 · **547×461** | 보임 | 34px | 900 | 없음 |
| 390×844 | 27,218 · **335×408** | 숨김 | 28px | 844 | 없음 |
| 390×667 | 27,130 · **335×408** | 숨김 | 28px | 667 | 없음 |

**링크는 다섯 개**입니다. ① `REDCORE YANGSAN` → `yangsan.html` ② `REDCORE HWAMYOUNG` → `hwamyoung.html` ③ `PILATES` → `yangsan.html` ④ `PHYSIO THERAPY` → `yangsan.html`(원래 화명점이었으나 마지막 커밋에서 바뀜) ⑤ `INSTAGRAM` → `https://instagram.com/redcorepilates`(`target="_blank"`). 메뉴 3개 중 1개만 외부로 나가고 2개는 같은 양산점 페이지를 가리킵니다. 지점 페이지에는 `홈으로 돌아가기` 링크 하나뿐입니다.

**연락처는 양산점 것만 두 줄**입니다.

- `[레드코어 양산점] 055.367.7985`
- `경남 양산시 중산연로 163 재송프라자 605호`

그런데 이 주소는 공개된 공식 표기와 다릅니다. 한국직업능력연구원 민간자격정보서비스의 기관 정보(`pqi.or.kr`)에는 같은 전화번호(055-367-7985)와 함께 **`경상남도 양산시 물금읍 증산역로 163 재승프라자 605호`**로 적혀 있습니다(검색으로 확인한 공개 등록 정보). 첫 커밋의 주소는 `중산역로 163`이었고 마지막 커밋에서 `중산연로 163`으로 한 글자 바뀌었습니다 — 도로명 `증산역로`, 건물명 `재승프라자`, 읍면 `물금읍`은 그대로 다른 글자로 남아 있습니다. 화명점 페이지에는 전화번호도 주소도 **없습니다**.

## 05 스크립트 — 남의 서버를 거쳐 네이버 블로그를 읽는다

세 페이지 모두 스크립트가 하나씩 붙어 있고, 하는 일은 같습니다 — **네이버 블로그 RSS를 제3자 프록시로 받아 화면에 그립니다**.

1. `fetch('https://api.allorigins.win/get?url=' + encodeURIComponent('https://rss.blog.naver.com/redcore2021.xml'))`
2. 응답 JSON의 `contents`(XML 문자열)를 `DOMParser`로 파싱
3. `index.html`: 50건을 제목+설명에서 `/비포|애프터|before|after/i`로 거르고, 일치가 0건이면 최신 3건을 그대로 쓰고, 각 항목의 첫 `<img src="...">`와 제목을 카드로 붙임
4. `yangsan.html`·`hwamyoung.html`: `category`에 각각 `YANGSAN`·`HWAMYOUNG`이 들어간 글의 제목을 링크 목록으로 붙임, 성공했는데 0건일 때만 `게시글이 없습니다.`

**RSS 자체는 오늘도 살아 있습니다.** 직접 받아 보면 `https://rss.blog.naver.com/redcore2021.xml`은 HTTP 200 · `text/xml;charset=UTF-8` · **104,381바이트**입니다. 채널 제목은 `화명동 필라테스 양산 필라테스 레드코어`, 글은 **50건**(2025-06-24 10:53 KST ~ 2026-11-20 19:37 KST), 카테고리는 `REDCORE` 24 · `Article` 10 · `Anatomy` 6 · `YANGSAN` 5 · `HWAMYOUNG` 3 · `Pilates Movement` 1 · `Pilates Story` 1입니다. 글 50건 중 **49건**의 RSS 설명(372~654자, 평균 565자)에 `blogthumb.pstatic.net`의 이미지 태그가 들어 있고, 첫 `<img src="...">` 정규식과 맞는 것도 49건 전부입니다.

그런데 **브라우저에서 이 RSS로 바로 `fetch`를 할 수 없습니다.** 오늘 `Origin: https://skyman200.github.io`를 붙여 보내 봤지만 응답 헤더에 `access-control-allow-origin`이 없습니다. 그래서 코드는 `api.allorigins.win`이라는 무료 CORS 중계 서비스를 거칩니다. 남의 서버가 대신 받아서 대신 넘겨주는 구조입니다.

**오늘의 그 서버는 정상이 아닙니다.** 같은 주소에 여러 번 요청한 결과입니다.

| 요청 | 결과 | 크기 | 시간 |
| --- | --- | --- | --- |
| `get?url=https://rss.blog.naver.com/redcore2021.xml` | **HTTP 522** (`error code: 522`) | 16B | 19.3초 |
| `get?url=https://example.com` 1차 | HTTP 200 | 735B | 7.0초 |
| 같은 요청 2차 | **HTTP 500** | 177B | 6.6초 |
| `/raw?url=…redcore2021.xml` | **HTTP 500** | 177B | 8.0초 |
| 원격 브라우저에서 라이브 페이지 로드 | 요청 **13,409ms** 뒤 실패, `#featured` 자식 **0개** | — | — |

`allorigins` 응답이 `{contents: "..."}` JSON이 아니면 `data.contents`가 비거나 `res.json()`이 예외를 냅니다. 코드는 `try/catch`로 **`console.error` 한 줄만 남기고** 끝입니다. 화면에는 로딩 표시도, 오류 문구도, 재시도도 없습니다. 그래서 오늘 `index.html`을 열면 제목 아래에 **'비포 & 애프터'라는 제목만 덩그러니 남습니다**. 지점 페이지는 더 조용합니다 — `게시글이 없습니다.`는 요청이 **성공**했는데 걸러진 글이 0건일 때만 나오므로, 오늘처럼 요청이 실패하면 그 문구조차 안 보이고 빈 카드만 남습니다.

**모의 응답으로 "중계 서버가 살아 있던 날"을 재현했습니다.** 로컬 헤드리스 크로미움에서 `api.allorigins.win` 요청 하나만 실제 RSS 원문으로 돌려주게 바꾸고 렌더한 결과입니다.

| 페이지 | 결과 | 내용 |
| --- | --- | --- |
| `index.html` | 카드 **3개** | 최신 글 3건 — `양산 필라테스ㅣ겨울철 유독 몸이 뻣뻣한 이유? warm up의 효과` · `화명동필라테스 ㅣ턱관절 통증, 정말 턱만의 문제일까요? …` · `화명동필라테스 ㅣ어깨가 뻐근하고 팔이 저리다면? …` |
| `index.html` — 필터 | 일치 **0건** | 50건 중 제목+설명에 `비포/애프터/before/after`가 있는 글 **0건** → `filtered.length > 0 ? … : items.slice(0,3)` 폴백으로 최신 3건이 '비포 & 애프터' 자리에 들어감 |
| `yangsan.html` | 목록 **5개** | `YANGSAN` 카테고리 5건 전부 |
| `hwamyoung.html` | 목록 **3개** | `HWAMYOUNG` 카테고리 3건 전부 |

**그런데 이미지는 그렇게 해도 안 뜹니다.** 모의 응답에서 카드 3개의 `<img>`가 가리키는 `blogthumb.pstatic.net` 주소는, **Referer 헤더가 붙으면 HTTP 403**(613B, `text/html`)을 돌려줍니다. Referer 없이 직접 요청하면 HTTP 200 · `image/png` · **155,956바이트**입니다. 페이지에서 이미지를 불러오면 브라우저가 `Referer: https://skyman200.github.io/redcore-pilates-site/`를 보내므로, 헤드리스 크로미움에서는 세 장 모두 `net::ERR_BLOCKED_BY_ORB`로 실패하고 `naturalWidth`가 **0**이었습니다. `alt` 속성도 없습니다. 반대로 `<img>`에 `referrerpolicy="no-referrer"`를 붙여 다시 불러오게 하면 세 장 모두 `naturalWidth` **365**로 정상 로드됐습니다 — 막고 있는 것은 **딱 Referer 하나**입니다. 지금 코드에는 그 속성이 없습니다.

- **신뢰 경계**: 공개 블로그 RSS를 중계하는 것뿐이라 비밀 정보가 오가는 것은 없습니다. 다만 이 구조에서는 **남의 서버가 돌려준 XML이 곧 화면**입니다. 제목은 `textContent`로 넣어 안전하지만, 링크(`a.href = link`)와 이미지 주소(`img.src = imgSrc`)는 검증 없이 넣습니다. RSS 원문이 바뀌면 `javascript:` 주소가 링크로 들어올 여지가 있습니다(오늘 RSS에는 없음).
- **중복 코드**: 세 페이지에 같은 역할의 스크립트가 123줄·4,927자 들어 있고, `index.html`과 지점 페이지가 공유하는 줄은 11개뿐입니다. 각 페이지에 복사·수정돼 들어간 상태입니다.

## 06 레이아웃 — 100vh와 overflow:hidden이 만든 절단

`.hero`는 `height:100vh; overflow:hidden`, `body`도 `height:100vh`입니다. 카드가 뷰포트보다 길어지면 **잘리고, 스크롤할 수 없습니다**. 피드가 비어 있는 오늘은 카드가 짧아 아무 문제가 없지만, 모의 응답으로 카드 3개가 들어오면 이렇게 됩니다.

| 뷰포트 | 피드 없음(live) 카드 높이·하단 | 피드 3건(모의) 카드 높이·하단 | 잘림 |
| --- | --- | --- | --- |
| 1920×945 | 461 · 703 | **659** · 802 | 없음 |
| 1440×900 | 461 · 680 | **677** · 788 | 없음 |
| 390×844 | 408 · 626 | **678** · 761 | 없음 |
| 390×667 | 408 · 537 | **678** · 위 **−5**, 아래 672 | **위 5px·아래 5px 잘림, 스크롤 불가** |

390×667은 아이폰 SE 정도의 화면입니다. 이 크기에서 피드가 뜨면 카드 윗부분(제목 첫 줄 위)이 화면 밖으로 나가고 아랫부분도 5px 잘립니다. 문서 높이는 뷰포트와 같은 667px로 남아 **스크롤해도 더 볼 수 없습니다**. 원인은 두 줄입니다 — `.hero`의 `overflow:hidden`과 `height:100vh`. 390×844(최신 아이폰)에서는 아슬아슬하게 들어갑니다(카드 하단 761, 여유 83px). 이 값들은 피드가 실제로 떴을 때를 모의로 잰 것이고, 실제 운영에서 피드가 뜬 화면은 오늘 확인하지 못했습니다(중계 서버 실패).

## 07 오늘의 실측 — HTTP 200, 그리고 없는 것들

운영 주소 `https://skyman200.github.io/redcore-pilates-site/`의 응답입니다.

| 항목 | 값 |
| --- | --- |
| 상태 | **HTTP/2 200** · `content-type: text/html; charset=utf-8` · `content-length: 2972` |
| gzip 전송 | index **1,333B** · CSS 1,196B · yangsan 1,055B · hwamyoung 1,061B |
| `last-modified` | `Sun, 02 Nov 2025 14:31:35 GMT` (= 23:31:35 KST, 마지막 커밋 31초 뒤) |
| `etag` | `"69076b47-b9c"` |
| `cache-control` | `max-age=600` |
| 보안 헤더 | `strict-transport-security: max-age=31556952` 있음 · `access-control-allow-origin: *` 있음 |
| 없는 헤더 | **CSP · `x-content-type-options` · `referrer-policy` · `x-frame-options`** |
| 서버 | `server: GitHub.com` · `via: 1.1 varnish` · `x-cache: HIT` · `x-served-by: cache-bfi-krnt7300041-BFI` |
| `http://` 접속 | **301** → `https://…/redcore-pilates-site/` |
| 없는 주소 | `robots.txt` · `sitemap.xml` · `favicon.ico` · 임의 경로 모두 **404 · 9,379B** (GitHub Pages 기본 404) |
| 파비콘 | 사이트에 없어서 브라우저가 호스트 루트 `/favicon.ico`를 대신 받아감(17,990B 전송) |

브라우저 실측(원격 Chrome 1920×945): DCL **600ms** · load **2,027ms** · 리소스 요청 **4개** — `css/style.css` 270ms · `via.placeholder.com/1920x1080` 1,424ms · `api.allorigins.win` **13,409ms(실패)** · `/favicon.ico` 234ms. 페이지 자체(HTML+CSS)는 5.5KB 안팎의 아주 가벼운 정적 문서입니다. 시간을 쓰는 것은 전부 외부 두 곳(자리표시 이미지, 중계 서버)입니다.

**없는 것을 세어 보면 이렇습니다.**

- **헤드**: `<meta>` 2개(charset·viewport) + `<title>` + `<link rel="stylesheet">` 1개. **`meta description` 0 · keywords 0 · author 0 · canonical 0 · OG/Twitter 카드 0 · JSON-LD 0 · favicon 0**. 제목은 `레드코어 필라테스` / `REDCORE Pilates - Yangsan` / `REDCORE Pilates - Hwamyoung`입니다. 링크를 공유해도 미리보기 카드가 뜨지 않습니다.
- **크롤링**: `robots.txt` 없음, `sitemap.xml` 없음, `noindex`도 없음 → 검색엔진에는 그대로 색인될 수 있는 공개 페이지입니다.
- **접근성**: `<main>`·`<header>`·`<footer>` **0개**, `<nav>` 1개, 제목은 `h1` 1·`h2` 1. 스크립트가 만드는 이미지에 **`alt` 없음**, 비동기로 늘어나는 목록에 `aria-live` 없음, `:focus` 스타일 없음(링크 밑줄 제거만 함), 연락처 글자 **12px**, 메뉴 이름이 영문(`PILATES`·`PHYSIO THERAPY`)뿐, `target="_blank"` 링크에 `rel` 없음. 검은 바탕에 흰 글자는 명목상 대비가 높지만(21:1), 부제·연락처는 `opacity .85~.9`, 카드는 반투명 그라데이션 위에 놓여 실제 배경에 따라 달라집니다.
- **운영 도구**: 분석 스크립트 0, 테스트 0, CI 0. GitHub Actions 워크플로 파일도 없습니다(`Pages`는 legacy 방식).

## 08 24일 뒤의 다른 저장소 — 26편 `redcoretraining`과의 관계

이 연재 26편에서 다룬 `skyman200/redcoretraining`은 같은 센터의 **두 번째 사이트**입니다. 2025년 11월 26일 첫 커밋으로 시작해 2026년 1월 5일까지 95커밋, 코드 9,817줄 규모였습니다(26편 실측). 이번 `redcore-pilates-site`는 그 **24일 전**, 2025년 11월 2일 저녁 30분의 첫 시도입니다. 두 저장소는 이름도 구조도 완전히 다릅니다 — 여기는 HTML·CSS 네 파일의 정적 한 화면, 저기는 프레임워크와 데이터베이스를 얹은 웹앱입니다.

이 첫 홈페이지가 하려던 일은 명확합니다. ① 두 지점(양산·화명)으로 가는 문을 한 화면에 두고, ② 각 지점의 네이버 블로그 글을 자동으로 끌어와 보여 주고, ③ 그중 '비포 & 애프터' 글을 앞에 세우는 것. ①과 ③은 코드에 의도가 그대로 남아 있습니다(버튼 2개, 정규식 필터). 문제는 그 의도를 **남의 무료 중계 서버 하나**에 걸어 두었다는 점입니다. 그리고 그 서버가 오늘 응답하지 않을 때, 페이지는 아무 말도 하지 않습니다.

## 09 정리 — 9,950바이트가 오늘 말해 주는 것

1년 1개월 전 저녁 30분 동안 만든 파일 네 개를 오늘 다시 열어 보니, 작은 코드에서도 **고쳐야 할 것과 그대로 둔 것**이 또렷하게 갈렸습니다.

1. **남의 프록시는 의존성이다.** 무료 CORS 중계(`api.allorigins.win`)는 언제든 522/500을 낼 수 있고, 오늘 실제로 그랬습니다. 해법은 셋 중 하나입니다 — 중계 응답을 주기적으로 받아 정적 JSON으로 저장소에 커밋하거나(GitHub Actions), 서버리스 함수 하나를 두거나, 실패하면 최소한 "블로그에서 직접 보기" 링크라도 보여 주는 것.
2. **`catch`가 비어 있으면 실패는 안 보인다.** `console.error` 한 줄은 방문자에게 닿지 않습니다. 로딩·실패 문구, 재시도, 그리고 실패 시 블로그 링크 폴백이 필요합니다.
3. **제목과 내용이 다른 필터.** '비포 & 애프터'라는 제목 아래에 최신 글이 그대로 뜨는 폴백(`filtered.length > 0 ? … : items.slice(0,3)`)은, 글이 0건일 때 제목이 거짓말을 하게 만듭니다. 해당 글이 없으면 없다고 쓰거나, 블로그 카테고리(`REDCORE`·`YANGSAN`·`HWAMYOUNG`)처럼 RSS가 이미 주는 값을 쓰는 편이 정확합니다.
4. **핫링크 보호 한 줄.** 이미지가 안 뜨는 원인은 Referer 하나였고, `<img referrerpolicy="no-referrer">`로 세 장 모두 정상 로드됐습니다(실험). 또는 이미지를 함께 저장소에 내려받아 두면 외부 의존이 줄어듭니다.
5. **`100vh` + `overflow:hidden`는 작은 화면에서 내용을 자른다.** 390×667에서 피드가 뜨면 위아래가 5px씩 잘리고 스크롤도 안 됩니다. `min-height:100vh`와 `overflow:visible`이면 해결됩니다.
6. **주소와 링크는 커밋 한 번에 조용히 틀어진다.** 공식 주소는 `물금읍 증산역로 163 재승프라자 605호`인데 페이지에는 `중산연로 163 재송프라자 605호`로 남았고, `PHYSIO THERAPY` 메뉴는 화명점에서 양산점으로 되돌아갔습니다. 배포 전에 링크와 주소를 한 번 훑는 자동 점검(링크 체크·오타 대조)이 없으면 이런 것들은 1년을 그대로 버팁니다.
7. **파일을 올리는 일과, 올린 것이 지금 무엇을 보여 주는지 아는 일은 다릅니다.** 오늘 이 주소의 HTTP 상태는 200입니다. 그러나 방문자가 보는 것은 점 이름, 버튼 다섯 개, 연락처 두 줄, 빈 `비포 & 애프터` 제목 하나입니다. **200은 "페이지가 있다"는 뜻이지 "내용이 있다"는 뜻이 아닙니다.**

**다음에 할 일(제안)**: ① 중계 의존을 서버리스 함수나 정적 캐시로 바꾸고 실패 문구를 붙인다 ② '비포 & 애프터' 필터를 RSS 카테고리 또는 실제 태그로 바로잡는다 ③ 이미지에 `referrerpolicy="no-referrer"`를 붙이거나 내려받는다 ④ `.hero`를 `min-height:100vh; overflow:visible`로 고친다 ⑤ `meta description`·OG·`favicon`·`robots.txt`·`sitemap.xml`을 넣는다 ⑥ 주소·메뉴 링크를 고친다. 전부 합쳐 한 시간 거리입니다 — 다만 첫 저녁 30분 뒤 1년 넘게 아무도 하지 않았다는 것이 이 편의 사실입니다.
