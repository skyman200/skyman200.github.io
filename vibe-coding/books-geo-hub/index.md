---
Title: "[바이브 코딩 실전기 51편] 전자책 5권을 페이지 하나로 — 10분 39초·커밋 4개·14파일 +1,194/−74줄: 도서 허브 /books/에 BookSeries 1·Book 5·FAQPage 5문항, sameAs 15개, IndexNow 61 URL | 김강훈 교수"
URL: "https://skyman200.github.io/vibe-coding/books-geo-hub/"
Markdown: "https://skyman200.github.io/vibe-coding/books-geo-hub/index.md"
Author: "김강훈 (동의과학대학교 교수 · DIT AI 허브센터 팀장)"
Description: "2026-12-26 20:34·20:44 KST, 10분 39초 사이의 커밋 4개 — skyman200.github.io 3bcb0b3·3f7705a, profcook 3527b88·d8158fb — 로 e퍼플 전자책 《웹앱에 바로 쓰는 영상 용어 30가지》 전 5권의 도서 허브 /books/가 섰다. 14파일 +1,194/−74줄, HTML 800줄, JSON-LD @graph 11노드(BookSeries 1·Book 5·FAQPage 5문항·Person·WebSite·WebPage·BreadcrumbList), Book sameAs 15개(권별 YES24·리디북스·알라딘), 교보문고 미입점·밀리의서재 미확인은 제외. sitemap 54→55 URL, llms.txt·llms-full.txt 도서 블록, IndexNow 1차 55·재핑 61 URL 모두 3개 엔드포인트 200, GitHub Actions 4회 모두 성공. md_build.py에 books 1줄을 더한 뒤 범위 밖 vibe-coding md 17개가 함께 바뀌어 되돌림(12-27 재현 확인). 검색엔진·LLM 인용 반영은 아직 미관측."
Published: "2026-12-27"
Updated: "2026-12-27"
Site: "https://skyman200.github.io"
---

Vibe Coding Ops 51 · books-geo-hub (공개 정적 허브) — 2026-12-26 20:34 → 20:44 KST · 10분 39초 / 커밋 4개 = 저장소 2개

# [바이브 코딩 실전기 51편] 전자책 5권을 페이지 하나로 — 10분 39초·커밋 4개·14파일 +1,194/−74줄: 도서 허브 /books/에 BookSeries 1·Book 5·FAQPage 5문항, sameAs 15개, IndexNow 61 URL

단권 페이지 5개 대신 도서 허브 `/books/` 하나에 — BookSeries 1·Book 5·FAQPage 5문항, 확인된 3대 서점만 `sameAs` 15개, 알라딘 5권을 확인해 더한 10분, `md_build.py`가 범위 밖 17파일을 함께 바꿔 되돌린 저녁

**작성자** 김강훈 교수 (동의과학대학교 물리치료과 교수·학과장 / DIT AI 허브센터 팀장)

**발행일** 2026년 12월 27일

**대상** `skyman200/skyman200.github.io` · `skyman200/profcook` (둘 다 공개) · GitHub Pages 배포 4회 · **근거** 2026-12-27 KST 저장소·라이브 실측 + 2026-12-26 배포 로그

> **근거의 범위.** 이 글은 네 갈래를 섞지 않습니다. ① **저장소 기록** — 2026-12-27 KST에 `skyman200.github.io`를 `git pull`해 읽은 HEAD `3f7705a`의 `/books/` HTML 800줄·`index.md` 173줄, JSON-LD `@graph` 11노드, 커밋 4개(`3bcb0b3`·`3f7705a`·`3527b88`·`d8158fb`)의 diff와 파일별 `--numstat`. ② **GitHub 기록** — API가 돌려준 Actions 실행 4회의 **결론과 시각**. ③ **배포 당시의 기록** — IndexNow 응답(1차 55개 URL·재핑 61개 URL, 3개 엔드포인트 모두 200)과 라이브 바이트 수는 2026-12-26 저녁 배포 실행이 남긴 로그를 그대로 인용하고, 2026-12-27 16:35 KST에 HTTP 200·바이트 수·JSON-LD 파싱을 다시 확인했습니다. ④ **재현** — `scripts/md_build.py --md-only`를 HEAD의 임시 복사본에서 2026-12-27에 직접 돌려, 54개 Markdown 가운데 **범위 밖 17개가 함께 바뀌는 것**을 다시 확인했습니다. 다만 **Google·Naver·LLM 검색이 이 도서 허브를 인용하기 시작했는지는 관측하지 못했습니다.** "색인 요청을 마쳤다"와 "검색에 뜬다"는 다른 사실입니다.

2026년 12월 18일, e퍼플에서 《웹앱에 바로 쓰는 영상 용어 30가지》 전 5권이 PDF 전자책으로 나왔습니다. 권마다 30개, 모두 150개의 영상 용어를 담은 시리즈이고, 각 권 4,900원입니다. 8일 뒤인 12월 26일 저녁 8시 34분과 8시 44분 — **10분 39초** 사이에 — 커밋 4개가 두 저장소에 나란히 올라갔습니다. 51편은 그 10분이 만든 **도서 허브 `/books/` 하나**의 이야기입니다.

결과부터 적으면 이렇습니다. 다섯 권을 위한 페이지를 다섯 개 만들지 않고 [https://skyman200.github.io/books/](https://skyman200.github.io/books/) 한 페이지에 모았습니다. 페이지 안에는 JSON-LD `@graph` 하나에 11개 노드 — `BookSeries` 1개, `Book` 5개, `FAQPage` 1개(5문항) — 가 있고, 다섯 권 각각의 `sameAs`에는 확인한 세 서점(YES24·리디북스·알라딘)의 URL이 5×3=**15개** 붙었습니다. 같은 시리즈 `@id`를 메인 사이트와 프로필 사이트(`skyman200/profcook`)의 `Person.authorOf`가 함께 가리킵니다. 색인은 `sitemap.xml` 54→**55 URL**, `llms.txt`·`llms-full.txt` 도서 블록, IndexNow(1차 55개·재핑 61개 URL)로 요청했습니다. GitHub Actions는 4회 모두 성공했습니다.

그 10분 안에는 되돌린 일도 하나 있습니다. `scripts/md_build.py`에 `books/index.html`을 타깃으로 **한 줄**을 더하고 돌렸더니, 54개 Markdown 가운데 **범위 밖 `vibe-coding` 쪽 17개가 함께 다시 쓰였습니다.** 범위를 지키려고 그 17개는 되돌렸고, 이 글은 그 17개가 지금도 왜 어긋나 있는지 12월 27일에 다시 재 봤습니다.

50편(`cmux-iphone`)이 코드 기능을 얹은 이야기라면, 51편은 **한 시리즈를 검색과 LLM이 읽을 수 있는 형태로 세우는** 일입니다 — 구조화 데이터, `sameAs`, 정적 색인 파일, 그리고 그것을 만들고 되돌린 기록. 38편 `profcook`이 "사람에게는 사진 20MB, 기계에게는 JSON-LD 1,001줄"이라고 부른 그 계열의 전자책 판입니다.

## 01 한눈에 — 10분 39초, 커밋 4개, 14파일 +1,194/−74줄

| 항목 | 2026-12-27 KST에 바로 잰 값 |
| --- | --- |
| 저장소 | `skyman200/skyman200.github.io` (공개·GitHub Pages) · `skyman200/profcook` (공개) — 저장소 2개 |
| 기간 | 2026-12-26 20:34:11 → 20:44:50 KST = **10분 39초** (profcook 쪽은 20:34:13 → 20:44:51, 10분 38초) |
| 커밋 4개 | `3bcb0b3` (8파일 +1,055/−5) · `3f7705a` (6파일 +63/−55) · `3527b88` (6파일 +64/−2) · `d8158fb` (3파일 +12/−12) |
| 합계 | 저장소별 고유 파일 **14개**(8 + 6) · **+1,194/−74줄** |
| 도서 허브 | https://skyman200.github.io/books/ · HTML **800줄·45,229바이트** · `index.md` **173줄·11,109바이트** · canonical + `alternate` Markdown · `robots: index, follow, max-image-preview:large` · OG 10태그 |
| 구조화 데이터 | `<script type="application/ld+json">` **1개**, `@graph` **11노드** — BreadcrumbList·Person·WebSite·BookSeries·Book 5·FAQPage(5문항)·WebPage |
| `sameAs` | 그래프 전체 **22개** — Person 6 · BookSeries 1 · Book 5권 × 3 (15) |
| 색인 파일 | `sitemap.xml` 54 → **55 URL** · `llms.txt` **158줄** · `llms-full.txt` **837줄** · IndexNow 1차 **55개**·재핑 **61개** URL, 3개 엔드포인트 모두 **200** |
| 배포 | GitHub Actions 4회 모두 **success** — `51941831509`(39초)·`51941835209`(44초)·`51942964486`(36초)·`51942968199`(39초) |
| 검증 한계 | HTTP 200·`json.loads` 통과·FAQ 5/5 정규화 일치 확인. **Google·Naver·LLM 인용은 미관측**, 교보문고 미입점·밀리의서재 미확인 |

- **이 글의 한 문장**: 전자책 5권을 단권 페이지 다섯 개가 아니라 `/books/` 허브 하나에 `BookSeries` 1 + `Book` 5 + `FAQPage` 5문항으로 묶고, 확인된 세 서점만 `sameAs` 15개로 걸고, `sitemap`·`llms`·IndexNow로 색인을 요청한 10분 39초의 기록입니다.
- **한 일**: 새 페이지 `/books/`(HTML·Markdown), 메인 홈의 저서 섹션과 `Person.authorOf`, profcook의 `Person.authorOf`·푸터 저서 링크·`llms.txt`, `sitemap.xml`, `llms.txt`, `llms-full.txt`, `scripts/md_build.py` 1줄, IndexNow 2회.
- **직접 해 본 것**: 저장소 `git pull`·커밋 diff·`--numstat`·파일 읽기, JSON-LD `json.loads` 파싱과 노드·`sameAs`·FAQ 문장 대조, 라이브 `curl` HTTP 200·바이트 수, GitHub API Actions 4회 조회, `md_build.py --md-only` 임시 복사본 재현(54개 중 17개 변경).
- **못 해 본 것 / 하지 않은 것**: Google·Naver·LLM이 실제로 이 페이지를 검색 결과나 답변에 인용하는지의 관측, 교보문고·밀리의서재 입점 재확인, 네이버 인물정보 등록, 브런치·링크드인 출간 공지. IndexNow 200은 **접수**이지 색인 완료가 아닙니다.

## 02 도서 허브 `/books/` — 다섯 권을 페이지 하나에

허브 주소는 [https://skyman200.github.io/books/](https://skyman200.github.io/books/) 이고, 같은 내용의 Markdown은 [https://skyman200.github.io/books/index.md](https://skyman200.github.io/books/index.md) 입니다. 페이지 제목과 H1은 "웹앱에 바로 쓰는 영상 용어 30가지 전 5권 — 부산 AI 전문가 김강훈"이고, [YES24 시리즈 페이지](https://www.yes24.com/product/category/series/017?SeriesNumber=392899)로 5권을 한 번에 볼 수 있습니다.

| 권 | 부제 | ISBN13 | 쪽수 · 용량 | 판매처 (3곳) |
| --- | --- | --- | --- | --- |
| **1탄** | 화면 구도·촬영 샷 | 9791139075861 | 약 103쪽 · 12.51MB | [YES24](https://www.yes24.com/product/goods/207037521) · [리디북스](https://ridibooks.com/books/1745013166) · [알라딘](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410508289) |
| **2탄** | 카메라 움직임 | 9791139075854 | 약 100쪽 · 12.59MB | [YES24](https://www.yes24.com/product/goods/207037522) · [리디북스](https://ridibooks.com/books/1745013167) · [알라딘](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410508175) |
| **3탄** | 컷과 화면 전환 | 9791139075847 | 약 102쪽 · 11.76MB | [YES24](https://www.yes24.com/product/goods/207037523) · [리디북스](https://ridibooks.com/books/1745013168) · [알라딘](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410508158) |
| **4탄** | 영상 편집·시각 효과 | 9791139075830 | 약 103쪽 · 15.45MB | [YES24](https://www.yes24.com/product/goods/207037524) · [리디북스](https://ridibooks.com/books/1745013169) · [알라딘](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410508241) |
| **5탄** | 자막·소리·편집 흐름 | 9791139075823 | 약 111쪽 · 10.39MB | [YES24](https://www.yes24.com/product/goods/207037525) · [리디북스](https://ridibooks.com/books/1745013170) · [알라딘](https://www.aladin.co.kr/shop/wproduct.aspx?ItemId=410508085) |

- **서지**: 출판사 e퍼플 · 발행 2026-12-18 · 전 5권 · 150개 용어(권별 30개) · 각 권 4,900원 · PDF·DRM 전자책.
- **페이지 구성(6절)**: 01 시리즈 소개 → 02 전 5권 비교표 → 03 권별 서지 정보(부제·ISBN13·쪽수·용량·가격·판매처) → 04 어떤 순서로 읽나 → 05 자주 묻는 질문 5개 → 06 부산 AI 전문가 김강훈 교수(프로필·특강·칼럼·메일 링크).
- **한 파일의 무게**: `/books/index.html`은 800줄·45,229바이트, `/books/index.md`는 173줄·11,109바이트입니다. 페이지 본문은 자바스크립트 없이 읽히고, `<head>`에 canonical·`alternate text/markdown`·OG 10태그·`robots`가 있습니다.
- **읽는 순서 안내**: 1탄 화면 구도·촬영 샷 → 2탄 카메라 움직임 → 3탄 컷과 화면 전환 → 4탄 영상 편집·시각 효과 → 5탄 자막·소리·편집 흐름. FAQ 다섯 번째 문항도 같은 순서를 답합니다.

## 03 커밋 4개의 지도 — 20:34:11 → 20:44:50, 10분 39초

| 시각(KST) | 저장소 | 커밋 | 파일 | + / − | 무엇을 했나 |
| --- | --- | --- | --- | --- | --- |
| 20:34:11 | skyman200.github.io | `3bcb0b3` | 8 | +1,055 / −5 | `/books/` 허브 신설 · 메인 저서 섹션·`authorOf` · llms·sitemap · `md_build.py` 1줄 |
| 20:34:13 | profcook | `3527b88` | 6 | +64 / −2 | `Person.authorOf`(5권 ISBN) · 푸터 저서 링크 · llms·sitemap·prerender 저서 절 |
| 20:44:50 | skyman200.github.io | `3f7705a` | 6 | +63 / −55 | 알라딘 `sameAs` 5건 · 본문·FAQ·llms의 판매처에 알라딘 추가 |
| 20:44:51 | profcook | `d8158fb` | 3 | +12 / −12 | 알라딘 링크: `Book sameAs` 5권 · `llms.txt` · prerender 판매처 |

- **리듬**: 20:34:11과 20:34:13 — **2초 차이**. 20:44:50과 20:44:51 — **1초 차이**. 먼저 메인 사이트가 올라가고 프로필 사이트가 곧바로 따라갔습니다. 두 묶음 사이는 **10분 39초**입니다.
- **저장소별 합계**: `skyman200.github.io` 2커밋 8개 고유 파일 **+1,118/−60** · `profcook` 2커밋 6개 고유 파일 **+76/−14** · 둘을 합해 **14파일 +1,194/−74**.
- **첫 묶음의 큰 덩어리**: `books/index.html` 794줄 신설, `books/index.md` 171줄 신설이 +1,055줄의 91.5%입니다. 나머지는 메인 `index.html` 34/1·`index.md` 14/1·`llms.txt` 15/1·`llms-full.txt` 15/1·`sitemap.xml` 11/1·`scripts/md_build.py` 1줄.
- **GitHub Actions 4회, 모두 success (API 실측)**:

| Actions run | 워크플로 | 커밋 | 시작 → 끝 (UTC) | 길이 |
| --- | --- | --- | --- | --- |
| `51941831509` | pages build and deployment | `3bcb0b3` | 11:34:18 → 11:34:57 | 39초 |
| `51941835209` | Deploy to GitHub Pages | `3527b88` | 11:34:20 → 11:35:04 | 44초 |
| `51942964486` | pages build and deployment | `3f7705a` | 11:44:52 → 11:45:28 | 36초 |
| `51942968199` | Deploy to GitHub Pages | `d8158fb` | 11:44:55 → 11:45:34 | 39초 |

## 04 JSON-LD `@graph` 하나에 11노드 — BookSeries 1·Book 5·FAQPage 5문항

`/books/index.html`의 `<head>`에는 `<script type="application/ld+json">`가 **하나** 있고, 그 안의 `@graph` 배열이 11개 노드를 싣습니다. 2026-12-27에 `json.loads`로 그대로 파싱했습니다.

| # | `@type` | `@id` | 무엇을 담았나 |
| --- | --- | --- | --- |
| 1 | `BreadcrumbList` | `/books/#breadcrumb` | 홈 → 저서(2단계) |
| 2 | `Person` | `/index.html#person`로 연결되는 김강훈 | `jobTitle`·`identifier`(ORCID)·`knowsAbout` 5개·`sameAs` 6개·**`authorOf` → `#series`** |
| 3 | `WebSite` | `/#website` | 사이트 이름·`inLanguage` ko·`publisher` → `#person` |
| 4 | `BookSeries` | `/books/#series` | 시리즈 이름·`publisher` e퍼플·`datePublished` 2026-12-18·`sameAs` YES24 시리즈·**`hasPart` 5권** |
| 5~9 | `Book` × 5 | `/books/#book-1` … `#book-5` | `isbn`·`bookFormat` EBook·`numberOfPages`·`volumeNumber`·`isPartOf` `#series`·`sameAs` 3개·`offers` Offer 4,900 KRW |
| 10 | `FAQPage` | `/books/#faq` | 5문항 Q&A (답변 835자) |
| 11 | `WebPage` | `/books/#webpage` | `about` → `#series`·`author` → `#person`·`mainEntity` [series, faq] |

### ④-1 `Book` 5권 — ISBN13·EBook·4,900원·`sameAs` 3개

- **권별 ISBN13**: 9791139075861(1탄) · 9791139075854(2탄) · 9791139075847(3탄) · 9791139075830(4탄) · 9791139075823(5탄). 다섯 권 모두 `isbn` 필드에 13자리로 들어 있습니다.
- **형식·분량**: `bookFormat`은 `https://schema.org/EBook`, `numberOfPages`는 103·100·102·103·111 — 화면의 "약 103쪽" 같은 표기와 같은 값입니다.
- **가격**: `offers`가 `{"@type":"Offer","price":4900,"priceCurrency":"KRW","availability":"https://schema.org/InStock","url": YES24 URL}`. 가격은 각 권 4,900원, 통화는 KRW입니다.
- **`sameAs` 3개씩**: YES24 [`207037521`](https://www.yes24.com/product/goods/207037521)·[`207037522`](https://www.yes24.com/product/goods/207037522)·[`207037523`](https://www.yes24.com/product/goods/207037523)·[`207037524`](https://www.yes24.com/product/goods/207037524)·[`207037525`](https://www.yes24.com/product/goods/207037525), 리디북스 [`1745013166`](https://ridibooks.com/books/1745013166)…[`1745013170`](https://ridibooks.com/books/1745013170), 알라딘 ItemId `410508289`·`410508175`·`410508158`·`410508241`·`410508085`. **5권 × 3 = 15개**입니다.
- **알라딘 ItemId는 권 순서가 아닙니다**: 1→2→3→4→5탄이 289→175→158→241→085입니다. 그래서 번호를 짐작하지 않고 다섯 개를 한 권씩 확인해 넣었습니다.

### ④-2 `BookSeries`와 `FAQPage` — 시리즈는 `@id` 하나, FAQ는 화면과 같은 문장

- **시리즈는 하나의 개체**: `BookSeries`의 `@id`는 `https://skyman200.github.io/books/#series`. `hasPart`가 `#book-1`…`#book-5`를 지목하고, 다섯 `Book`의 `isPartOf`가 같은 `@id`를 돌려 가리킵니다. `sameAs`는 YES24 시리즈 페이지 1개 — 알라딘에는 시리즈 페이지가 없어서 권별 링크만 있습니다.
- **FAQPage 5문항**: ① 바이브코딩으로 영상 만들 때 용어를 왜 알아야 하나요? ② 영상 용어 30가지 시리즈는 몇 권인가요? ③ 김강훈 교수는 누구인가요? ④ 어디서 살 수 있나요? ⑤ 어떤 순서로 읽으면 좋나요?
- **화면과 JSON-LD가 같은 문장**: 2026-12-27에 질문 5개와 답변 5개를 공백 정규화해 본문 HTML과 대조했더니 **5/5가 그대로 일치**했습니다. 답변 길이는 187·158·203·134·153자, 합계 835자입니다.
- **`Person`은 `authorOf`로 이어집니다**: `/books/`의 `Person`은 `authorOf: {"@id":"…/books/#series"}` 하나를 갖고, `sameAs` 6개(ORCID·Google Scholar·Wikidata·LinkedIn·GitHub·profcook)와 `knowsAbout` 5개(바이브코딩·대학 AX·영상 용어·영상 편집·생성형 AI 활용 교육)를 싣습니다.

## 05 같은 시리즈를 두 사이트가 가리킨다 — 메인·profcook의 `authorOf`

허브 한 페이지에만 스키마를 넣으면 "따로 노는 페이지"로 읽힙니다. 그래서 시리즈 `@id`를 **메인 사이트와 프로필 사이트가 같은 값으로 가리키게** 했습니다.

- **메인 `skyman200.github.io/index.html`**: `Person`에 `authorOf`를 추가했습니다 — `BookSeries` `@id` `…/books/#series`와 `hasPart` 5권(이름·isbn·YES24 URL). `WebSite.hasPart`에는 `CollectionPage` "저서 — 웹앱에 바로 쓰는 영상 용어 30가지 전 5권"(`/books/`)을 더했습니다.
- **메인의 화면**: 상단 목차에 `저서` 앵커, `<section id="books">`에 1~5탄의 ISBN13과 YES24·리디북스(알라딘 추가 뒤 3곳) 링크, 도서 허브 링크, 하단 바로가기 첫 줄에 `[저서 · 전자책 5권]` 링크. 메인 `index.md`도 같은 내용으로 동기화했습니다.
- **프로필 `skyman200/profcook`**: `index.html`의 `Person`에 같은 `authorOf`(+17줄), `src/data/content.js`의 연락처 데이터에 `books` 항목(+10줄), `src/components/Contact.jsx`에 푸터 저서 링크(+17줄), `scripts/prerender-seo.mjs`의 정적 HTML에 저서 절(+8줄), `public/llms.txt`에 저서 블록(+10줄), `public/sitemap.xml`의 lastmod 2줄을 2026-12-26으로 갱신했습니다.
- **같이 쓰는 `@id`**: `https://skyman200.github.io/#person`(두 사이트의 Person), `https://skyman200.github.io/books/#series`, `#book-1`…`#book-5`. `@id`를 같게 두어야 검색엔진이 "같은 사람이 같은 시리즈의 다섯 권을 썼다"를 한 덩어리로 묶을 수 있습니다.

## 06 확인된 서점만 `sameAs` — YES24·리디북스·알라딘, 교보는 미입점·밀리는 미확인

`sameAs`는 "이 URL은 같은 것"이라는 선언입니다. 확인하지 못한 URL을 넣으면 없는 관계가 됩니다. 그래서 세 곳을 하나씩 확인해, **확인된 것만** 넣었습니다.

| 서점 | 2026-12-26 확인 결과 | `sameAs`에 넣었나 |
| --- | --- | --- |
| YES24 | 5권 입점 · 시리즈 페이지 1개 — 권별 상품 번호 `207037521`~`207037525` | **예** — Book 5개 + BookSeries 1개 |
| 리디북스 | 5권 입점 — 책 번호 `1745013166`~`1745013170` | **예** — Book 5개 |
| 알라딘 | 5권 입점 확인(12-26 20:40) — PDF 전자책, 각 4,900원 — ItemId 5개 | **예** — Book 5개 (2차 커밋에서 추가) |
| e퍼플 | 출판사이자 발행처 — 페이지 본문은 "YES24·리디북스·알라딘·e퍼플에서"라고 안내 | 아니오 — 확인된 직통 URL 없음 |
| 교보문고 | 통합검색 결과 없음 — 공개 웹 색인 미노출로 **미입점** | **아니오** |
| 밀리의서재 | 검색 페이지가 로그인 요구 — 비로그인 검색 불가로 **미확인** | **아니오** |

- **1차 커밋(`3bcb0b3`)의 `sameAs`는 Book당 2개(YES24·리디북스, 10개)**였습니다. 알라딘 입점을 확인한 20:40에 5권 링크를 실측(HTTP 200, 페이지 제목의 시리즈명, ISBN13, 4,900원)하고 20:44:50 커밋에서 **Book 15개**로 늘렸습니다.
- **"없다"와 "모른다"를 구분**: 교보문고는 검색 결과가 없어 미입점으로 적었고, 밀리의서재는 로그인 벽에 막혀 미확인으로 남겼습니다. 둘 다 `sameAs`에 넣지 않았고, FAQ에는 지금 판매 중인 곳(4곳 문구)만 적었습니다.
- **BookSeries의 `sameAs`는 YES24 시리즈 1개**: 알라딘에 시리즈 페이지가 없어서 시리즈 단위 `sameAs`는 늘리지 않았습니다.

## 07 알라딘 5권을 더한 커밋 `3f7705a` — +63/−55줄이 바꾼 여섯 자리

| 파일 | + | − | 바뀐 것 |
| --- | --- | --- | --- |
| `books/index.html` | 24 | 18 | Book 5권 `sameAs`에 알라딘 1개씩 · FAQ ④ 답변 문구 · 권별 판매처 `dd` 5줄 · 알라딘 5권 직통 줄 · 본문 3곳 · description·keywords · WebPage description |
| `books/index.md` | 12 | 10 | 같은 내용의 Markdown 판매처·FAQ·알라딘 직통 줄 |
| `index.html` | 6 | 6 | `<section id="books">`의 판매처 안내·5권 링크 줄에 알라딘 추가 |
| `index.md` | 6 | 6 | 같은 내용의 Markdown |
| `llms.txt` | 8 | 8 | 5권 줄에 `알라딘: URL` 추가, 도서 허브 소개의 판매처 목록 갱신 |
| `llms-full.txt` | 7 | 7 | 도서 블록의 판매처 목록·5권 줄 갱신 |

- **FAQ ④ 답변의 변화**: "YES24, 리디북스, e퍼플에서 살 수 있습니다…" → "**YES24·리디북스·알라딘·e퍼플에서** 살 수 있습니다… 각 권의 YES24·리디북스·알라딘 직통 링크는 이 페이지의 권별 서지 정보에 정리해 두었습니다." JSON-LD의 `FAQPage`와 화면 본문, 그리고 파일 앞뒤로 차이가 있는지(둘이 같은 문장인지)까지 맞춰 다시 확인했습니다.
- **profcook `d8158fb`**: 3파일 +12/−12 — `index.html` Book sameAs 5건(5/5), `public/llms.txt` 6줄, `scripts/prerender-seo.mjs` 1줄(저서 절 판매처).
- **IndexNow 재핑**: 이 변경은 `sitemap.xml`의 URL 집합을 바꾸지 않았기 때문에, 12월 26일 2차 핑은 **sitemap 55개 + 변경 6개 = 61개 URL**로 보냈습니다. 변경 6개는 `/books/index.md`, `/index.md`, `/llms.txt`, `/llms-full.txt`, `/profcook/`, `/profcook/llms.txt`입니다.

## 08 색인 문 세 겹 — sitemap 55·llms.txt 158줄·llms-full.txt 837줄, IndexNow 61 URL

- **`sitemap.xml`**: `<loc>https://skyman200.github.io/books/</loc>` 1개가 추가됐습니다 — `lastmod` 2026-12-26, `changefreq` monthly, `priority` 0.95, `image:image`에 대표 이미지와 캡션 "웹앱에 바로 쓰는 영상 용어 30가지 전 5권 — 부산 AI 전문가 김강훈". 홈의 `lastmod`도 2026-12-26으로 올랐습니다. 1차 커밋 뒤 URL 수는 54 → **55**, 51편 발행 뒤 **56**입니다.
- **`llms.txt`(158줄)**: 페이지 목록에 `/books/` 1줄, 새 섹션 "저서 — 《웹앱에 바로 쓰는 영상 용어 30가지》 전 5권 (e퍼플, 2026-12-18)"에 5권 줄(ISBN13·쪽수·용량·YES24·리디북스·알라딘 URL) + 읽는 순서 + FAQ 5문항 요약. 1차 +15/−1, 2차 +8/−8.
- **`llms-full.txt`(837줄)**: 같은 도서 블록을 전체 텍스트 버전에도 넣었습니다. 1차 +15/−1, 2차 +7/−7.
- **HTML `<head>`**: canonical, `alternate text/markdown`, `description`, `keywords`(부산 AI 전문가·바이브코딩 책·영상 용어 사전 등), `robots: index, follow, max-image-preview:large`, OG 10태그, Twitter 카드.
- **IndexNow**: 키 `854562e3f054d5ed2edb81e73180a48a`, `keyLocation https://skyman200.github.io/854562e3f054d5ed2edb81e73180a48a.txt`. 1차 **55개 URL** → 3곳 200. 2차 **61개 URL** → 3곳 200.

| 엔드포인트 | 1차(55 URL) | 재핑(61 URL) |
| --- | --- | --- |
| `api.indexnow.org/indexnow` | 200 | 200 |
| `searchadvisor.naver.com/indexnow` | 200 | 200 |
| `www.bing.com/indexnow` | 200 | 200 |

- **"200"이 말하는 것**: IndexNow의 200은 "URL 목록을 접수했다"는 뜻입니다. 실제로 Google 검색에 뜨는지, LLM 답변에 인용되는지는 그 뒤의 일이고 아직 관측하지 못했습니다. Google은 IndexNow에 참여하지 않아 sitemap과 크롤링에 맡깁니다.
- **커밋과 배포 사이**: `3bcb0b3` 20:34:11 → Pages run 시작 20:34:18, success 20:34:57. `3f7705a` 20:44:50 → run 시작 20:44:52, success 20:45:28. 배포가 끝난 뒤에 IndexNow를 보냈습니다.

## 09 `md_build.py` 한 줄과 17파일 — 생성기의 범위가 곧 커밋의 범위다

`scripts/md_build.py`는 HTML에서 같은 내용의 Markdown(`index.md`)을 만드는 스크립트입니다. `targets()` 목록에 `books/index.html`을 **한 줄** 더해, 이제 54개 페이지(홈·`ai/lectures`·`books`·`apply`·`vibe-coding` 허브·2~50편 49개)를 만듭니다.

- **실행 결과**: `python3 scripts/md_build.py --md-only` → "완료: .md **54개** · alternate 링크 삽입 0개".
- **부작용**: 12월 26일 실행에서 **범위 밖 `vibe-coding` 쪽 17개 파일이 함께 변경**됐습니다. 2026-12-27에 HEAD(`3f7705a`)의 `git archive` 임시 복사본에서 다시 돌려 보니, 54개 가운데 **17개가 달라졌습니다** — 편별 `index.md` 16개(`ar-live-studio`·`centernote-ops`·`centernote`·`cmux-iphone`·`ctl-ai-teaching-lab`·`ctl-learning-ops`·`dit-ai-hub`·`kim-cook-ppt`·`kimcook-phd-site`·`my-dept-home`·`profcook`·`qna-toast-windows-test`·`redcore-pilates-site`·`reply-note`·`virtual-campus-3d`·`vrsurvey`)와 `vibe-coding/index.md` 1개입니다.
- **무엇이 달라지나**: HTML과 이미 어긋나 있던 서식 차이입니다. 예를 들어 50편 `index.md`에서는 `**이 글의 한 문장**:`이 `**이 글의 한 문장** :`로, 머리말의 `**작성자**`·`**발행일**` 줄이 `**대상**`·`**근거**`·`**소스**`·`**발행**` 메타 블록으로 바뀌고, `vibe-coding/index.md`는 `Updated: 2026-11-14`가 `2026-12-20`으로 바뀝니다. 즉 생성기가 HTML에서 다시 뽑은 판본과 저장소에 커밋된 판본이 다릅니다.
- **처리**: 12월 26일에는 `git checkout -- vibe-coding/`로 그 17개를 되돌리고, 이번 커밋 범위인 `books/index.md`와 루트 `index.md`만 커밋했습니다. 루트 `index.md`는 재생성 과정에서 HTML과 어긋나 있던 CTA 링크 1줄(국제신문→아시아경제)이 HTML과 같게 동기화됐습니다.
- **교훈**: 생성기의 대상 범위가 곧 커밋 범위여야 합니다. `git add -A`를 먼저 하지 않고 `git diff --stat`으로 바뀐 17개를 보고 되돌린 것이 이번 커밋을 8파일로 지켰습니다. 그 17개는 **아직 동기화하지 않았습니다** — 별도 작업으로 남겨 두었습니다.

## 10 50편 정적 허브 위에 51편 — 시리즈가 쌓이는 자리

- **연재 허브**: `vibe-coding/index.html`에는 `next-ep` 카드가 **49개**(2~50편, 1편은 허브 도입부) 있고, 각 카드가 편별 `index.md`·`sitemap.xml` URL·`llms.txt` 1줄·`llms-full.txt` 블록과 짝을 이룹니다. 51편이 올라가면 카드는 50개, sitemap URL은 56개가 됩니다.
- **편별 페이지의 공통 골격**: kicker → H1 → 부제 → meta(대상·근거·소스·발행) → 근거의 범위(lede) → 번호 섹션 → 스타터 키트 CTA → 저자 소개 → 이전 편 카드 2개 → 태그.
- **50편의 규모**: 앞 편 `cmux-iphone`은 HTML 77,762바이트·`index.md` 47,019바이트(2026-12-26 16:53 발행)였습니다. 51편은 그와 같은 날 저녁 3시간 41분 뒤, 코드가 아니라 **출간 5권의 허브**로 이어집니다.
- **38편과의 연결**: 38편 `profcook`은 "사람에게는 사진 20MB, 기계에게는 JSON-LD 1,001줄"이었습니다. 51편의 `@graph` 11노드와 `sameAs` 22개는 그 JSON-LD를 **전자책 시리즈에도 적용한** 판본입니다.
- **시리즈 허브**: 1~51편 전체 목차는 [바이브 코딩 실전기](https://skyman200.github.io/vibe-coding/)에 있습니다.

## 11 정직하게 — 이 작업이 하지 않은 것과 검증의 경계

- **단권 페이지는 만들지 않았습니다**: 5권 각각의 고유 URL 페이지(예: `/books/1/`)는 없습니다. 권별 정보는 `/books/#book-1`…`#book-5` 앵커와 JSON-LD `@id`입니다. 페이지 수를 늘리는 대신 한 엔티티에 모으는 쪽을 택했습니다.
- **검색 인용은 미관측**: IndexNow 200(2회, 6회 응답)과 sitemap 55 URL은 "요청을 보냈다"는 기록입니다. Google·Naver 검색 결과나 LLM 답변에 이 페이지가 실제로 나오는지는 아직 재지 않았습니다.
- **교보문고·밀리의서재는 그대로**: 교보문고 미입점(검색 결과 없음)은 확인했지만 재확인은 하지 않았고, 밀리의서재는 로그인 벽 때문에 여전히 미확인입니다.
- **판매처 상태 필드**: `offers.availability`를 `https://schema.org/InStock`으로 적었지만, 결제 화면까지 가서 재고를 확인한 값은 아닙니다. 가격 4,900원은 YES24·알라딘 페이지에서 확인한 값입니다.
- **e퍼플 직통 링크 없음**: 출판사는 알지만 확인된 상품 URL이 없어 `sameAs`와 링크에 넣지 않았고, 본문에는 판매처 문구로만 적었습니다.
- **자동 검사 없음**: 이 저장소에는 이 JSON-LD를 검증하는 테스트나 CI가 없습니다. 이번 확인은 `json.loads` 파싱, 노드·`sameAs` 세기, FAQ 5/5 정규화 대조, `curl` HTTP 200을 손으로 돌린 것입니다. Google 리치 결과 테스트 같은 도구는 쓰지 않았습니다.
- **아직 안 한 것**: 네이버 인물정보 등록(본인 인증 필요), 브런치·링크드인 출간 공지. 이번 51편 발행과는 별개입니다.
- **`vibe-coding` md 17개 드리프트는 남아 있음**: 12월 26일 되돌린 17개는 12월 27일에도 그대로 어긋나 있습니다.

## 12 검증 — 2026-12-27 16:35 KST에 다시 잰 값

| 대상 | HTTP | 바이트 | 확인한 것 |
| --- | --- | --- | --- |
| `https://skyman200.github.io/books/` | 200 | 45,229 | `json.loads` 통과 · 노드 11 · `sameAs` 22 · FAQ 5/5 일치 · canonical·alternate |
| `https://skyman200.github.io/books/index.md` | 200 | 11,109 | 5권 비교표·판매처·FAQ·저자 링크 |
| `https://skyman200.github.io/sitemap.xml` | 200 | 11,065 | URL **55개**, `/books/` lastmod 2026-12-26 |
| `https://skyman200.github.io/llms.txt` | 200 | 166,196 | 158줄 · 도서 블록 · 5권 ISBN13·판매처 |
| `https://skyman200.github.io/llms-full.txt` | 200 | 339,053 | 837줄 · 도서 블록 |
| `https://skyman200.github.io/profcook/` | 200 | 152,893 | `Person.authorOf`·저서 섹션·푸터 링크 |
| `https://skyman200.github.io/profcook/llms.txt` | 200 | 32,222 | 도서 블록 5권 |

- **JSON-LD 파싱**: `<script type="application/ld+json">` 블록 1개 → `@graph` 11개 노드, 각 노드 `@type` 목록: BreadcrumbList·Person·WebSite·BookSeries·Book·Book·Book·Book·Book·FAQPage·WebPage.
- **FAQ 대조 방법**: 각 질문과 답변 문자열의 연속 공백을 한 칸으로 정규화한 뒤, HTML에서 태그를 걷어 낸 본문과 비교해 5개 모두 포함되는지 봤습니다.
- **알라딘 5개 URL**: 12월 26일 편집 전 재검증에서 5건 모두 HTTP 200, `<title>`이 "[전자책] 웹앱에 바로 쓰는 영상 용어 30가지 N탄 | 김강훈 | 알라딘", 페이지 안에 ISBN13과 "4,900"원 표기가 있는 것을 확인했습니다(배포 실행 기록 인용).

## 13 이 연재 안에서 — 50편·49편·48편과 나란히

| 편 | 날짜 | 저장소 | 규모 | 핵심 |
| --- | --- | --- | --- | --- |
| 48편 `qna-toast-windows-test` | 2026-12-24 | `skyman200/qna-toast-windows-test` (비공개) | 6커밋·22파일·1,111줄(1시간 18분) | GitHub 러너 7회 · 최종 49검사 × 2 OS |
| 49편 `centernote-ops` | 2026-12-25 | `skyman200/centernote` (비공개) | 213커밋·32 PR·1,883파일(13일 8시간) | AI 연결 Windows CI 2회 · 단위 시험 1,578 |
| 50편 `cmux-iphone` | 2026-12-26 | `skyman200/cmux-iphone` (공개·비포크·MIT) | 99커밋 중 내 2커밋 · 43파일 +3,096/−113 · 1시간 3분 | CI 2회 성공 · 단위 시험 60(60/60) |
| **51편 `books-geo-hub`** | **2026-12-27** | **`skyman200.github.io` + `profcook` (공개)** | **10분 39초 · 4커밋 · 14파일 +1,194/−74** | **JSON-LD 11노드 · sameAs 15개 · IndexNow 61 URL 3곳 200** |

- **50편과 51편**: 50편은 오픈소스 브리지에 Web Push·자동시작을 얹은 **코드**의 기록이고, 51편은 전자책 5권을 `BookSeries`·`Book`·`FAQPage`·`sameAs`로 세운 **발행과 구조화 데이터**의 기록입니다. 같은 날 3시간 41분 차이입니다.
- **49편과 51편**: 49편의 1,883파일은 앱의 변경이고, 51편의 14파일은 페이지 하나와 두 사이트의 초상·색인 파일입니다. 숫자의 크기가 아니라 "확인한 것만 적는다"는 기준이 같습니다.
- **48편과 51편**: 48편은 1시간 18분에 커밋 6개, 51편은 10분 39초에 커밋 4개. 둘 다 같은 날 안에 끝났습니다.
- **시리즈 허브**: 1~51편 전체 목차는 [바이브 코딩 실전기](https://skyman200.github.io/vibe-coding/)에 있습니다.

## 14 정리 — 51편이 남기는 일곱 줄

1. **한 엔티티에는 허브 하나.** 다섯 권을 다섯 페이지로 쪼개지 않고 `/books/` 한 페이지의 `BookSeries` `@id` 하나에 `hasPart`로 묶었습니다. 페이지 수가 아니라 개체 수를 늘리는 쪽이 검색과 LLM에 읽히기 쉽습니다.
2. **`sameAs`에는 확인한 것만.** YES24·리디북스·알라딘 5권씩 15개만 넣었습니다. 교보문고는 미입점, 밀리의서재는 미확인 — "없다"와 "모른다"를 나눠 적었습니다.
3. **두 사이트가 같은 `@id`를 가리킨다.** 메인·`profcook`의 `Person.authorOf`와 `WebSite.hasPart`가 같은 시리즈 `@id`를 가리키게 했습니다. 사람과 시리즈가 한 덩어리로 읽히는 건 `@id`가 같을 때입니다.
4. **FAQ는 화면과 JSON-LD가 같은 문장.** 5문항의 질문·답변을 그대로 옮기고, 2026-12-27에 5/5 일치를 다시 봤습니다. 둘이 다르면 어느 쪽이 정답인지 알 수 없습니다.
5. **색인 요청 200은 색인 완료가 아니다.** IndexNow 1차 55개·재핑 61개 URL이 3개 엔드포인트 모두 200을 돌려줬지만, 검색 결과·LLM 인용은 아직 관측하지 못했습니다. Google은 IndexNow에 참여하지 않습니다.
6. **생성기의 범위가 곧 커밋의 범위다.** `md_build.py`에 1줄을 더했더니 범위 밖 17개가 함께 바뀌었고, 되돌렸습니다. 12월 27일 임시 복사본에서 다시 돌려 54개 중 17개가 달라지는 것을 확인했습니다. `git add -A` 전에 `git diff --stat`을 보는 습관이 커밋을 8파일로 지켰습니다.
7. **확인하지 않은 것은 확인하지 않았다고 적는다.** 검색 인용은 미관측, 교보·밀리는 그대로, `offers.availability`는 선언값, 자동 검증 도구는 없음. 50편에서 이어받은 규칙은 그대로입니다.
