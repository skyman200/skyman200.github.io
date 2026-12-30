---
Title: "[바이브 코딩 실전기 54편] 대회는 10월 30일 끝났는데 마지막 커밋은 11월 1일 — 비공개 운영 소스 428파일·29커밋·74,617줄, GAS 10,558줄·API 92개·테스트 283개, 늦은 제출 감점·손글씨 서명 #/sign·심사 순서·행사장 큰 화면 | 김강훈 교수"
URL: "https://skyman200.github.io/vibe-coding/vibe-hackathon-src/"
Markdown: "https://skyman200.github.io/vibe-coding/vibe-hackathon-src/index.md"
Author: "김강훈 (동의과학대학교 교수 · DIT AI 허브센터 팀장)"
Description: "2026-10-08 15:30:24 → 11-01 22:24:18 KST, 24일 6시간 54분 사이의 커밋 29개·428파일 29,375,697바이트·74,617줄로 남은 비공개 운영 소스 skyman200/vibe-hackathon-src — 'DIT 바이브코딩 해커톤 2026 신청·예선·심사 웹앱 소스(비공개 백업)'. Apps Script 백엔드 26파일 10,558줄·API 92개·함수 549개, 화면 46개 뷰 8,618줄(Preact·htm), 도구 36파일 11,779줄(judge·judge-browser·judge-finals·doc-pdf·finals-evidence), 시험 36파일 13,557줄·test() 283개·assert 3,001회. 대회가 끝난 뒤에 온 커밋: 마감 13:30 뒤 제출·미제출 팀 총점 -2점 감점(lateAfter·latePenalty·lateExempt), 마감 뒤 관리자 저장소 고침, 11-01 22:24 참여 확인 서명 #/sign(로그인 없이 이름·학번 + 손글씨 PNG, 가스 317줄·화면 327줄·시험 285줄, 15파일 +1,092/−13). 비밀값 0건(.secrets·gas/Secrets.js 이력 0·웹훅 실값 0), 다만 시험 픽스처에 실제 참가자로 보이는 이름 8명분·설정 기본값에 실제 팀명 1개가 남아 있음. 라이브 https://skyman200.github.io/vibe/ HTTP 200·177,574바이트·version.json id 4de183f9431c(12-04 09:22 KST 배포), 첫 화면 '18팀 접수 완료·72/100명·본선 14팀'. 2편(2026-11-08 개요) 뒤 첫 코드 실측. 라이브 GAS 실행·디스코드 발송·E2E·검색 색인은 미실행·미확인."
Published: "2026-12-30"
Updated: "2026-12-30"
Site: "https://skyman200.github.io"
---

Vibe Coding Case 54 · vibe-hackathon-src (비공개 · 비포크) — 2026-10-08 15:30:24 → 2026-11-01 22:24:18 KST · 커밋 29개 · 428파일 29,375,697바이트 · 74,617줄 · GAS 10,558줄 · API 92개 · 테스트 283개

# [바이브 코딩 실전기 54편] 대회는 10월 30일 끝났는데 마지막 커밋은 11월 1일 — 비공개 운영 소스 428파일·29커밋·74,617줄, GAS 10,558줄·API 92개·테스트 283개, 늦은 제출 감점·손글씨 서명 #/sign·심사 순서·행사장 큰 화면

"2026학년도 DIT 바이브코딩 해커톤"의 결과물 제출 마감은 **2026-10-30 13:30 KST**였습니다. 그런데 비공개 저장소 `skyman200/vibe-hackathon-src`의 마지막 커밋은 **2026-11-01 22:24:18 KST**입니다 — 마감을 2일 8시간 54분 넘긴 시각에, **참여 확인 서명** 15파일 +1,092/−13줄이 올라왔습니다. 그 앞의 10-30 14:01 커밋도 대회 중이 아니라 대회가 끝난 직후에 **늦은 제출 감점**을 넣은 것입니다. 이 글은 11월 8일 2편이 소개한 그 해커톤 플랫폼의 **비공개 운영 소스 428파일 29,375,697바이트를 처음으로 한 파일씩 재 본 실측기**입니다.

**작성자** 김강훈 교수 (동의과학대학교 물리치료과 교수·학과장 / DIT AI 허브센터 팀장)

**발행일** 2026년 12월 30일

**대상** `skyman200/vibe-hackathon-src` (비공개·비포크) · 라이브 `https://skyman200.github.io/vibe/` · **근거** 2026-12-30 KST 클론·파일·커밋 실측 + GitHub API + 라이브 HTTP + 첫 화면 HTML

> **근거의 범위.** 이 글은 네 갈래를 섞지 않습니다. ① **저장소 기록** — 2026-12-30 KST에 `skyman200/vibe-hackathon-src`를 클론해 읽은 428파일 29,375,697바이트, 74,617줄, 커밋 29개의 통계·메시지. ② **GitHub 기록** — API가 돌려준 메타데이터(비공개·비포크·25,236KB·JavaScript·`has_pages: false`), 그리고 이 저장소가 화면을 올리는 공개 저장소 `skyman200/vibe`의 56커밋. ③ **라이브** — 같은 날 내려받아 확인한 `https://skyman200.github.io/vibe/`의 HTTP 200·177,574바이트와 `version.json`·`v/builds.json`·첫 화면 글자. ④ **2편(2026-11-08)** — `vibe-coding/hackathon/`에 적힌 개요와 숫자를 그대로 인용합니다. 라이브 Apps Script를 실행하거나, 디스코드로 알림을 보내거나, `npm test`·E2E를 돌리지는 **않았습니다**. 12-04에 한 번 더 배포된 화면(백업 뒤)의 달라진 내용도 보지 않았습니다.

2026-10-08 15:30:24 KST, 공개 화면(`skyman200/vibe`)이 태어난 지 10일 뒤에 비공개 저장소가 만들어졌습니다. 첫 커밋 `761949f`은 **177파일 +18,530줄**로 시작했습니다 — 운영 백엔드 v15, 화면 빌드 `2e4fbb0d6217` 기준. 마지막 커밋 `18ed4fa`은 2026-11-01 22:24:18 KST, **15파일 +1,092/−13줄**의 손글씨 서명이었습니다. 그 사이 첫 커밋부터 **24일 6시간 53분 54초**.

결과부터 적으면 이렇습니다. 커밋 29개는 9일(10-08·09·10·20·21·27·28·30, 11-01)에 나뉘어 있고, 합계 **+81,018/−6,401줄**(파일 손댄 횟수 810), 지금 남은 파일은 **428개 29,375,697바이트**입니다. 그 안에 Apps Script 백엔드 **26파일 10,558줄**(API `action` **92개**, 함수 **549개**), Preact·htm 화면 **뷰 46개 8,618줄**(벤더 제외 JS 56파일 9,914줄), Node 도구 **36파일 11,779줄**, 테스트 **36파일 13,557줄**(`test()` **283개**·`assert` **3,001회**)가 들어 있습니다. 문서는 65파일 20,980,517바이트 — PDF 6개만 14.2MB, 화면 그림 51장입니다. 글꼴(프리텐다드 subset 92개 woff2)까지 저장소에 들어 있어 저장소에서 가장 큰 파일은 PDF(3.4MB)이고, 한 줄이 가장 긴 문서는 `README.md`(130줄짜리 문서가 71,749바이트)입니다.

이 중 이 글이 가장 집중해서 보는 것은 **대회가 끝난 뒤에 온 커밋 4개**입니다. 10-30 14:01 늦은 제출 감점(55줄 +56/−8), 10-30 15:45 마감 뒤 관리자 저장소 고침(+18/−3), 10-30 15:56 감점하지 않을 팀 설정(+9/−1), 11-01 22:24 참여 확인 서명(+1,092/−13). 운영하다가 실제로 부딪힌 네 가지가 코드로 남아 있습니다.

## 01 한눈에 — 커밋 29개, 428파일 29,375,697바이트, 2026-10-08 15:30:24 → 11-01 22:24:18 KST

| 항목 | 2026-12-30 16:3x KST에 바로 잰 값 |
| --- | --- |
| 저장소 | `skyman200/vibe-hackathon-src` · **비공개** · 비포크 · 라이선스 없음(`license: null`) · 만든 때 2026-10-08 15:30:25 KST · `pushed_at` 11-01 22:24:20 KST · size 25,236KB · 언어 JavaScript · 기본 브랜치 `main` · star 0 · fork 0 · 이슈 0 · 태그 0 · 브랜치 1 · `has_pages: false` · 설명 "DIT 바이브코딩 해커톤 2026 신청·예선·심사 웹앱 소스(비공개 백업)" |
| 커밋 | **29개** — `761949f`(10-08 15:30:24) → `18ed4fa`(11-01 22:24:18), **24일 6시간 53분 54초** · 합계 **+81,018/−6,401** · 파일 손댄 횟수 810 · 머지 0 · 작성자 `skyman200`(naver.com 28·noreply 1) · 9일에 나뉨(10-30에 8개) |
| 파일 | **428개 · 29,375,697바이트 · 텍스트 74,617줄** — woff2 92 · js 84 · mjs 67 · png 52 · md 41 · json 20 · ts 13 · pdf 7 · css 6 · svg 6 · tsx 4 · py 4 · command 3 · webp 3 · zip 2 · prisma 2 · txt 2 · docx·hwpx·html·ico·crt 1씩 · 확장자 없음 13 |
| 백엔드 | Apps Script **26파일 10,558줄** + `appsscript.json` 16줄 · `Api.js` 라우트 **92개** · `function` **549개** · 열린 요청(`OPEN_ACTIONS`) 12개 · 최대 `Admin.js` 1,067 · `AppPdf.js` 1,046 · `PrelimJudge.js` 801 · `Prelim.js` 792 · `Team.js` 704 · `Integrity.js` 658 |
| 화면 | `web/` 167파일 4,678,089바이트 — 뷰 **46개 8,618줄**, 자체 모듈 8개, 벤더 제외 JS **56파일 9,914줄**, CSS 6파일 1,114줄, `preact-htm.js` + 프리텐다드 subset 92 woff2 · `web/index.html` 7,381바이트 96줄(CSP·noindex·modulepreload 55) |
| 도구 | `tools/` **36파일 11,779줄** 718,284바이트 — 예선 채점 `judge.mjs`·`judge-browser.mjs`·`judge-run.mjs`·`judge-guard.mjs`, 본선 `judge-finals*.mjs` 15개, `doc-pdf.mjs`, `finals-evidence.mjs`, `build-pages.mjs`, `publish-pages.mjs`, `publish-starter.mjs`, `clasp-login.mjs`, `make-secrets.mjs`, 파이썬 4개 |
| 시험 | `test/` **36파일 13,557줄** 919,101바이트 — `test()` **283개** · `assert` **3,001회** · `gas-harness.mjs`(Node vm에서 `gas/*.js` 실제 실행) · `e2e/run.mjs` 1,427줄 · `e2e/live.mjs` 234 · `e2e/load.mjs` 198 |
| 문서·시작 저장소 | `docs/` 65파일 20,980,517바이트(md 6 · pdf 6 = 14.2MB · 화면 그림 png 51 · 인쇄 CSS 2) · `starter/` 56파일 12,843줄(Next.js 16·Prisma 7·Supabase 뼈대 v2) · `nextjs-supabase-starter/` 30파일 9,675줄(원판) · zip 2개 |
| 대회가 끝난 뒤의 커밋 | 10-30 14:01 `ea25139` 늦은 제출 감점(+56/−8) · 10-30 15:45 `5e0fcd9` 마감 뒤 관리자 저장소 고침(+18/−3) · 10-30 15:56 `d47f12b` 감점 제외 팀(+9/−1) · **11-01 22:24 `18ed4fa` 참여 확인 서명(+1,092/−13, 15파일)** |
| 라이브 | `https://skyman200.github.io/vibe/` **HTTP 200 · 177,574바이트** · `last-modified` 12-04 09:22 KST · `version.json` `{"id":"4de183f9431c","at":"2026-12-04T00:21:53.677Z"}` · `v/builds.json` 빌드 6개 · 첫 화면 미리 그린 글자 **"18팀 접수 완료 · 72 / 100명 · 본선 진출 14팀"** · `noindex` |
| 공개 경계 | 화면은 공개 저장소 `skyman200/vibe`(486파일·56커밋, 2026-09-28 → 12-04)에 있다 · **비공개 백업에는 백엔드(GAS)·도구·시험·문서·시작 저장소가 들어 있다** — 이 글의 새 부분 |
| 보안·비밀 | `.secrets/`·`gas/Secrets.js` 이력 0건(29커밋 전체) · 디스코드 웹훅 실값 0건 · 배포 URL 1건(공개 사이트가 쓰는 공개 주소) · 배포 스크립트 ID 1건(`.clasp.json`) · **실제 참가자로 보이는 이름·팀명·학과 8세트가 시험 픽스처에** · **실제 팀명 1개가 설정 기본값에** |
| 검증 한계 | 라이브 GAS 실행·디스코드 발송·브라우저 E2E·`npm test` **미실행** · 12-04 배포 이후 변경 **미확인** · 검색 색인 **미확인** |

- **이 글의 한 문장**: 대회 마감(10-30 13:30) 뒤에 온 커밋 4개 — 감점·저장소 고침·감점 제외·손글씨 서명 — 를 포함해, 비공개 운영 소스 428파일 29,375,697바이트가 24일 6시간 54분 동안 커밋 29개로 쌓인 기록입니다.
- **한 일**: 2026-12-30 KST `skyman200/vibe-hackathon-src`를 클론해 428파일 전수(줄·바이트·확장자·디렉터리), 커밋 29개 통계·메시지, `gas/Api.js` 라우트 92개와 `gas/*.js` 549함수, 뷰 46개, `test/*.test.mjs`의 `test()` 283개·`assert` 3,001회를 셌습니다. 29커밋 전체에서 비밀값·개인정보를 검색하고, 라이브 `/vibe/`의 HTTP·`version.json`·`v/builds.json`·첫 화면을 내려받아 대조했습니다.
- **직접 해 본 것**: 클론, 전수 계산, 커밋 29개 표, `.gitignore`·제외 이력(`git log --all --name-only`) 확인, 라이브 HTTP 200·바이트·JSON 2개·첫 화면 글자, 공개 화면 저장소 56커밋·486파일 조회.
- **못 해 본 것 / 하지 않은 것**: 라이브 Apps Script 요청, 디스코드 알림 발송, `npm test`·E2E·부하 시험 실행, 저장소의 스크립트로 화면 빌드 재현, 12-04 배포의 변경 내용, 검색엔진 색인 여부.

## 02 왜 이 저장소인가 — 2편은 개요였고, 이번은 비공개 소스다

11월 8일 2편 `hackathon`은 "단 하나의 URL로 끝낸 교내 해커톤 — 3만 줄 풀스택과 42회 AI 코드 심사 파이프라인"이라는 개요 소개글이었습니다. 그 글이 적은 숫자(약 3만 줄 — 백엔드 8,660·화면 6,890·도구 5,653·테스트 9,166, 77개 API, 11개 화면, 185개 테스트)는 문자 그대로 읽기 좋은 요약이었고, GitHub 연동 전에 쓰였습니다. 그 뒤로 이 해커톤 플랫폼의 **비공개 소스**가 정밀 실측된 적은 한 번도 없었습니다.

| 갈래 | 어디에 있나 | 이 글에서 |
| --- | --- | --- |
| 화면(정적 파일·배포) | **공개** `skyman200/vibe` · 486파일 · 56커밋 · GitHub Pages | 라이브 HTTP와 빌드 6개만 확인 |
| 백엔드(GAS) · 도구 · 시험 · 문서 · 시작 저장소 | **비공개** `skyman200/vibe-hackathon-src` · 428파일 | **전수 실측 — 이 글의 본문** |

- **공개/비공개 경계** — 공개 저장소 `skyman200/vibe`에는 화면 파일만 있습니다(`index.html`·`assets/` 156·`v/` 빌드 323·`forms/` 3·`og.png`·`version.json`). 이 비공개 백업은 그 화면을 만드는 **원본** — `gas/`(Apps Script 26파일), `tools/`(채점 도구 36파일), `test/`(시험 36파일), `docs/`(안내서 65파일), `starter/`(본선 시작 저장소), `web/`(화면 소스) — 을 한곳에 모은 것입니다. 그래서 이 백업만 읽으면 "화면이 어떻게 동작하는가"가 아니라 **"운영자가 무엇을 어떻게 처리하고, 무엇을 시험했는가"**가 보입니다.
- **비공개로 둔 이유는 비밀값이다** — `.gitignore` 첫 줄이 "비밀값 — 절대 커밋 금지"로 시작해 `.secrets/`·`gas/Secrets.js`를 뺍니다. `gas/Secrets.js`(관리자 코드 해시)와 `.secrets/`(관리자 코드 원문·디스코드 웹훅·AI 게이트웨이 키)는 **29커밋 어디에도 들어 있지 않습니다**(아래 13절).
- **README가 스스로 말한다** — "소스 백업: 비공개 저장소 skyman200/vibe-hackathon-src. git 기록은 외장 디스크(exFAT)가 아닌 `~/.vibe-hackathon-src.git` 에 있고 작업 폴더는 이 폴더다". 커밋 메시지마다 꼬리표가 붙습니다 — `(GAS @41, vibe-starter b29f421, Pages 0bd67f8)`처럼 **백엔드 버전·시작 저장소 커밋·화면 빌드** 세 가지를 한 줄에 적습니다.
- **2편과 이 글의 숫자는 비교하지 않습니다** — 2편의 8,660·6,890·5,653·9,166은 집계 시점과 방법이 이번 클론과 다릅니다. 이 글은 **11-01 22:24의 `main`을 클론해 센 값**(10,558·9,914·11,779·13,557줄, 라우트 92·뷰 46·`test()` 283)만 적습니다. 그 뒤 12-04에 화면 한 번 더 배포됐지만, 그 변경은 이 백업 밖입니다(14절).

> "2편은 이 플랫폼이 무엇인지 소개했고, 54편은 그 플랫폼의 비공개 소스 428파일을 열어 29커밋을 하나씩 읽은 글이다."

## 03 24일의 기록 — 커밋 29개

| # | 커밋 | 시각 (KST) | 메시지 (앞부분) | 파일 | +/− | 꼬리표 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `761949f` | 10-08 15:30 | DIT 바이브코딩 해커톤 웹앱 소스(운영 백엔드 v15, 화면 2e4fbb0d6217 기준) | 177 | +18,530/−0 | — |
| 2 | `03e7dcb` | 10-08 16:40 | 시작 저장소(starter/·publish-starter)·README 점검을 제목 아래 내용 기준으로·지침서 | 14 | +449/−25 | — |
| 3 | `837af58` | 10-08 16:59 | README 점검 보강(Fable 재검토 반영) · 운영 백엔드 v16 | 5 | +37/−9 | v16 |
| 4 | `69be47f` | 10-09 10:54 | v17: 예선 심사(심사 묶음·채점·선발 확정·본선 발표)·진행지침서 개정·P03 체육대회 점수판·시작 저장소 교체 | 40 | +2,837/−265 | v17 |
| 5 | `4b6a394` | 10-09 11:01 | 지침서 문구 정리(따로다→별개다) · PDF 재생성 | 2 | +1/−1 | — |
| 6 | `93d00d1` | 10-09 15:22 | 강사 교육 콘솔(#/teach)·교육 따라 하기(#/lesson)·지침서 90분판: 조교 없이 강사 혼자 버튼으로 진행 | 31 | +1,881/−311 | — |
| 7 | `7ca8458` | 10-09 18:10 | 예선 채점기: claude -p → AI-ONE 호출로 교체 — 줄 번호·무작위 경계 줄, json_schema 답, 429 대기·5분 제한 | 8 | +389/−194 | — |
| 8 | `a230df3` | 10-09 19:42 | 예선 채점기 재검토 반영: 키 가린 뒤 자르기·400/413/422 안내·한도 대기 1초·변형 검사 시험 | 4 | +80/−12 | — |
| 9 | `cc67edb` | 10-09 20:55 | 접수 마감 뒤 공개 화면에서 '팀 구성 중' 숨김 · clasp 로그인 도구(Cloud 범위 없이) | 6 | +241/−5 | — |
| 10 | `9537413` | 10-10 11:27 | 쉬운 예선: 앱 주소·공개 GitHub 하나 이상 + 앱 소개·만든 과정, 서버가 앱 주소 확인(리디렉트 5번)·지문 v1 · 심사 묶음 v2 · gjc 채점 도구 · AI-ONE 채점기 삭제 | 43 | +4,184/−1,733 | — |
| 11 | `1911961` | 10-10 11:33 | 지침서 PDF 다시 만듦(20261010판 사본과 같은 것) | 1 | +0/−0 | — |
| 12 | `d3176f7` | 10-10 11:57 | 채점 지침: 리허설(한 팀 1회차 실제 채점, 22분) 메모 반영 | 1 | +8/−6 | — |
| 13 | `86e8866` | 10-10 13:26 | 디스코드 알림: 접수한 팀의 참가자 활동도 개인정보·제출 주소 없이 알림 · GAS v19 · Pages 9046cb9 | 6 | +409/−31 | v19 · 9046cb9 |
| 14 | `e06001b` | 10-10 20:07 | 교육 시작·예선 마감 디스코드 알림(마감 7분 유예), 접수 마감 뒤 출전 포기 막기 | 13 | +364/−40 | @20 · 5aa4980 |
| 15 | `dd95b92` | 10-20 14:21 | 본선 운영: 저장소 등록 → 만족도 조사(드라이브 시트) → 최종 제출, 멘토 화면·멘토링 요청, 현황판 TV, 관리자 본선 탭 | 34 | +2,709/−139 | — |
| 16 | `5bc97d3` | 10-20 19:34 | 본선 AI 코드 심사: 서버 마스킹 묶음 → 운영자 컴퓨터 gjc 3회 채점 → 점수 올리기 | 25 | +2,491/−218 | — |
| 17 | `bba4af3` | 10-21 01:10 | 본선 AI 코드 심사: 버튼만 누르는 채점 도우미(AI-code-judge.command) | 20 | +2,420/−867 | @23 · ea2cd41 |
| 18 | `49ae697` | 10-21 16:48 | 본선 AI 코드 심사: 관리자 화면 버튼으로 채점(도우미는 화면 없는 LaunchAgent 서비스) | 25 | +1,519/−707 | — |
| 19 | `2cb8b9a` | 10-27 11:09 | 본선 AI 코드 심사: 새 기준표(6항목 50)·심사용 계정·AI 써 보기·측정, 본선 운영 보강 | 175 | +24,757/−1,265 | @28 · 563030e |
| 20 | `7e5b6b7` | 10-28 11:50 | 본선 시작 저장소 v2(Next.js 16·Prisma 7·Supabase 뼈대) 적용: Prisma 인증서 중계, 비밀값 가리개 보강 | 81 | +13,218/−275 | @30 · 9c8446c |
| 21 | `ccea73f` | 10-30 05:17 | 대형 화면 모션그래픽(현황판 LED·3D 배경)·수상 팀 고르기·시상식 화면, 연습은 관리자만 | 30 | +2,487/−133 | @31 · 634fba3 |
| 22 | `58410d2` | 10-30 09:54 | 관리자 화면 맨 위 「행사장 큰 화면」: 실전 모션그래픽 켜기·끄기·행사장 화면 열기·시상식 | 6 | +94/−42 | @31 · e743f3a |
| 23 | `350dd06` | 10-30 10:40 | 행사장 큰 화면 실전 고르기: 장면(시간표대로·제출 마감!·심사 중·수상 축하)·심사 팀·심사위원 이름 | 14 | +335/−34 | @32 · 6d49b5b |
| 24 | `deb144f` | 10-30 11:14 | 심사 순서: 끌어 놓기 · 단톡방 글 붙여 넣기 · 심사위원 화면도 그 순서 | 16 | +388/−60 | @34 · 6cbcdff |
| 25 | `267d442` | 10-30 11:37 | 심사 탭 표도 심사 순서: 코드 심사 표·최종 결과(점수 같거나 없으면) | 4 | +15/−4 | @35 · ae4818f |
| 26 | `ea25139` | **10-30 14:01** | **늦은 제출 감점: 원래 마감 뒤 최종 제출·미제출 팀 총점 감점** | 8 | +56/−8 | @36 · 3fb339a |
| 27 | `5e0fcd9` | 10-30 15:45 | 마감 뒤 관리자 저장소 고침: 최종 제출 기록 유지 | 2 | +18/−3 | @37 · 3fb339a |
| 28 | `d47f12b` | 10-30 15:56 | 늦은 제출 감점: 감점하지 않을 팀 설정·(팀명 1개) 제외 | 4 | +9/−1 | @39 · 54406c7 |
| 29 | `18ed4fa` | **11-01 22:24** | **참여 확인 서명: #/sign 로그인 없이 이름·학번+손글씨 서명, 「내 신청」 다시 서명, 관리자 [서명] 탭, 디스코드 서명/남은 사람 연번 알림** | 15 | +1,092/−13 | @41 · 0bd67f8 |
| | **합계** | **24일 6시간 53분 54초** | | **810** | **+81,018/−6,401** | v15→@41 |

- **커밋 시각은 KST**이고, 1번은 `2e4fbb0d6217` 빌드, 마지막은 `0bd67f8` 배포를 가리킵니다. 커밋 메시지 꼬리의 `@41`은 Apps Script **배포 버전 41**을 뜻합니다 — 첫 커밋의 v15에서 41까지, 24일 동안 백엔드만 26번 넘게 다시 배포된 셈입니다.
- **본선 이틀(10-29·30)에 커밋이 가장 많다** — 10-30 하루에 **8커밋**(05:17 → 15:56). 새벽 5시 17분의 행사장 큰 화면, 9시 54분·10시 40분의 장면 고르기, 11시 14분·11시 37분의 심사 순서, 14시 01분의 늦은 제출 감점(마감 13:30 직후), 15시 45분·15시 56분의 저장소 고침·감점 제외. 행사가 진행되는 동안 코드를 고치고 다시 배포한 기록입니다.
- **가장 긴 침묵은 9일 18시간** — `e06001b`(10-10 20:07) → `dd95b92`(10-20 14:21). 그 사이 행사 준비가 멈춘 게 아니라, 다음 큰 덩어리(본선 운영 34파일 +2,709)를 한 커밋에 모은 것입니다. 그다음 간격은 `49ae697`(10-21 16:48) → `2cb8b9a`(10-27 11:09) 5일 18시간, 10-28 11:50 → 10-30 05:17 1일 17시간.
- **가장 큰 커밋 셋** — `761949f` 177파일 +18,530(첫 백업), `2cb8b9a` 175파일 +24,757/−1,265(본선 AI 코드 심사 기준표·측정·써 보기), `7e5b6b7` 81파일 +13,218/−275(시작 저장소 v2). 셋을 합치면 53,505줄로 전체 증가의 66%입니다.
- **사라진 파일 13개** — 역대 경로 441개 가운데 지금 428개. `starter/`의 v1 화면(`index.html`·`app.js`·`data.js`·`server.js`·`public/*`), 예선 채점기의 `test/fake-aione.mjs`·`test/fake-claude.mjs`, `tools/judge-prompt.mjs`·`tools/judge-finals-app.html`이 삭제됐습니다. AI-ONE 게이트웨이 채점기(7~8번 커밋)가 10-10 `9537413`에서 **통째로 사라진** 것이 가장 큰 방향 전환입니다.

## 04 저장소의 지도 — 428파일 29,375,697바이트는 어디에 있나

| 위치 | 파일 | 줄 | 바이트 | 내용 |
| --- | --- | --- | --- | --- |
| `gas/` | 27 | 10,574 | 616,047 | Apps Script 백엔드 26파일 + `appsscript.json` — `Admin`·`Api`·`AppForm`·`AppPdf`·`Config`·`Departments`·`Files`·`Finals`·`FinalsJudge`·`FormFonts`·`FormTemplate`·`Github`·`Integrity`·`Judge`·`MentorLog`·`Notify`·`Prelim`·`PrelimJudge`·`PrelimTasks`·`Scoring`·`Security`·`Sign`·`Store`·`Survey`·`Team`·`Validate` |
| `web/` | 167 | 11,297 | 4,678,089 | 화면 소스 — `assets/views/` 뷰 46 · `assets/` 모듈 8 · `api/`(Vercel 함수 2) · `forms/`(신청서 hwpx·docx·pdf) · `assets/vendor/`(preact-htm + 프리텐다드 subset 92 woff2) · `index.html` · `og.png` |
| `test/` | 36 | 13,557 | 919,101 | 단위 시험 26파일(`test()` 283) + `e2e/` 3 + 하네스(`gas-harness`·`fake-gjc`·`fake-measure`·`fake-browser`·`finals-fixtures`) + `fixtures/` |
| `tools/` | 36 | 11,779 | 718,284 | 채점 도구·빌더·배포·증거·PDF — `judge.mjs`·`judge-browser.mjs`·`judge-run.mjs`·`judge-guard.mjs`·`judge-trial-mcp.mjs`, `judge-finals*.mjs` 15개, `doc-pdf.mjs`, `finals-evidence.mjs`, `build-pages.mjs`, `publish-pages.mjs`, `publish-starter.mjs`, `clasp-login.mjs`, `make-secrets.mjs`, `dev-server.mjs`, `nds_departments.py`·`make_forms.py`·`make_pdf_fonts.py`·`make_og.py`, `JUDGING.md`·`JUDGING-FINALS.md` |
| `docs/` | 65 | 2,058 | 20,980,517 | 안내서 6편(md + pdf) + 화면 그림 51장 + 인쇄 CSS 2 — `prelim-training-guide`(90분 교육), `finals-submit-guide`(23장), `finals-mentor-guide`(15장), `finals-judge-guide`(10장), `finals-lecturer-guide`(3장), `finals-lecturer-boilerplate-reply` |
| `starter/` | 56 | 12,843 | 641,134 | 본선 시작 저장소 v2 — Next.js 16·TypeScript·Prisma 7·Supabase 뼈대, `certs/supabase-ca.crt`, `src/lib/prisma-tls-relay.ts`(맥 Prisma CLI 인증서 중계), `docs/` 10편, `plans/` |
| `nextjs-supabase-starter/` | 30 | 9,675 | 355,837 | 강사님이 받은 원판(55개 파일 중 30개가 바뀌며 v2로) — 비교용으로 함께 둠 |
| 루트 | 11 | 2,834 | 466,688 | `README.md` 71,749바이트 130줄 · `.clasp.json` · `.gitignore` · `.claspignore` · `AI-code-judge.command` 3종 · `package.json` · `package-lock.json` · zip 2개(261028·nextjs) |
| **합계** | **428** | **74,617** | **29,375,697** | |

- **무게의 70%는 그림과 글꼴이다** — `docs/`만 20,980,517바이트(전체의 71%)이고, 그중 PDF 6개 14.2MB(`finals-submit-guide.pdf` 3.4MB·`finals-lecturer-guide.pdf` 3.1MB·`finals-mentor-guide.pdf` 3.0MB)와 화면 그림 51장 6.4MB입니다. 코드(GAS + 화면 + 도구 + 시험)는 약 5만 3천 줄로 3MB가 안 됩니다.
- **글꼴 92개가 저장소 안에 있다** — `web/assets/vendor/pretendard/`의 `PretendardVariable.subset.0~91.woff2` 2,957,724바이트. 공개 화면이 jsDelivr 대신 같은 주소에서 받게 하려는 것으로, README는 "글꼴(Pretendard)은 jsDelivr 대신 같은 주소에서 받는다"고 적습니다.
- **`.github/` 워크플로가 없다** — 이 백업에는 CI 설정이 없습니다. 시험은 `npm test`(`node --test test/*.test.mjs`), 화면 배포는 `node tools/publish-pages.mjs`를 운영자 컴퓨터에서 직접 돌리는 방식입니다. 커밋 메시지 꼬리의 `Pages 0bd67f8`은 공개 저장소 `skyman200/vibe`에 올라간 커밋 해시입니다.
- **`.clasp.json`이 백엔드의 주소를 가리킨다** — `rootDir: "gas"`, `scriptId`는 Apps Script 프로젝트 ID(README에도 1건). 비밀값이 아니라 프로젝트를 가리키는 식별자이고, 배포 URL은 `web/assets/endpoints.js` 한 곳에서 관리합니다("배포 주소(한 곳에서만 관리)").

## 05 백엔드 — Apps Script 26파일 10,558줄, API 92개, 함수 549개

백엔드는 Google Apps Script 하나(`executeAs: USER_DEPLOYING`, `access: ANYONE_ANONYMOUS`, V8, 시간대 Asia/Seoul, 스코프 4개 — spreadsheets·drive·script.external_request·script.scriptapp)입니다. `gas/Api.js` `doPost`가 `action` 하나로 길을 찾습니다.

- **라우트 92개** — `config`·`board`·`stage`(공개 3)부터 `teamCreate`·`teamJoin`·`teamSubmit`·`meUpdate`·`meWithdraw`, `prelimStart`·`prelimSubmit`, `judgeLogin`·`judgeScore`, `teachLogin`·`teachPrelim`, `mentorLogin`·`mentorHelp`·`mentorVisit`, `surveySubmit`·`finalSubmit`, `signSubmit`·`signOpen`, 그리고 `admin*` **53개**(`adminBoard`·`adminSettings`·`adminPrelimBundle`·`adminFinalsBundle`·`adminResults`·`adminAwards`·`adminStage`·`adminSigns`·`adminPurge`·`adminExport` …)입니다.
- **로그인 없이 부를 수 있는 요청은 12개뿐** — `OPEN_ACTIONS = ['config','board','stage','teamCreate','invitePreview','teamJoin','login','judgeLogin','teachLogin','mentorLogin','adminLogin','signOpen']`. 나머지 80개는 서명 토큰이 없으면 **전역 잠금에 닿기 전에** `AUTH`로 잘립니다("위조 토큰이 전역 잠금 대기열에 끼지 못하게").
- **원본은 시트가 아니라 스크립트 속성** — README는 "시트를 원본으로 쓰면 쓰기마다 전역 잠금을 약 3초 잡아 동시 신청이 몇 분씩 밀렸다. 속성 저장소는 잠금을 0.1초대로 줄인다"고 적습니다. 구글 스프레드시트는 5분 트리거가 갱신하는 **보기용 사본**, 감사 기록은 별도 시트입니다.
- **모든 답에 `action`을 싣는다** — 10-08에 화면이 "설정·참가현황을 빈 답으로 깨뜨리던" 사고의 원인은, 화면이 보낸 POST가 앞단에서 본문 없는 GET으로 바뀌어 도착해 `doGet`의 답(`{ok:true,service,time}`)을 성공으로 받아 버린 것이었습니다(README가 원인으로 적음). 그래서 `doPost`는 성공·실패 모든 답에 요청 이름 `action`을 마지막에 덧붙이고, 화면(`lib.js`·`retry.js`)과 공개 읽기 Vercel 함수(`web/api/public.js`)는 **보낸 요청과 `action`이 같은 답만** 받습니다. `doGet`은 이제 `BUSY`로만 답하고, 받은 주소 인자 중 `action`·`via`만 값까지 돌려줍니다(비밀번호가 보고로 나가지 않게).
- **공개 읽기 캐시 3개** — `PUBLIC_CACHE_SEC = { config: 30, board: 20, stage: 3 }`초. 답의 모양을 바꾸면 캐시 키 머리(`publicCacheKey_` → `'a1:' + action`)도 바꾸는 규칙이 코드 주석에 있습니다.
- **큰 파일 둘** — `Admin.js` 1,067줄(관리자 화면 처리)과 `AppPdf.js` 1,046줄. `AppPdf.js`는 한글 양식 PDF를 한컴오피스 배치 규칙대로 그리는 코드(글꼴 내장·줄 나눔·칸 나눔)이고, `FormFonts.js` 14줄·`FormTemplate.js` 8줄은 자동 생성된 데이터입니다(README "손대지 않는다").
- **트리거는 둘** — 5분마다 신청서 파일 점검·사본 동기화(`syncSheets`), 제출 마감 1초 뒤 한 번 마감 커밋 기록(`pinAtDeadline`). 트리거는 그때의 배포 버전 코드로 돌기 때문에, 백엔드를 새로 배포하면 편집기에서 `setup`을 한 번 실행해 Head로 돌게 합니다.

## 06 화면 — 뷰 46개 8,618줄, Preact·htm, 빌드마다 `v/<해시>/`

화면은 프레임워크 빌드가 아니라 브라우저가 ES 모듈을 그대로 읽는 구조입니다. `web/assets/vendor/preact-htm.js` 하나로 컴포넌트를 그리고, 화면마다 파일 하나(`assets/views/*.js`)입니다.

- **뷰 46개** — 참가자(`home`·`apply`·`board`·`me`·`me-finals`·`prelim`·`sign`·`lesson`·`privacy`), 운영(`admin`·`admin-prelim`·`admin-finals`·`admin-judge`·`admin-code-judge`·`admin-code-judge-helper`·`admin-awards`·`admin-sign`), 현장(`judge`·`mentor`·`board-tv`·`teach` 계열 13개·`stage` 계열 6개·`ceremony`·`finals-panels`·`finals-plan`·`tv-bits`·`teach-bits`). 가장 큰 뷰는 `admin.js` 920줄, `me.js` 544줄, `stage-scene.js` 446줄, `apply.js` 352줄, `sign.js` 327줄입니다.
- **화면 한 장의 크기는 7,381바이트(96줄)** — `web/index.html`에 `<meta http-equiv="Content-Security-Policy">`(script-src는 해시 1개만 허용), `<meta name="robots" content="noindex">`, `modulepreload` **55개**, `preconnect` 1개가 한 줄씩 들어 있습니다. 배포 때 `tools/build-pages.mjs`가 첫 화면(안내)을 크롬으로 미리 그려 HTML 안에 넣고, 앱이 뜨면 같은 요소를 이어받습니다(Preact 재사용).
- **배포마다 새 폴더** — 화면 스크립트는 `v/<내용 12자리 해시>/assets/`에서 받습니다. GitHub Pages가 모든 파일을 10분 캐시해 "새 페이지와 옛 스크립트가 섞이는" 사고를 막으려는 것으로, 최근 6개 빌드 폴더를 남깁니다(`v/builds.json`). 지금 라이브 `v/`는 빌드 6개입니다.
- **오류는 두 겹으로 처리** — 화면 오류는 화면마다 처음 한 번 저절로 다시 그리고, 같은 화면에서 또 나면 오류 줄(이름·메시지·배포 버전)과 [다시 시도]를 보입니다. 오류 보고는 `web/api/log.js`(Vercel 함수)가 디스코드로 보내는데, 보내기 전에 이메일·전화번호·긴 숫자열을 지웁니다(`web/assets/scrub.js`).
- **Vercel 함수 2개** — `api/public.js`(설정·참가현황을 CDN 캐시, 몰린 요청 합치기)와 `api/log.js`(화면 오류 보고). 둘 다 공개 저장소 `skyman200/vibe`에는 없는 서버 쪽 짝이고, 이 백업의 `web/api/`에 원본이 있습니다.

## 07 시험 — `test()` 283개, `assert` 3,001회, Node vm 위에서 진짜 `gas/*.js`를 돌린다

이 저장소에서 가장 인상적인 숫자는 테스트입니다. 26개 시험 파일 **10,862줄**, `test()` **283개**, `assert` **3,001회**. 그런데 시험의 방식이 보통과 다릅니다.

- **하네스가 Apps Script를 흉내 낸다** — `test/gas-harness.mjs` 431줄이 `gas/*.js` **실제 코드를 Node `vm` 컨텍스트에 그대로 올려** `doPost`를 부릅니다. PropertiesService(값 하나 9KB·전체 500KB 한도 초과 시 실서비스처럼 예외), SpreadsheetApp(따옴표 접두어 없는 `=`는 수식으로 보고 `#FORMULA`로 바꿈 — 수식 실행 사고를 시험이 잡게), DriveApp(휴지통), UrlFetchApp(`state.fetch`), ScriptApp(트리거 목록), `clock`(접수·제출 기간을 바꿔 시험), `Utilities.ungzip`(CRC·길이 틀리면 예외)까지 흉내 냅니다.
- **시험 파일의 무게** — `api.test.mjs` **3,821줄에 `test()` 91개**로 절반이 넘습니다. 그다음이 `finals.test.mjs` 669줄·`judge-finals.test.mjs` 483줄·`sign.test.mjs` 285줄(11-01 추가분). `judge.test.mjs` 18개, `teach-plan.test.mjs`·`judge-finals-run.test.mjs`·`finals-evidence.test.mjs` 15개씩, `stage-logic.test.mjs` 12개.
- **문서와 코드가 어긋나면 시험이 잡는다** — `finals-guides.test.mjs`는 안내서 그림 파일·심사 항목 배점·교육 끝 체크리스트·멘토링 라운드 시간·README 문의처가 코드와 같은지 봅니다. `index-html.test.mjs`는 `modulepreload` 목록과 CSP 해시를 봅니다. `starter.test.mjs`는 `starter/` 56파일 = 올릴 목록, README가 부록 F와 같은지, 비밀값·`.env`가 없는지 확인합니다.
- **브라우저가 필요 없는 흉내 셋** — `fake-gjc.mjs` 145줄(채점 에이전트), `fake-measure.mjs` 87줄(측정), `fake-browser.mjs` 27줄. 채점 도구가 LLM 없이도 끝까지 돌아가는지 시험합니다.
- **진짜 브라우저 E2E 3개** — `e2e/run.mjs` **1,427줄**(로컬 서버 + 실제 Chrome으로 신청~심사 전 과정), `e2e/live.mjs` 234줄(운영 배포본 점검 — 빈 DB에서만 돌고 자기가 만든 팀·심사위원만 지움), `e2e/load.mjs` 198줄(운영 배포본 100명 동시 부하 시험).
- **부하 시험 결과는 README에 남아 있다** — 2026-09-29 운영 배포본 실측: 100명 동시 열람 **3.1초** 안에 모두 응답, 팀장 25명 동시 팀 만들기 가장 늦은 사람 **6.8초**, 팀원 75명 동시 합류 절반 9.0초·가장 늦은 사람 **19.7초**, 팀장 25명 동시 제출(신청서 한글·PDF 생성 포함) + 로그인 100건 **16.1초**, 최종 데이터 25팀·100명·학번 중복 없음.
- **CI는 없다** — 이 백업은 `npm test`(`node --test test/*.test.mjs`)를 사람이 돌립니다. 커밋 메시지에 "시험"이라는 낱말이 아주 자주 붙습니다(`a230df3` 변형 검사, `5e0fcd9` 시험 3경우, `18ed4fa` `test/sign.test.mjs` 285줄). 시험도 커밋과 함께 커밋됐다는 뜻입니다. 이번 글에서 `npm test`를 다시 돌리지는 않았습니다(15절).

## 08 도구 — 36파일 11,779줄, 채점·증거·배포·PDF를 다 들고 있다

`tools/`는 이 해커톤의 운영 장비실입니다. 가장 큰 파일 다섯은 `finals-evidence.mjs` 1,417줄, `judge.mjs` 1,312줄, `judge-finals-app.mjs` 941줄, `finals-guide-shots.mjs` 663줄, `judge-finals-run.mjs` 562줄입니다.

| 도구 | 줄 | 하는 일 |
| --- | --- | --- |
| `judge.mjs` | 1,312 | 예선 채점 `prepare`(채점 폴더 생성)·`recheck`(앱 주소 다시 열어 지문 비교)·`collect`(회차 결과 → `scores.json`·`report.md`) |
| `judge-browser.mjs` | 496 | 팀·회차마다 새 Chrome 프로필. 모든 요청을 안의 프록시로 보내 **사설망·내 컴퓨터 주소 차단**, Gemini [계속] 자동 처리 |
| `judge-run.mjs`·`judge-guard.mjs`·`judge-trial-mcp.mjs` | 465·–·– | 회차 실행·가드·써 보기 도구(그 팀 서비스만 여는 브라우저 + 기록 저장) |
| `judge-finals*.mjs` 15개 | 합계 4천여 | 본선 코드 심사 — 묶음·로그인·측정(Lighthouse)·써 보기·3회 채점·답 검사·점수 합성(`judge-finals-rubric`)·비밀값 가리개(`judge-finals-secrets`) |
| `judge-finals-app.mjs` | 941 | 운영 컴퓨터의 채점 도우미(화면 없는 LaunchAgent `127.0.0.1:8790`) — 사이트 화면의 요청만 CORS로 받고, 서버가 내준 도우미 토큰을 서버에 확인 |
| `finals-evidence.mjs` | 1,417 | 본선 개발 기록 증거 묶음 — GitHub 서버 기록·git bundle·화면 사진·웨이백 보관본·sha256 manifest·RFC 3161 시각 인증·한국어 `report.pdf` |
| `doc-pdf.mjs` · `build-guide.mjs` · `guide-parts.mjs` | – | 안내서 md → PDF(쪽 번호·pandoc), 지침서의 `<!-- gen:… -->` 구간을 화면 데이터로 채움 |
| `finals-guide-shots.mjs` | 663 | 시험 서버를 장면마다 그 시각으로 띄우고 Chrome으로 누르며 안내서 그림 51장 촬영(빨간 번호 상자) |
| `build-pages.mjs` · `publish-pages.mjs` · `publish-starter.mjs` | – | 첫 화면 미리 그려 넣기·확인(스크립트 없이 첫 화면, 앱 이어받기) 후 Pages에 올림 · `starter/` 56파일을 공개 템플릿 `skyman200/vibe-starter`에 올림 |
| `clasp-login.mjs` | – | Cloud 범위(cloud-platform·service.management·logging.read)를 빼고 clasp 로그인 — 학교 Workspace의 비밀번호 재확인(`invalid_rapt`)을 피하려고 직접 만든 도구 |
| `make-secrets.mjs`·`make_forms.py`·`make_pdf_fonts.py`·`make_og.py`·`nds_departments.py` | – | 관리자 코드·비밀값 생성 · 신청서 hwpx/docx · PDF 글꼴 · 공유 미리보기 · 학과 51개(NDS에서) |
| `dev-server.mjs` | 405 | 로컬 시험 서버(시드 12팀, 관리자 코드 `TESTADMINCODE`) |

- **도구는 로컬에서만 돈다** — 채점 폴더·기록(`report.md`·`runs/`·`shots/`)은 운영 PC에만 남고 서버로 올라가지 않습니다. 서버는 AI를 부르지 않습니다(README: "서버는 AI를 부르지 않는다").
- **개인정보는 서버에서 가린 뒤에만 AI로** — 코드 심사 묶음을 만들 때 성명·학번·연락처·이메일·학과·팀명·프로젝트명·GitHub 계정·저장소 이름과 API 키 같은 비밀값을 **서버에서** 가리고 무작위 심사 번호(`F01…`)만 붙여 내려줍니다("개인정보가 심사 AI로 가지 않게 — 국외 이전 동의는 Google·Vercel 뿐").
- **Python 도구 4개** — `make_forms.py` 381줄, `make_pdf_fonts.py`, `make_og.py`, `nds_departments.py`. 글꼴은 맑은 고딕(Microsoft Word)·HY헤드라인M·함초롬돋움(한컴오피스)에서 뽑아 PDF에 넣습니다.

## 09 대회가 끝난 뒤에 온 커밋 넷 — 13:30 → 14:01 → 15:45 → 15:56 → 11-01 22:24

이 글이 가장 보여 주고 싶은 부분입니다. 10-30 13:30은 결과물 제출 마감이었고, 그 뒤에 커밋 넷이 더 왔습니다. 순서를 시각대로 적으면 이렇습니다.

| 시각 (KST) | 커밋 | 바뀐 것 | 왜 |
| --- | --- | --- | --- |
| 10-30 **13:30** | (마감) | — | 결과물 제출 마감 |
| 10-30 **14:01** | `ea25139` | **늦은 제출 감점** — 원래 마감(`lateAfter`) 뒤 최종 제출·미제출 팀은 총점에서 `latePenalty`점 감점 (8파일 +56/−8) | 마감을 늘린 날, 제때 낸 팀과 늦은 팀을 총점에서 가르기 |
| 10-30 **15:45** | `5e0fcd9` | **마감 뒤 관리자 저장소 고침** — 저장소 주소를 바꾸면 `finalAt`·`finalBy`를 마감 전에만 비우게 (2파일 +18/−3) | 마감 뒤 운영진이 잘못 적힌 주소를 고쳐도 '최종 제출 안 함 -2'이 붙지 않게 |
| 10-30 **15:56** | `d47f12b` | **감점하지 않을 팀** 설정(`lateExempt`) — 쉼표 목록, 팀 이름 비교는 띄어쓰기·대소문자 무시 (4파일 +9/−1) | 10/30 운영진 결정: 등록 저장소를 잘못 적어 마감 뒤 고친 팀 1팀을 제때 낸 것으로 |
| **11-01 22:24** | `18ed4fa` | **참여 확인 서명 `#/sign`** — 가스 317줄·화면 327줄·관리자 탭 115줄·시험 285줄 (15파일 +1,092/−13) | 결과 보고서 부록 「본선 참여자 명단(〈표 39〉)」 서명란을 학생이 직접 채우게 |

- **`latePenalty_`(gas/Scoring.js)의 규칙은 짧고 날카롭다** — ① `latePenalty`가 0 이하면 감점 없음 ② 팀 이름이 `lateExempt` 목록과 같으면 감점 없음 ③ `finalAt`이 없으면 `penalty: pts, note: '최종 제출 안 함'` ④ `finalAt`이 `lateAfter`의 그 분이 끝나는 시각(`kstEndMs_`)보다 뒤면 `penalty: pts, note: 'HH:MM 최종 제출'` ⑤ 아니면 0. `finalAt`은 서버가 누른 시각으로 적은 한국 시각이라 앞 16자가 '날짜T시:분'입니다.
- **감점은 총점에서 뺀다** — `total = code + live − late.penalty`. 관리자 표에는 `-2(최종 제출 안 함)`처럼 `penalty`와 `lateNote`가 함께 보입니다. 실격 팀은 감점 계산에서 빠지고 맨 뒤로 갑니다.
- **설정 기본값** — `lateAfter: '2026-10-30T13:30'`, `latePenalty: '2'`, `lateExempt: '…'`(팀명 1개 — 공개 글에는 쓰지 않습니다). 관리자 [설정]에서 '늦은 제출 기준 시각'(datetime)·'늦은 제출 감점(점)'(정수 0~10)·'감점하지 않을 팀'(글 200자)을 바꿀 수 있습니다.
- **15:45 커밋의 diff가 말해 주는 것** — `Admin.js` `apiAdminTeam_`에서 저장소 주소가 바뀔 때 비우던 목록에서 `finalAt: '', finalBy: ''`를 떼어 내고, **마감 전일 때만** 지우도록 바꿨습니다(`Date.now() <= kstEndMs_(s.submitDeadline) ? { finalAt: '', finalBy: '' } : {}`). 시험에는 세 경우가 들어갔습니다 — 마감 뒤 주소 고침은 최종 제출 기록 유지·마감 커밋은 비움, 마감 전 주소 바꿈은 기록 비움.
- **시각이 이야기를 만든다** — 마감 13:30 → 감점 14:01(31분 뒤) → 기록 보존 15:45(1시간 44분 뒤) → 감점 제외 15:56(11분 뒤). 코드가 운영을 따라간 1시간 55분이고, 그 뒤 마지막 커밋(서명)은 대회가 끝나고 **2일 8시간 54분** 뒤였습니다. 대회가 끝났다고 시스템이 끝난 게 아닙니다.

## 10 손글씨 서명 `#/sign` 해부 — 11-01 22:24의 마지막 커밋, 15파일 +1,092/−13

보고서 서명란을 받으려고 만든 화면입니다. 마지막 커밋의 메시지는 이렇게 적습니다 — "참여 확인 서명: #/sign 로그인 없이 이름·학번+손글씨 서명, 내 신청에서 다시 서명, 관리자 [서명] 탭(목록·그림 받기·지우기), 디스코드 서명/남은 사람 연번 알림 (GAS @41, vibe-starter b29f421, Pages 0bd67f8)".

- **15파일 +1,092/−13** — `gas/Sign.js` **317줄(새 파일)**, `web/assets/views/sign.js` **327줄(새 파일)**, `web/assets/views/admin-sign.js` **115줄(새 파일)**, `test/sign.test.mjs` **285줄(새 파일)**, `gas/Api.js` 3줄(`signSubmit`·`signOpen`·`adminSigns` 라우트), `gas/Config.js` 5줄, `gas/Notify.js` 6줄, `gas/Store.js` 5줄, `gas/Team.js` 5줄, `app.css` 17줄, `app.js` 6줄, `lib.js` 2줄, `admin.js` 4줄, `me.js` 2줄, `web/index.html` 6줄.
- **누가 — 본선 진출 팀(발표 뒤, 실격 아님)의 팀원 본인만** — `signTeam_`이 `visibleStatus_(team.status, s) === SELECTED && !dqTeamIds_[team.id]`를 봅니다. 발표 전이면 `signRoster_()`가 빈 목록입니다.
- **언제 — 대회가 끝난 뒤부터** — `signPhase_`는 `submitPhase_ === 'closed'`일 때 `open`. 결과물 제출 마감 전에는 서명을 받지 않습니다.
- **어디서 — 로그인 없이 `#/sign`** — 단톡방에 주소 하나만 올리면 됩니다(`apiSignOpen_`). 명단의 **이름(NFC·공백 제거)과 학번(9자리)이 둘 다 맞아야** 하고, 틀린 시도는 **이름마다 15분에 10번**까지(`attemptsLeft_(key, 10)`·`recordAttempt_(key, 900)`). 이미 서명한 사람은 이 길로는 **다른 그림으로 바꿀 수 없습니다**("남이 덮어쓰지 못하게") — 같은 그림을 다시 보낸 재시도만 그대로 성공합니다. 다시 서명은 「내 신청」에 로그인해서, 또는 운영진이 관리자 [서명] 탭에서 지운 뒤.
- **무엇을 — 휴대폰 화면에 손가락으로 쓴 획** — `views/sign.js`가 `pointer` 획을 점마다 굵기가 다른 중간점 곡선으로 그리고, 제출할 때 **글씨 둘레만 잘라 투명 배경 PNG(3배 배율, 최대 1800×700)**로 보냅니다. 안내선·글자는 그림에 들어가지 않습니다. 획 길이가 40px(CSS)보다 짧으면 서명으로 받지 않습니다(`MIN_INK`).
- **서버의 PNG 검사** — `vSignPng_`가 data URL 형식·base64 길이·디코드 결과를 보고, **200바이트 ≤ 크기 ≤ 400,000바이트**, PNG 시그니처 8바이트 + `IHDR`, **너비 60~2400 · 높이 30~1400**을 확인합니다. 빈 그림·너무 큰 그림은 거절합니다.
- **저장** — 드라이브 신청서 폴더에 `[대표 학과] 팀명 참여 확인 서명 성명 (학번).png`(이름에 학번이 들어가니 실제 값은 공개하지 않습니다). 팀원 행에는 `signAt`·`signFile`·`signHash`(SHA-256 앞 24자)만 둡니다. 다시 서명하면 이전 파일은 휴지통, 반영에 실패하면 방금 올린 파일을 휴지통으로(`trashFile_`). 전체 파기 때 폴더째 지워집니다.
- **연번은 보고서 명단과 같은 순서** — `signRoster_()`는 본선 팀을 **심사 순서**(`judgingOrder_` — 관리자가 정한 순서 → 테이블 번호 → 이름)로, 팀 안에서는 팀장 먼저·합류 순으로 늘어놓고 `1·2·5번`처럼 번호를 붙입니다. 관리자 [서명] 탭은 연번·팀·학과·학번·성명·서명 시각, [서명 그림 받기](보고서에 넣을 PNG를 한 파일로 — 내려받기 기록을 먼저 남김), 잘못된 서명 지우기.
- **디스코드에는 연번만** — 서명할 때마다 "서명한 사람(N명)/남은 사람(N명)"을 팀별 연번으로 보내고, 성명·학번은 보내지 않습니다("개인정보 국외 이전 동의가 Google·Vercel 에 대한 것이라서"). 알림 제목은 `참여 확인 서명 N/M명 — 모두 끝남`처럼 됩니다.
- **서명 문장** — "본인은 (행사명)(기간, 장소)에 본선 진출 팀의 팀원으로 참가하였음을 확인합니다." 화면에서 목적·항목·보관·거부권을 안내하고 확인 체크를 받습니다(`agree !== true`면 거절).

## 11 심사 순서와 행사장 큰 화면 — 10-30 새벽부터 점심까지의 세 커밋

- **심사 순서(`deb144f`, 10-30 11:14, 16파일 +388/−60)** — 본선 순회 심사의 순서를 관리자가 정합니다. ① 끌어 놓기(`moveItem`) ② **단톡방 글 붙여넣기**(`matchOrder`) — "이름(팀명_학과) 1번째" 같은 줄에서 팀 이름(괄호 안·밖·기호 무시)을 먼저 찾고, 없으면 팀원 이름으로 찾습니다. 모르는 줄·겹친 줄·빠진 팀을 각각 돌려줍니다. 한 글자 입력은 맞추지 않습니다. ③ 심사위원 화면도 같은 순서로. 다음 커밋 `267d442`(11:37)은 심사 탭 표(코드 심사 표의 '몇 번째', 최종 결과의 동점 처리)도 그 순서로 맞췄습니다.
- **행사장 큰 화면(`ccea73f`, 10-30 05:17, 30파일 +2,487/−133)** — 현황판 LED·3D 배경 모션그래픽, 수상 팀 고르기, 시상식 화면. 뷰 파일이 `stage.js`·`stage-fx.js`·`stage-led.js`·`stage-logic.js`·`stage-scene.js`·`stage-trophy.js`·`ceremony.js` 7개 생겼습니다. 오전 9:54 `58410d2`는 관리자 화면 맨 위에 「행사장 큰 화면」을 올려 실전 모션그래픽 켜기·끄기·행사장 화면 열기·시상식을 두고 연습은 그 아래로, 10:40 `350dd06`은 장면 고르기(시간표대로·제출 마감!·심사 중·수상 축하)·심사 팀·심사위원 이름을 넣었습니다.
- **심사 순서 코드의 시험 데이터에 주의** — `stage-logic.test.mjs`의 "심사 순서 붙여넣기" 시험은 **실제 단톡방 글에서 가져온 것으로 보이는 이름 8명분·팀명 8개·학과**를 그대로 담고 있습니다(13절). 글에는 쓰지 않았습니다.

## 12 보안·개인정보 설계 — 비밀번호 64회 HMAC, 토큰 6종, 마스킹은 서버에서

- **비밀번호는 되돌릴 수 없게** — `pinHash_(pin, salt)`는 `salt + ':' + pin`을 서버 비밀값 `PIN_PEPPER`로 **HMAC-SHA256 64회 반복**합니다. `PIN_PEPPER`·`TOKEN_SECRET`은 최초 요청 때 스크립트 속성에 생성(`boot_`)되고 저장소·시트에는 없습니다. 보기용 시트에는 해시도 없습니다.
- **토큰 6종** — `TOKEN_TTL_MS = { member: 12h, judge: 24h, admin: 12h, teach: 12h, mentor: 36h, jhelper: 12h }`. 토큰은 `body.hmac(TOKEN_SECRET)`이고, `bindTag_`로 비밀번호·코드 해시에 묶어 **비밀번호나 코드를 바꾸면 옛 토큰이 모두 무효**가 됩니다. 관리자 로그인은 메모리에만 둡니다("개인정보 원문을 보는 로그인이라").
- **시도 제한은 캐시 카운터** — `attemptsLeft_`·`recordAttempt_`가 `CacheService`의 `rl:` 키를 셉니다. 예선 세션 코드는 학번마다 10분에 10번(31문자 6자리 = 약 8.9억 가지), 서명 이름은 15분에 10번, 초대 코드는 **잠그지 않습니다**(31문자 8자리 ≈ 8.5×10¹¹ 가지라 맞힐 수 없고, 잠그면 남의 팀 모집을 막는 수단이 되기 때문).
- **가림은 화면이 아니라 서버가** — 공개 화면·다른 팀원 화면에는 학번·연락처·이메일이 흐리게, 성명은 `김*훈` 식으로 보이는데, "가린 칸은 서버가 원문을 아예 보내지 않은 자리표시다(개발자 도구로도 볼 수 없음)". 원문은 관리자만 봅니다. 감사 기록 시트에는 개인정보 원문을 적지 않습니다.
- **디스코드 알림의 경계** — 알림에 보내는 것은 참가현황에 공개되는 팀명·대표 학과·참가 주제·프로젝트명과 상태·인원·접수 수, 사건의 종류뿐입니다. 학번·성명(가린 성명도)·연락처·이메일·티셔츠 사이즈 값, 제출한 앱 주소·GitHub 주소·앱 소개·만든 과정은 보내지 않습니다. 실패하면 5분 트리거가 다시 보냅니다(최대 6시간). 알림이 실패해도 신청은 성공입니다.
- **화면 쪽 방어** — `web/index.html`의 CSP(`default-src 'self'`, script-src는 해시 1개만, connect-src에 script.google.com·Vercel 주소·127.0.0.1 채점 도우미 두 포트), `referrer: strict-origin-when-cross-origin`, `robots: noindex`. 다른 사이트 iframe 안에서 열면 `window.top !== window.self`로 화면을 막아 안내로 바꿉니다(GitHub Pages는 헤더를 못 붙여서 스크립트로). 오류 보고에서 이메일·전화번호·긴 숫자열을 지웁니다(`scrub.js`).
- **외부로 나가는 개인정보의 상한** — 국외 이전 동의를 Google·Vercel로 받았고, 그래서 심사 묶음·알림·시트 모두 "동의 범위 안"으로 설계됐습니다. 응답은 이름·학번·팀 없이 응답일과 답만 시트에 쌓습니다.

## 13 개인정보·비밀 점검 — 428파일·29커밋 전수에서 나온 것

**0건인 것 (좋은 소식):**

- `.secrets/`와 `gas/Secrets.js`는 `.gitignore`로 빠져 있고, **29커밋 이력 어디에도 등장하지 않습니다**(`git log --all --name-only`에서 0건).
- **디스코드 웹훅 실값 0건** — 시험 파일 3곳의 가짜 상수(`…/webhooks/1520000000000000001/A1b2_C3d4-…`)만 있습니다.
- **API 키·토큰 실값 0건** — `starter/.env.example`·`nextjs-supabase-starter/.env.example`은 자리 표시(`PROJECT_REF`·`URL_ENCODED_PASSWORD`)뿐이고, `.crt` 1개는 Supabase 루트 인증서(공개 CA)입니다.
- **전화번호는 전부 가짜** — `010-1234-5678`류 12종, 학번 픽스처는 `2024xxxxx`·`2026xxxxx`(e2e용), 이름 `김도윤` 등은 지어낸 이름입니다.
- **실제 학생의 서명 그림·신청서·제출본은 저장소에 없습니다** — 드라이브 폴더에 있고, 저장소는 코드만 담습니다.

**0건이 아닌 것 (정리할 것, 공개 글에는 값을 쓰지 않음):**

- **시험 픽스처에 실제 참가자로 보이는 이름 8명분** — `test/stage-logic.test.mjs` 157~170줄(`deb144f`, 10-30 11:14)에 팀명 8개·팀원 이름 8개·학과가 들어 있습니다. 단톡방 심사 순서 글을 그대로 시험 데이터로 옮긴 것으로 보입니다. **비공개 저장소 안이라 유출은 아니지만**, 시험이라는 이유로 실명이 남는 것은 표준에 맞지 않습니다. 지어낸 이름으로 바꾸는 것을 권고합니다.
- **실제 팀명 1개가 설정 기본값에 하드코딩** — `gas/Config.js` 161줄 `lateExempt: '…'`과 그 주석(`d47f12b`). 운영진 결정을 코드 기본값에 박아 둔 것이라, 공개 저장소(`skyman200/vibe`)에는 나가지 않지만 비공개 소스 안에는 남습니다. 다음 해에는 이 값을 빈 문자열로 두고 설정 화면에서 넣거나, 결정 기록을 문서로 옮기는 편이 낫습니다.
- **운영 계정 식별자** — `cdi3477@aicode.dit.ac.kr`(README·드라이브 소유자), Apps Script scriptId(`.clasp.json`·README), 배포 URL(`web/assets/endpoints.js`). 모두 비밀은 아니고 공개 사이트가 이미 쓰는 주소이지만, README에는 "소유 계정"이라고만 적어도 됩니다.
- **개인 메일 2건** — `starter/package.json`의 `progdper@gmail.com`, `test/clasp-login.test.mjs`의 `ptkanghoon@gmail.com`(다른 계정 시험용). 지어낸 주소로 바꿔도 됩니다.
- **문의처(공개)** — `contactName`·`contactPhone`·`contactEmail` 기본값은 사이트 하단에 공개되는 문의처라 문제 아닙니다.

**정리 권고 한 줄**: 저장소 자체는 비공개라 노출 사고는 아니지만, 1) 시험 픽스처 실명 8세트는 지어낸 이름으로 교체, 2) `lateExempt` 기본값의 팀명은 빈 값으로, 3) 개인 메일 2건은 예시 주소로. 이 셋은 다음 대회 전에 10분이면 고칠 수 있습니다.

## 14 라이브 — 2026-12-30 16:35 KST에 `/vibe/`가 말하는 것, 그리고 백업의 경계

- **HTTP 200 · 177,574바이트** — `https://skyman200.github.io/vibe/`는 오늘도 열립니다. `last-modified`는 **12-04 09:22 KST**. 헤더에는 `access-control-allow-origin: *`, `strict-transport-security`, `cache-control: max-age=600`이 있고, CSP는 헤더가 아니라 HTML의 `<meta>`로 붙습니다. `noindex` 메타도 HTML 안에 있습니다.
- **`version.json`은 빌드 하나를 가리킨다** — `{"id":"4de183f9431c","at":"2026-12-04T00:21:53.677Z"}`. `v/builds.json`에는 빌드 6개가 남아 있습니다 — `4de183f9431c`(12-04 09:22 KST)·`a9bfe9cd95de`(11-01 22:24 KST)·`a4fe34da04a7`(10-30 15:55)·`81d46dad295f`(10-30 13:59)·`f0a1f24f2b11`(10-30 11:36)·`f547b6d64faa`(10-30 11:12).
- **마지막 백업 커밋과 라이브의 시각이 맞는다** — 백업 마지막 커밋 `18ed4fa`는 11-01 22:24:18 KST, 꼬리표 `Pages 0bd67f8`; `v/builds.json`의 둘째 빌드 `a9bfe9cd95de`는 11-01 22:24:09 KST. 9초 차이입니다. 즉 **11-01 22:24의 서명 커밋이 올린 빌드가 12-04까지 라이브였고**, 그 뒤 `4de183f9431c`로 한 번 더 배포됐습니다.
- **첫 화면이 미리 그려져 있다** — 내려받은 HTML에서 태그를 걷어낸 글자는 이렇게 시작합니다. "DIT 바이브코딩 해커톤 2026 … 간호학과 › 실습 일정과 준비물을 한눈에 보는 앱 만들어 줘 … 2026. 10. 29.(목) ~ 10. 30.(금), 2일간 … 신청 100명(25팀)·본선 14팀 … **18팀 접수 완료 · 72 / 100명** … 접수 마감". `modulepreload` 55개. 행사가 끝나고 **61일**이 지난 뒤에도 접수 결과 18팀·72명이 첫 화면에 그대로 박혀 있습니다(공개 정보라 개인정보는 아닙니다).
- **백업의 경계선** — 공개 화면 저장소 `skyman200/vibe`는 2026-09-28에 만들어져 **56커밋**, 마지막이 `85bb56d`(2026-12-04 09:22 KST, 59파일, `version.json`·`v/builds.json`·새 빌드 파일). 비공개 백업의 마지막 커밋(11-01)과 라이브의 마지막 배포(12-04) 사이에 **배포 1건이 백업 밖에서** 일어났습니다. 그 커밋의 파일 목록은 빌드 폴더(`v/4de183f9431c/…`)와 `version.json`·`builds.json`뿐이라, 바뀐 내용이 화면 수정인지 설명 문구인지는 이 글에서 보지 않았습니다(15절).
- **지금 라이브는 "접수 마감" 상태다** — 첫 화면 문구에 "접수 마감"이 있고, 18팀·72명·본선 14팀이 보입니다. 대회(10-30) 뒤 접수 화면이 계속 열려 있지만 `noindex`라 검색에는 잡히지 않게 되어 있습니다.

## 15 정직하게 — 하지 않은 것과 확인하지 못한 것

- **라이브 GAS를 부르지 않았습니다** — `config`·`board` 같은 공개 읽기조차 요청하지 않았습니다. 라이브에서 확인한 것은 HTML·`version.json`·`v/builds.json`·`endpoints.js`의 HTTP 응답과 글자뿐입니다.
- **디스코드 알림을 보내지 않았습니다** — `gas/Notify.js`의 동작은 코드와 시험 파일(`test/sign.test.mjs` 등)로만 읽었습니다.
- **`npm test`·E2E·부하 시험을 돌리지 않았습니다** — Node 하네스(`gas-harness.mjs`)와 `e2e/`가 있다는 것, `test()` 283개·`assert` 3,001회를 셌다는 것까지만 확인했습니다. 시험이 지금 모두 통과하는지는 이 글로 확인되지 않습니다.
- **화면을 다시 빌드하지 않았습니다** — `build-pages.mjs`로 빌드하면 라이브 `4de183f9431c`·`a9bfe9cd95de`가 같은 해시로 나오는지는 확인하지 않았습니다.
- **12-04 배포 이후의 변경은 모릅니다** — 공개 저장소 `skyman200/vibe`의 56번째 커밋 `85bb56d`가 무엇을 바꿨는지는 파일 목록(59개, 빌드 폴더)만 봤습니다.
- **검색 색인 미확인** — `/vibe/`는 `noindex`라 검색에 안 잡히려는 페이지이고, 이 글이 가리키는 `vibe-coding/vibe-hackathon-src/` 페이지의 실제 색인 여부는 확인하지 않았습니다.
- **시각·값의 출처** — GitHub API의 `created_at`·`pushed_at`, 커밋 시각, 파일 크기·줄 수는 2026-12-30 KST 클론과 API가 준 값입니다. 라이브 응답의 `last-modified`는 GitHub Pages가 준 값입니다.
- **익명화** — 이 글에는 실제 참가자 이름·학번·연락처·팀명(감점 제외 팀 포함)·웹훅·키·배포 URL을 쓰지 않았습니다. "18팀 72명"은 첫 화면에 공개된 집계 수입니다.

## 16 검증 — 2026-12-30 KST에 잰 값

| 대상 | 값 | 어떻게 확인했나 |
| --- | --- | --- |
| 저장소 | `skyman200/vibe-hackathon-src` · private true · fork false · license null · created 2026-10-08T06:30:25Z · pushed 2026-11-01T13:24:20Z · size 25,236KB · language JavaScript · default_branch main · stars 0 · forks 0 · issues 0 · tags 0 · branches 1 · has_pages false | GitHub API `repos` |
| 커밋 | 29개 · `761949f`(2026-10-08 15:30:24 KST) → `18ed4fa`(2026-11-01 22:24:18 KST) · 24일 6시간 53분 54초 · +81,018/−6,401 · 파일 손댄 횟수 810 · 머지 0 · 작성자 skyman200(naver 28·noreply 1) | `git log`·`--numstat` |
| 날짜 분포 | 10-08 3 · 10-09 6 · 10-10 5 · 10-20 2 · 10-21 2 · 10-27 1 · 10-28 1 · 10-30 8 · 11-01 1 · 최장 간격 9일 18시간 13분(`e06001b`→`dd95b92`) | `git log` |
| 파일 | `git ls-files` 428개 · 29,375,697바이트 · 텍스트 74,617줄 · 역대 경로 441(삭제 13) · woff2 92·js 84·mjs 67·png 52·md 41·json 20·ts 13·pdf 7·css 6·svg 6·tsx 4·py 4·command 3·webp 3·zip 2 | 클론 후 직접 계산 |
| 디렉터리 | docs 65(20,980,517B) · web 167(4,678,089) · test 36(919,101) · tools 36(718,284) · starter 56(641,134) · gas 27(616,047) · root 11(466,688) · nextjs-supabase-starter 30(355,837) | `git ls-files` |
| 백엔드 | `gas/*.js` 26파일 10,558줄 615,605바이트 · `Api.js` 라우트 92(admin* 53) · `OPEN_ACTIONS` 12 · `function` 549 · 최대 Admin.js 1,067·AppPdf.js 1,046·PrelimJudge.js 801·Prelim.js 792·Team.js 704·Integrity.js 658·FinalsJudge.js 512 | 클론 후 정규식·계산 |
| 규칙 값 | 팀 4인 · 신청 100명(25팀) · 본선 14팀 · 초대 코드 8자리(31문자) · 예선 과제 24개·48시간 · 세션 코드 6자리 3시간 · 코드 심사 50(구동 10·디자인 10·반응속도 5·보안 10·안정성 10·AI 5) · 대면 50(15·15·10·10) · `lateAfter` 2026-10-30T13:30 · `latePenalty` 2 · `TOKEN_TTL_MS` 6종(12·24·12·12·36·12시간) | `gas/Config.js`·`Security.js`·`Prelim.js` |
| 화면 | `web/` 167파일 · 뷰 46개 8,618줄 · 벤더 제외 JS 56파일 9,914줄 · CSS 6파일 1,114줄 · `index.html` 7,381바이트 96줄 · modulepreload 55 · CSP script-src 해시 1개 · noindex · preact-htm + 프리텐다드 92 woff2 | 클론 후 계산 |
| 도구 | `tools/` 36파일 11,779줄 — finals-evidence 1,417 · judge 1,312 · judge-finals-app 941 · finals-guide-shots 663 · judge-finals-run 562 · judge-browser 496 · judge-run 465 · judge-finals 415 · dev-server 405 · make_forms.py 381 | `wc -l` |
| 시험 | `test/` 36파일 13,557줄 — `*.test.mjs` 26파일 10,862줄 · `test()` 283 · `assert` 3,001 · api.test 3,821줄(91개) · gas-harness 431 · e2e run 1,427·live 234·load 198 | 클론 후 정규식 |
| 문서·시작 | `docs/` 65파일(md 6·pdf 6 14.2MB·png 51·css 2) · `starter/` 56파일 12,843줄 · `nextjs-supabase-starter/` 30파일 9,675줄 · zip 2 · `README.md` 71,749바이트 130줄 | `git ls-files`·`wc` |
| 라이브 | `/vibe/` 200 · 177,574바이트 · last-modified 12-04 09:22 KST · `version.json` id `4de183f9431c` · builds 6 · 첫 화면 "18팀 접수 완료·72/100명·본선 진출 14팀·접수 마감" · noindex · modulepreload 55 | `curl`·파일 글자 |
| 공개 화면 저장소 | `skyman200/vibe` public · has_pages true · 486파일(assets 156·v 323·forms 3·index.html·og.png·version.json) · 56커밋(2026-09-28 → 12-04 `85bb56d`) | GitHub API |
| 비밀·개인정보 | `.secrets`·`gas/Secrets.js` 이력 0 · 웹훅 실값 0(가짜 3곳) · API 키 0 · 전화 가짜 12종 · **실참가자로 보이는 이름 8세트(시험 1파일)** · **실제 팀명 1개(설정 기본값)** · 개인 메일 2건 | 428파일·29커밋 검색 |

## 17 이 연재 안에서 — 2편·52편·53편과 나란히

| 편 | 날짜 | 저장소 | 규모 | 핵심 |
| --- | --- | --- | --- | --- |
| 2편 `hackathon` | 2026-11-08 | `skyman200/vibe` (공개) · 개요 | 약 3만 줄·77 API·11화면·185 테스트 (2편 집계) | 단 하나의 URL로 끝낸 교내 해커톤 — 개요 소개 |
| 52편 `dit-cert-fixtures` | 2026-12-28 | `skyman200/dit-cert-fixtures` (공개) | 커밋 1개 · 8파일 157줄 | 가짜 앱 3개로 인증 판정 시험 |
| 53편 `master-staging` | 2026-12-29 | `skyman200/master-staging` (공개) | 커밋 9개 · 450파일 7,205,998바이트 · 빌드 6개 | staging 화면과 Pages 배포 해시 |
| **54편 `vibe-hackathon-src`** | **2026-12-30** | **`skyman200/vibe-hackathon-src` (비공개)** | **커밋 29개 · 428파일 29,375,697바이트 · 74,617줄 · GAS 10,558줄 · 라우트 92 · `test()` 283** | **대회 뒤 커밋 4개(늦은 제출 감점·저장소 고침·감점 제외·손글씨 서명 `#/sign`) 포함 운영 소스 전수 실측** |

- **2편과 54편**: 2편은 11-08에 GitHub 연동 전 개요로 이 플랫폼을 소개했고, 54편은 그 플랫폼의 비공개 운영 소스를 11-01 22:24의 마지막 커밋에서 잘라 428파일을 전수한 실측기입니다. 2편의 숫자(8,660·6,890·5,653·9,166·77·185)는 시점·방법이 달라 나란히 비교하지 않았습니다.
- **53편과 54편**: 53편은 공개 staging 저장소의 배포 파이프라인(빌드 6개·Actions 21회)을, 54편은 비공개 운영 저장소의 코드(백엔드 92 라우트·뷰 46·도구 36·시험 283)를 다뤘습니다. 둘 다 "확인한 값만 적고, 확인하지 못한 것은 확인하지 못했다고 적는다"는 기준을 씁니다.
- **52편과 54편**: 52편은 가짜 데이터로 인증 판정을 시험한 157줄이었고, 54편의 시험 36파일은 그와 또 다른 층의 시험 — Apps Script 실제 코드를 Node vm에서 돌리는 하네스 — 를 보여 줍니다.
- **시리즈 허브**: 1~54편 전체 목차는 [바이브 코딩 실전기](https://skyman200.github.io/vibe-coding/)에 있습니다.

## 18 정리 — 54편이 남기는 일곱 줄

1. **대회가 끝났다고 시스템이 끝난 게 아니다.** 마감 13:30 뒤에 커밋 4개 — 감점(14:01)·기록 보존(15:45)·감점 제외(15:56)·손글씨 서명(11-01 22:24) — 가 더 왔습니다. 실운영은 마감이 아니라 **보고서와 정산**까지 이어집니다.
2. **감점 하나에도 규칙이 다섯 줄 있다.** `latePenalty_`는 0 이하·제외 팀·미제출·마감 뒤 제출·정상의 다섯 갈래를 `penalty`와 `note`로 돌려주고, 총점에서 뺍니다. 늦은 제출 감점 기본값은 2점, 기준 시각은 원래 마감 13:30입니다.
3. **손글씨 서명은 로그인 없이도 본인만 쓴다.** `#/sign`은 이름(NFC·공백 제거)과 학번이 명단과 둘 다 맞아야 받고, 이름마다 15분 10회로 막고, 서명한 사람은 다른 그림으로 덮어쓰지 못하게 했습니다. PNG는 200~400,000바이트·60~2400×30~1400만 받습니다(가스 317줄·화면 327줄·시험 285줄).
4. **비공개 백업은 428파일 29,375,697바이트, 74,617줄이다.** 그 안에 GAS 26파일 10,558줄(라우트 92·함수 549), 뷰 46개 8,618줄, 도구 36파일 11,779줄, 시험 36파일 13,557줄(`test()` 283·`assert` 3,001)이 있고, 무게의 71%는 docs의 PDF 14.2MB와 화면 그림 51장입니다.
5. **시험이 운영 코드를 직접 돌린다.** `gas-harness.mjs`가 `gas/*.js`를 Node vm에 올려 `doPost`를 부르고, PropertiesService 9KB·500KB 한도와 수식(`#FORMULA`)까지 흉내 냅니다. CI는 없고, 커밋 메시지에 "시험"이 붙은 커밋이 계속 이어집니다.
6. **비밀값은 0건, 다만 시험 픽스처에 실명이 남았다.** `.secrets`·`gas/Secrets.js`는 29커밋 이력 0건, 웹훅·키 0건. 그러나 `test/stage-logic.test.mjs`에 실제 참가자로 보이는 이름·팀명·학과 8세트, `gas/Config.js` 기본값에 실제 팀명 1개, 개인 메일 2건이 있습니다 — 비공개라 유출은 아니지만 다음 대회 전에 지어낸 값으로 바꾸는 것이 맞습니다.
7. **라이브는 오늘도 200이다.** `/vibe/` 177,574바이트, `version.json` `4de183f9431c`(12-04 09:22 KST), 첫 화면 "18팀 접수 완료·72/100명·본선 14팀". 11-01 백업 마지막 커밋이 올린 빌드(`a9bfe9cd95de`) 뒤로 배포가 한 번 더 있었고, 그 변경은 이 백업 밖입니다.
