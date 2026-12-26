---
Title: "[바이브 코딩 실전기 50편] 99커밋 중 2커밋이 내 것 — 43파일 +3,096/−113줄: cmux-iphone에 얹은 Web Push(RFC 8291)·재부팅 자동시작·바인드 재시도, 시험 60개 | 김강훈 교수"
URL: "https://skyman200.github.io/vibe-coding/cmux-iphone/"
Markdown: "https://skyman200.github.io/vibe-coding/cmux-iphone/index.md"
Author: "김강훈 (동의과학대학교 교수 · DIT AI 허브센터 팀장)"
Description: "공개 저장소 skyman200/cmux-iphone(비포크·MIT)의 99커밋(2026-03-26 01:37:56→08-05 15:01:30 KST, 132일 13시간 23분 34초) 가운데 skyman200 본인 커밋은 2개. 업스트림 lim-won/cmux-iphone HEAD 982da7d(2026-06-24 07:58:48 KST) 위에 얹은 463cae8(2026-08-05 13:58:24 KST)은 43파일 +3,096/−113줄 — 의존성 0의 Web Push(VAPID ES256 JWT·RFC 8291 aes128gcm KAT), 재부팅 자동시작(autostart-install.js 303줄·watchdog 60초·rc 가드), LAN 바인드 재시도(bind-retry.js 39줄·EADDRNOTAVAIL), 네트워크 신원(clientIdentity·isSecureRequest), WebAuthn 검증(webauthn.js 105줄, 잠금은 꺼 둠), 단위 시험 7파일 547줄(총 60개 통과). 81ccb48(15:01:30 KST)은 11파일 +33/−33 소유권 재지정. GitHub Actions 2회 모두 성공. 이 환경에 Node·Xcode가 없어 시험·빌드는 미실행, 클론·diff·API로만 확인."
Published: "2026-12-26"
Updated: "2026-12-26"
Site: "https://skyman200.github.io"
---

Vibe Coding Ops 50 · cmux-iphone (공개 · 비포크) — 2026-03-26 01:37 → 08-05 15:01 KST · 132일 13시간 / 내 커밋 2개는 08-05 13:58 → 15:01

# [바이브 코딩 실전기 50편] 99커밋 중 2커밋이 내 것 — 43파일 +3,096/−113줄: cmux-iphone에 얹은 Web Push(RFC 8291)·재부팅 자동시작·바인드 재시도, 시험 60개

업스트림 97커밋 위에 얹은 2커밋 — 의존성 0의 Web Push, 잠드는 cmux 창을 깨우는 자동시작, 주소가 없을 때의 bind 재시도, 루프백 프록시 뒤에서 갈라진 레이트리밋

**작성자** 김강훈 교수 (동의과학대학교 물리치료과 교수·학과장 / DIT AI 허브센터 팀장)

**발행일** 2026년 12월 26일

**대상** `skyman200/cmux-iphone` (공개 저장소·비포크) · 업스트림 `lim-won/cmux-iphone` · GitHub Actions CI 2회 · **근거** 2026-12-26 KST 클론·코드 실측 + GitHub API

> **근거의 범위.** 이 글은 세 갈래를 섞지 않습니다. ① **저장소 기록** — 공개 저장소 `skyman200/cmux-iphone`을 2026-12-26에 클론해 직접 읽은 커밋 99개(`a0619c8..81ccb48`)와 `463cae8`·`81ccb48`의 diff, 파일, 시험 파일, 커밋 안에 들어 있는 시험 산출물. ② **GitHub 기록** — API가 돌려준 저장소 메타데이터(별·포크·라이선스·만든 날), 업스트림 `lim-won/cmux-iphone`의 HEAD(`982da7d`), 태그 2개, Actions 실행 2회의 **결론과 시각**. Actions 로그는 만료(HTTP 410)되어 전문을 받지 못했습니다. ③ **커밋 안의 기록** — `test/artifacts/`의 `test-output.txt`(60/60)·`adversarial-report.txt`·`reboot-heal-transcript.txt`·`native-surface.txt`는 작성자가 시험할 때 남겨 함께 커밋한 값이므로, 그렇다고 밝혀 인용합니다. 이 환경에는 Node도 npm도 Xcode도 없어 **시험을 돌리거나 앱을 빌드하지 못했습니다** — 시험 숫자는 커밋된 결과 파일과 시험 파일에서 읽은 값이고, CI는 "두 번 다 성공했다"는 결론만 확인했습니다.

이 저장소의 커밋은 99개입니다. 그중 **97개는 내 커밋이 아닙니다.** 임승원(`lim-won`)의 커밋이 70개, `shobhit99`·`Shobhit Bhosure`의 커밋이 25개, `Chen Chia Yang`·`LitoMore`가 각 1개. `skyman200`, 즉 이 글의 작성자 이름으로 남은 커밋은 **딱 2개** — `463cae8`(2026-08-05 13:58:24 KST)과 `81ccb48`(같은 날 15:01:30 KST)입니다. 50편은 그 2개 커밋이 무엇을 했고, 무엇을 하지 않았는지에 대한 이야기입니다.

무대는 `cmux-iphone`입니다. 맥에서 돌리는 작은 Node 브리지 하나가 Claude Code 훅 이벤트를 받고, cmux 워크스페이스를 실시간으로 비추고, Codex를 감시하다가, **HTTP + Server-Sent Events**로 아이폰과 애플워치에 넘깁니다. 아이폰의 SwiftUI 앱은 페어링 코드로 연결해 세션과 터미널 출력을 보고, 권한 요청에 답합니다. 클라우드도, 계정도, 호스팅할 서버도 없고, 브리지는 기본값으로 루프백(`127.0.0.1`)에만 바인딩되며 폰 접근은 Tailscale이나 신뢰하는 LAN으로 명시적 opt-in입니다. 이 저장소는 그 프로젝트를 **포크가 아니라 새 집으로 옮긴** 저장소(`isFork: false`, `parent` 없음)이고, 97개의 앞선 커밋 해시가 업스트림과 그대로 같습니다.

50편 특집으로 적어 둘 것은 **선 긋기**입니다. 남의 오픈소스를 내 운영 환경에 맞게 확장할 때, "어디까지가 원작이고 어디까지가 내 작업인지"를 커밋 메시지·문서·글에서 일관되게 밝히는 법. 이 글이 그 선을 지키려고 숫자와 해시를 그대로 적었습니다.

## 01 한눈에 — 99커밋 중 2커밋, 43파일 +3,096/−113줄

| 항목 | 2026-12-26 KST에 바로 잰 값 |
| --- | --- |
| 저장소 | `skyman200/cmux-iphone` · **공개** · 비포크 · MIT · 만든 때 2026-08-05 14:57:39 KST · `pushed_at` 2026-08-05 15:01:31 KST · size 3,895KB · 기본 브랜치 `main` · star 0 · fork 0 · 이슈·PR 0 · GitHub Releases 0 · 태그 2개(`v0.1.0` 9783b39 · `v0.1.1` 88c3a27) · 언어 Swift·JavaScript·HTML·Shell·Ruby · 설명 "Watch and control your Claude Code, Codex, and cmux sessions from your iPhone and Apple Watch — LAN/Tailscale bridge, no cloud." |
| 업스트림 | `lim-won/cmux-iphone` (2026-06-22 17:03:15 KST 개설 · 26 star · 6 fork) — 뿌리는 `shobhit99/claude-watch`(MIT) |
| 기간 | 첫 커밋 `a0619c8`(shobhit99, 2026-03-26 01:37:56 KST) → 마지막 커밋 `81ccb48`(2026-08-05 15:01:30 KST) = **132일 13시간 23분 34초** |
| 내 커밋 | **2개** — `463cae8`(2026-08-05 13:58:24 KST) **43파일 +3,096/−113줄**(추가 24·수정 19) · `81ccb48`(15:01:30 KST) **11파일 +33/−33줄** · 두 커밋 사이 **1시간 3분 6초** |
| 커밋 99개의 작성자 | 임승원 70 · shobhit99 22 · Shobhit Bhosure 3 · **skyman200 2** · Chen Chia Yang 1 · LitoMore 1 |
| 추적 파일 | 101 → **125개**(+24) · `server.js` 2,843줄 · `webclient.html` 874줄 · `cmux.js` 558줄 · 브리지 JS 5,495줄 · 시험 `.mjs` 764줄(별도) |
| 시험 | `npm test` = `node --test test/unit/*.test.mjs` · 시험 파일 10개 **764줄**(새로 7개 547줄, 원래 3개 217줄) · 커밋된 결과 `test-output.txt` **tests 60 · pass 60 · fail 0 · 398.52ms** · 적대적 리포트 13사례 + 레드팀 지적 1건(수정·재검증) |
| CI | `.github/workflows/ci.yml` 2 job — `bridge`(우분투·Node 22·`npm ci`·`npm test`·버전 일치 검사) · `app`(macos-latest·xcodegen·xcodebuild iOS Simulator) · 실행 **2회 모두 success** · 로그는 만료(HTTP 410)라 상태만 확인 |
| 버전·릴리스 | `VERSION` **0.1.1 그대로** · `package.json` 0.1.1 · 태그 `v0.1.1` 정지 · GitHub Release 0 · `CHANGELOG.md`는 `[0.1.0] - Unreleased` 정지 |

- **이 글의 한 문장**: 업스트림 HEAD(`982da7d`) 위에 얹은 커밋 하나가 브리지에 **폰으로 오는 백그라운드 알림(Web Push)**·**재부팅 자동시작**·**부팅 직후 바인드 재시도**·**네트워크 신원 구분**·**WebAuthn 검증 뼈대**를 들여왔고, 그 옆에 시험 7파일 547줄과 시험 산출물 5개 225줄을 같이 넣었습니다.
- **내가 만든 것이 아닌 것**: 브리지의 본체(`server.js`의 기존 핸들러, 훅 수신, 페어링, cmux 미러, Codex 승인), SwiftUI 아이폰·워치 앱 35개 Swift 파일, Homebrew 패키징, CI 워크플로 2개, 문서 4개 언어 — 모두 업스트림의 것입니다. 제 2번째 커밋 `81ccb48`은 그 문서·배지·tap 주소의 소유자 이름을 `lim-won`에서 `skyman200`으로 바꾼 **33줄 치환**입니다.
- **직접 해 본 것과 못 해 본 것**: 저장소 클론, `git log`·`git show`·`--numstat`·파일 읽기, GitHub API(메타·태그·Actions 실행 결론), 커밋 안 산출물 읽기는 직접 했습니다. Node·npm·Xcode가 없어 `npm test`·`xcodebuild`는 **직접 돌리지 못했습니다**. 커밋된 `test-output.txt`의 60/60과 CI 2회 성공은 **그때의 기록**입니다.
- **실제로 해 보지 않은 것**: 진짜 아이폰으로 Web Push 알림 받기, 실제 재부팅 후 자가치유, 실제 FaceID 잠금 해제, Tailscale Serve https 뒤의 실기기 페어링. 커밋된 `native-surface.txt`·`reboot-heal-transcript.txt`는 작성자가 맥에서 남긴 기록이고, 제가 실행한 것이 아닙니다.

## 02 99커밋의 지도 — 97개는 업스트림, 2개는 내 것

| 작성자 | 커밋 | 밀어 넣은 기간(KST) | 이 저장소에서 한 일 |
| --- | --- | --- | --- |
| 임승원 (`lim-won`) | 70 | 2026-06-20 18:40 → 06-24 07:58 | `agent-watch` → `agent-iphone` → `cmux-iphone`으로 이름을 다시 세우고, OSS 공개 준비·기기별 토큰·페어링 코드·보안 강화·Tailscale 안내·Homebrew·CI·v0.1.0·v0.1.1 |
| shobhit99 | 22 | 2026-03-26 01:37 → 03-28 09:46 | 뿌리 `claude-watch` — 서버·iOS·Watch 첫 골격 |
| Shobhit Bhosure | 3 | 2026-03-26 08:59 → 04-25 07:37 | 같은 뿌리의 서버·워치 시뮬레이터 작업 |
| Chen Chia Yang (`Unayung`) | 1 | 2026-03-28 22:58 | 기여 1건 |
| LitoMore | 1 | 2026-04-10 01:34 | 기여 1건 |
| **skyman200** | **2** | **2026-08-05 13:58 → 15:01** | `463cae8` 기능 확장 · `81ccb48` 소유권 재지정 |

- **계보**: `shobhit99/claude-watch`(MIT) → `lim-won/cmux-iphone`(2026-06-22 개설) → `skyman200/cmux-iphone`(2026-08-05 14:57:39 KST 생성). `skyman200/cmux-iphone`은 GitHub에서 **포크가 아닙니다**(`isFork: false`, `parent` 없음). 대신 앞선 97개 커밋의 해시가 업스트림과 그대로 같습니다 — 첫 커밋 `a0619c8`, 태그 `v0.1.0`(9783b39)·`v0.1.1`(88c3a27), 그리고 제 첫 커밋의 부모 `982da7d`(2026-06-24 07:58:48 KST)까지 넷을 대조해 확인했습니다. `982da7d`는 업스트림 `lim-won/cmux-iphone`의 현재 HEAD입니다.
- **42일의 빈칸**: 업스트림 마지막 커밋 `982da7d`(2026-06-24 07:58:48 KST)와 제 첫 커밋 `463cae8`(2026-08-05 13:58:24 KST)의 사이는 **42일 5시간 59분 36초**입니다. 커밋 메시지 첫 줄이 그 빈칸을 설명합니다 — "Consolidate local work done after v0.1.1 that was never committed"(v0.1.1 이후 로컬에서 하던 일을 한 번에 정리해 올린다).
- **첫 커밋 `463cae8`**: 제목 `feat: web push, autostart, bind-retry, net-identity + tests`. 본문에 7줄짜리 목록이 붙어 있습니다 — Web Push(VAPID/RFC8291)·autostart·bind-retry·net-identity·PWA 아이콘·iOS+Watch Xcode 갱신·`.gjc/` gitignore.
- **두 번째 커밋 `81ccb48`**: 제목 `chore: re-home ownership to skyman200 (badges, links, tap, formula, author)`. 11개 파일에서 `lim-won`을 `skyman200`으로 바꾼 **+33/−33줄** — README 4개 언어의 CI 배지·릴리스 배지·`brew install`·`git clone` 주소, `HOME` tap 경로, formula의 `homepage`·`url`, `skill/SKILL.md`의 `author`, 이슈 템플릿의 보안 신고 링크. 기능 변경은 없습니다.
- **두 커밋의 간격**은 1시간 3분 6초입니다. 같은 날 오후에, 로컬에 쌓아 둔 변경(43파일)을 먼저 올리고, 그다음 문서와 주소의 소유자를 고쳤습니다. GitHub이 저장소를 만든 시각(14:57:39 KST)은 첫 커밋 시각보다 59분 15초 뒤이고, 첫 CI 실행(14:57:59 KST)보다 20초 빨랐습니다.

## 03 463cae8 안을 열면 — 43파일의 다섯 덩어리

`463cae8`은 **43파일, +3,096/−113줄**입니다. 그중 **24개는 새 파일**, 19개는 기존 파일 수정입니다. 추적 파일은 101개에서 125개로 늘었습니다. 가장 큰 파일부터 내려가면 이렇습니다.

| 파일 | + | − | 무엇을 넣었나 |
| --- | --- | --- | --- |
| `skill/bridge/server.js` | 578 | 21 | 라우트 20 → **41개**(+21), Web Push 발송, WebAuthn 라우트, bind 재시도 루프, 요청 신원으로 레이트리밋·https 게이트 |
| `skill/bridge/webclient.html` | 454 | 22 | PWA 매니페스트·서비스 워커 등록·알림 구독 UI, FaceID 잠금 화면, 슬래시 명령 시트 |
| `skill/bridge/lib/autostart-install.js` | 303 | 0 | 자동시작 3종(로그인 스크립트·LaunchAgent·셸 rc 가드)과 60초 watchdog 생성·제거 |
| `skill/bridge/cmux.js` | 222 | 21 | `readTerminalRich`(화면 replay 스팬), 슬래시 명령 실행·메뉴 목록, 작업 중 터미널 감시, 새 워크스페이스 |
| `skill/bridge/test/unit/autostart-install.test.mjs` | 154 | 0 | rc 가드 편집 멱등성·멀웨어 같은 입력 13사례 |
| `skill/bridge/commands/autostart.js` | 121 | 0 | 부팅 가드가 부르는 자가치유 명령(잠금·휴면 창 제거·/health 대기) |
| `skill/bridge/test/unit/webauthn.test.mjs` | 119 | 0 | WebAuthn 등록·어서션 검증 7검사 |
| `skill/bridge/lib/webauthn.js` | 105 | 0 | CBOR 부분 디코더·COSE EC2 키 변환·등록/어서션 검증 |
| `skill/bridge/lib/vapid.js` | 104 | 0 | VAPID ES256 JWT와 RFC 8291 aes128gcm 암호화 |
| `skill/bridge/test/artifacts/adversarial-report.txt` | 99 | 0 | 적대적 테스트 리포트(13사례 + 레드팀 지적) |
| `skill/bridge/test/unit/vapid.test.mjs` | 92 | 0 | RFC 8291 부록 A KAT 벡터 포함 4검사 |
| `skill/bridge/lib/push-store.js` | 73 | 0 | 기기별 푸시 구독 저장소(0600) |
| `skill/bridge/test/unit/push-store.test.mjs` | 69 | 0 | 구독 중복·410 정리·기기 철회 전파 6검사 |
| `skill/bridge/test/artifacts/test-output.txt` | 68 | 0 | `node --test` 결과 60/60 |
| `skill/bridge/commands/doctor.js` | 52 | 0 | 재부팅 자가치유 3행, Tailscale HTTPS·Serve 진단 |
| `skill/bridge/lib/net-identity.js` | 47 | 0 | `isLoopbackAddr`·`clientIdentity`·`isSecureRequest` |
| `skill/bridge/lib/credential-store.js` | 45 | 0 | WebAuthn 공개키·자격증명 id 저장(0600) |
| `skill/bridge/sw.js` | 41 | 0 | 서비스 워커(push 표시, 알림 클릭 → 세션으로) |
| `skill/bridge/lib/bind-retry.js` | 39 | 0 | `classifyBindError`·`nextBackoff` |
| `skill/bridge/commands/setup.js` | 24 | 19 | 휴면 워크스페이스 제거·강제 생성, 자동시작 설치 |
| `skill/bridge/lib/config.js` | 24 | 0 | 0600 파일 경로 4개, 자동시작·watchdog 경로, `serve` 설정 |
| `skill/bridge/commands/pair.js` | 19 | 0 | `pair --set <6자리>` 고정 코드 변경 |
| `skill/bridge/commands/uninstall.js` | 7 | 0 | 자동시작·가드 제거 |
| `README.md` · `REMOTE-SETUP.md` | 11 · 7 | 0 · 2 | 재부팅 생존 설명, 문제 해결 한 줄 |
| `.gitignore` | 3 | 0 | `.gjc/` 제외(에이전트 세션 상태·토큰 로그) |

남은 파일은 `.github`·iOS Xcode 프로젝트·스킴·`project.yml`(Xcode 26 대응 갱신 4파일), PWA 아이콘 3개(PNG), `bin/cmux-iphone.js`(숨은 명령 `autostart` 5줄), `run-in-cmux.sh`(환경 표시 5줄), `lib/sys.js`(`stablePath` 이동 10줄), `lib/devices.js`(`idForToken` 7줄)입니다.

- **덩어리 1 — Web Push**: `vapid.js` 104 + `push-store.js` 73 + `sw.js` 41 + 서버 라우트 5개 + `webclient.html`의 PWA 부분 + 아이콘 3개.
- **덩어리 2 — 재부팅 자동시작**: `autostart-install.js` 303 + `commands/autostart.js` 121 + `doctor.js` 52 + `setup.js` 43 + `config.js` 24 + `pair.js` 19 + `uninstall.js` 7 + `sys.js` 10 + `run-in-cmux.sh` 5 + `bin` 5.
- **덩어리 3 — 바인드 재시도**: `bind-retry.js` 39 + `server.js`의 `bindWithRetry`(120초 예산·1초 시작·5초 상한).
- **덩어리 4 — 네트워크 신원과 WebAuthn**: `net-identity.js` 47 + `webauthn.js` 105 + `credential-store.js` 45 + `devices.js` 7 + 서버 라우트 5개 + `webclient.html`의 잠금 화면.
- **덩어리 5 — 시험과 기록**: 시험 7파일 **547줄** + 산출물 5파일 **225줄** = 772줄. 3,096줄의 **24.9%**가 시험과 기록입니다.

## 04 Web Push를 의존성 0으로 — VAPID JWT와 RFC 8291 aes128gcm

`skill/bridge/package.json`의 런타임 의존성은 `bonjour-service` 하나뿐입니다. 이 커밋은 거기에 라이브러리를 더하지 않았습니다. Web Push에 필요한 두 조각 — **VAPID(ES256 서명 JWT)**와 **RFC 8291 `aes128gcm` 암호화** — 을 `node:crypto`만으로 직접 썼습니다. 파일 첫 줄의 주석이 그 이유를 말합니다: "Hand-rolled deliberately (F5: near-zero-dep). Correctness is pinned by the RFC 8291 Appendix A known-answer vector in test/unit/vapid.test.mjs — treat that test as a hard merge gate."

### ④-1 키는 0600, 서명은 ES256 (`lib/vapid.js` 104줄)

- **키**: P-256(`prime256v1`) 키쌍을 만들어 공개키는 65바이트 비압축 점(`0x04` + X 32 + Y 32), 개인키는 32바이트 스칼라로 base64url에 담습니다. `loadOrCreateKeys`는 첫 실행 때 `vapid-keys.json`에 **0600**으로 저장하고 이후 재사용합니다.
- **VAPID 헤더(RFC 8292)**: 헤더 `{typ:"JWT", alg:"ES256"}`, 본문 `{aud: 엔드포인트의 origin, exp: 지금+12시간, sub: https://<tailnet 호스트> 또는 mailto:cmux-iphone@cmux.app}`을 서명해 `Authorization: vapid t=<JWT>, k=<공개키>`로 보냅니다. `crypto.sign("sha256", …, {dsaEncoding:"ieee-p1363"})`로 JWS가 원하는 64바이트 고정 길이 서명을 만듭니다.
- **암호화(RFC 8291)**: 구독의 `p256dh`(65바이트)·`auth`(16바이트)를 풀어, 일회용 ECDH 키를 만들고 공유 비밀 X를 계산합니다. `IKM = HKDF(salt=auth, ikm=ecdh, info="WebPush: info" 0x00 uaPublic asPublic, 32)` → `CEK = HKDF(IKM, salt, "Content-Encoding: aes128gcm" 0x00, 16)`, `NONCE = HKDF(IKM, salt, "Content-Encoding: nonce" 0x00, 12)`. 평문에 종료 표시 `0x02`를 붙여 AES-128-GCM으로 잠그고, 헤더 `salt(16) | rs(4096, 4바이트 빅엔디언) | idlen(65) | keyid(=asPublic 65바이트)`를 앞에 붙입니다.
- **정답지로 묶는다**: `vapid.test.mjs` 92줄의 첫 검사가 "encryptPayload reproduces the RFC 8291 Appendix A vector"입니다. RFC 부록 A의 고정 입력(고정 salt·고정 서버 개인키)으로 같은 암호문이 나오는지 확인하고, 왕복 복호화·키 길이(65/32)·JWT 검증(`aud`·`exp`)까지 4검사를 겁니다. 직접 쓴 암호 코드에서 가장 무서운 것은 "돌아가는데 틀린 것"인데, 그걸 공식 정답지 하나로 막은 셈입니다.

### ④-2 구독은 기기별로, 410은 지운다 (`lib/push-store.js` 73줄 · `sw.js` 41줄)

- **구독 저장소**: 엔드포인트를 키로 중복을 합치고(재구독은 교체), 레코드마다 소유 `deviceId`를 붙입니다. 파일은 `push-subscriptions.json`, 권한 **0600**. 깨진 레코드는 불러올 때 버립니다.
- **철회는 연쇄한다**: 기기를 철회(`removeByDevice`)하면 그 기기의 구독도 같이 사라집니다. 푸시 서비스가 **410 Gone**(또는 404)을 주면 그 엔드포인트만 골라 지웁니다.
- **기기별 종류 필터**: `prefs`에 `approval`·`complete`가 있어 기기마다 "승인 요청 알림"과 "작업 완료 알림"을 따로 끕니다.
- **서비스 워커(`sw.js` 41줄)**: `push` 이벤트에서 JSON을 읽어 `showNotification`을 띄우고, `tag`를 `cmux-<세션>`으로 잡아 같은 세션 알림을 겹치지 않게 하며, `badge`가 숫자면 `navigator.setAppBadge`로 앱 배지도 맞춥니다. 알림을 누르면 열려 있는 창을 찾아 `/?session=…`으로 이동하고, 없으면 새 창을 엽니다.
- **언제 보내나**: `sendPush`는 승인 요청이 표면화될 때(3곳)와 작업이 완료될 때(4곳)에만 불립니다. SSE 재생에는 절대 부르지 않아, 다시 연결한 폰에 같은 알림이 또 가지 않습니다. 제목에 "승인"이 있으면 `approval`, 아니면 `complete` 종류로 보내고, 본문은 180자에서 자릅니다. 6초마다 도는 cmux 작업 감시가 "작업 중"에서 빠진 세션을 찾으면 `✓ 작업 완료` 푸시를 쏩니다.
- **서버 라우트 5개**: `GET /push/vapid-public`(공개키), `POST /push/subscribe`(구독 등록), `POST /push/unsubscribe`, `POST /push/prefs`, `POST /push/test-self`(그 기기로 실제 푸시 한 발). 마지막은 "서버에서 폰까지 정말 오는가"를 손으로 확인하는 진단 버튼입니다.

### ④-3 https가 아니면 412 — iOS가 허락하는 자리

`handlePushSubscribe`는 구독을 받기 전에 `isSecureRequest`를 봅니다. 아니면 **412**와 함께 `"https origin required (enable Tailscale Serve HTTPS)"`를 돌려줍니다. 이유는 iOS입니다. 서비스 워커, Web Push, 플랫폼 WebAuthn은 **CA가 신뢰하는 https 출처**에서만 허락됩니다. 브리지 자체는 TLS를 끝내지 않으므로, Tailscale Serve가 https를 받아 루프백으로 넘기는 구성을 씁니다. `doctor.js`는 `tailscale status --json`의 `CertDomains`, `tailscale serve status`를 읽어 **Tailscale HTTPS**와 **Serve https origin** 두 행을 PASS/WARN으로 보여 주고, Serve가 없으면 `tailscale serve --bg --https=443 http://127.0.0.1:<포트>` 명령을 그대로 찍어 줍니다. `webclient.html`도 `window.isSecureContext`를 보고 "보안 빌드(https) · 알림/FaceID 잠금 사용 가능"과 "일반 빌드(http)"를 갈라 표시합니다.

- **왜 아이폰 앱이 아니라 웹인가**: README에 따르면 무료 Apple ID로 빌드한 네이티브 앱은 푸시 알림이 없고(로컬 알림만), 7일마다 만료됩니다. 그래서 백그라운드 알림은 브리지가 서빙하는 **PWA**(`GET /`의 웹 클라이언트) 쪽에 붙였습니다. 매니페스트(`/manifest.webmanifest`)의 `start_url`에 고정 페어링 코드를 실어, 홈 화면에 추가하면 바로 잇게 했습니다.
- **알림 UI**: 웹 클라이언트의 설정 시트에 "🔔 알림 켜기/끄기", 종류별 체크박스 2개, "🔔 알림 다시 켜기 + 진단" 버튼이 생겼습니다. 진단 버튼은 권한·서비스 워커·VAPID 키·구독·서버 등록을 한 줄씩 `L.push`로 찍어 어디서 막혔는지 보여 줍니다.

## 05 재부팅 뒤 잠드는 "Agent Bridge" — 자동시작 3종과 60초 watchdog

이 커밋에서 가장 긴 파일은 `lib/autostart-install.js`(303줄)입니다. 왜 이렇게 길어졌는지가 이 커밋의 가장 실전적인 이야기입니다.

### ⑤-1 cmux가 복원한 창은 휴면이다

- **launchd는 cmux 소켓에 못 닿는다**: 파일 머리 주석은 "a launchd agent cannot reach the cmux control socket (empirically: `cmux ping` from launchd → \"Failed to write to socket\")"라고 적습니다. 그래서 cmux 러너의 브리지는 cmux **GUI 세션 안의 워크스페이스**에서 돌아야 합니다.
- **그런데 재부팅하면**: cmux는 자동실행 LaunchAgent로 다시 뜨지만, 전용 배경 워크스페이스 `Agent Bridge`는 **휴면(dormant)** 상태로 복원합니다 — "lazy hydration: its terminal shows is_ready=false, no tty, until someone views it". 그 창의 셸이 아예 돌지 않으니, 옛 설계는 재부팅마다 브리지가 죽어 있었습니다.
- **해법**: cmux가 부팅 때 다시 띄우는 것은 **보이는** 워크스페이스들의 로그인 셸이고, 그 셸은 `~/.zshrc`를 다시 읽습니다. 그래서 자동시작을 휴면 창이 아니라 **아무 대화형 cmux 셸**에서 발화하는 셸 rc 가드로 옮겼습니다. 사용자 조작은 0입니다.

### ⑤-2 셸 rc 가드 — detached subshell이 아니라 disown 자식

`guardBlock(port)`이 `~/.zshrc`(bash면 `~/.bash_profile`)에 넣는 관리 블록은 네 조건을 겹칩니다.

1. `$CMUX_SOCKET_PATH`가 있을 때만 — cmux 세션이 아니면 아무 일도 안 합니다.
2. `$CMUX_IPHONE_SUPERVISOR`가 없을 때만 — 감독자 자신의 창에서는 다시 돌지 않습니다(재귀 차단).
3. `case $- in *i*)` — 대화형 셸에서만.
4. `lsof -iTCP:<포트> -sTCP:LISTEN`으로 이미 듣고 있으면 건너뜁니다 — 첫 부팅 이후의 흔한 경우에는 node를 아예 띄우지 않습니다.

그다음 `{ cmux-iphone autostart >/dev/null 2>&1 & disown ; }`로 백그라운드에 던집니다. 주석이 강조하는 것은 **`( ... & )` detached subshell을 쓰지 않는다**는 점입니다. "cmux gates its control socket by audit session, and a process reparented to launchd loses socket access, so it must stay a child of this shell." 부모가 launchd(pid 1)로 바뀌는 순간 cmux 소켓이 문을 닫기 때문에, 같은 셸의 자식으로 남겨 두고 `disown`으로 작업 알림과 SIGHUP만 끊습니다.

- **watchdog 60초**: 셸 가드는 새 터미널이 열릴 때만 돕니다. 그래서 브리지가 자리를 비운 사이(예: macOS 메모리 압력이 밤새 배경 워크스페이스를 죽일 때)를 메우는 watchdog를 같은 가드가 하나 띄웁니다. `~/.config/cmux-iphone/watchdog.sh`는 60초마다 lsof로 포트를 확인하고 없으면 `autostart`를 부릅니다. pidfile로 단일 인스턴스이고, `ps -o ppid=`가 1(고아)이 되는 순간 스스로 종료해 다음 셸이 다시 띄우게 합니다.
- **자동시작 3종**: ① `~/.config/cmux-iphone/cmux-autolaunch.sh` — `/usr/bin/open -g -a cmux.app`을 6번·3초 간격으로 재시도(로그인 직후 LaunchServices가 자리 잡을 때까지). ② `~/Library/LaunchAgents/com.cmuxiphone.cmux-autolaunch.plist` — `RunAtLoad`, `ProcessType Interactive`. ③ 셸 rc 가드 블록. 셋 다 `autostart-install.js` 한 곳이 설치하고 `uninstall`이 같은 셋을 지웁니다.

### ⑤-3 단일 승자 잠금과 0.72초의 자가치유

- **`cmux-iphone autostart`(121줄)**: ① 이미 `/health`가 답하면 그 자리에서 끝(잠금도 안 잡음). ② `fs.openSync(lockFile, "wx")` — **원자적 O_EXCL** — 로 잠가, 부팅 때 동시에 뜬 여러 로그인 셸 가운데 한 명만 이깁니다. 60초 넘은 잠금은 회수하고, 회수 경쟁도 `open("wx")`가 진짜 관문입니다. ③ 잠금을 잡은 뒤 다시 `/health` 확인. ④ `removeBridgeWorkspace()`로 휴면 사본을 지우고 `ensureBridgeWorkspace(script, {force:true})`로 새 워크스페이스를 만듭니다. ⑤ 25초 안에 `/health`를 기다립니다(700ms 간격). 로그는 `autostart.log`에 남습니다.
- **setup도 같은 함정을 고쳤습니다**: 브리지가 안 살아 있을 때 `ensureBridgeWorkspace`가 휴면 창을 보고 "이미 있다"며 넘어가면 영영 죽어 있게 됩니다. 그래서 `bridgeUp()`이 거짓이면 지우고 강제로 다시 만듭니다. 그리고 `stablePath`가 `setup.js`에서 `lib/sys.js`로 옮겨졌습니다 — Homebrew가 버전별 Cellar 경로를 박아 두면 `brew upgrade` 때 경로가 사라지므로, `opt/cmux-iphone` 심링크로 바꿔 쓰는 함수입니다.
- **doctor 3행**: cmux 러너일 때만 **Reboot autolaunch**, **Reboot guard**, **Away self-heal**을 PASS/WARN으로 보여 줍니다. 커밋된 `native-surface.txt`의 예시는 14 PASS·0 WARN·0 FAIL — macOS darwin 25.2.0, Node v26.3.1, cmux RPC OK(워크스페이스 21개), `/health` OK(:7860), 페어링 기기 22대, 자동실행 LaunchAgent 로드, 셸 rc 가드 존재, Tailscale HTTPS 인증서 활성, Serve https 구성됨.
- **자가치유 기록**: `reboot-heal-transcript.txt`에는 브리지를 죽인 상태를 만들고(워크스페이스 1개 제거, health 빈 응답) `autostart`를 실행해 다시 살아나기까지가 남아 있습니다. 로그 시각은 01:23:13.824에 창을 만들고 **01:23:14.544에 `/health OK`** — 0.72초입니다. 그 뒤 7860만 듣고 7862는 비어 있습니다(이중 기동 없음 — split-brain 방지).

### ⑤-4 적대적 테스트가 찾은 멱등성 결함

`test/artifacts/adversarial-report.txt`(99줄)는 "2-RedTeamQA"가 쓴 적대적 리포트입니다. 13개 사례로 rc 편집 함수를 두드렸습니다 — BEGIN만 있고 END가 없는 파일, END가 BEGIN 앞에 있는 파일, 정규식·셸 메타문자가 든 rc, 이미 블록으로 끝나는 rc, 빈 줄 3개 이상이 든 rc, 그리고 "detached `( … autostart … & )` subshell 형태가 없어야 한다"는 부정 검사.

그 리포트가 **결함 하나**를 잡았습니다. `stripGuard`가 파일 전체에 `\n{3,}` 정규화를 걸어, 사용자 rc에 원래 있던 빈 줄 3개가 첫 적용에는 남고 두 번째 적용에 2개로 줄어드는 — `composeRc(composeRc(t)) === composeRc(t)`라는 멱등성 불변식 위반이었습니다. 고친 방법은 정규화 범위를 **블록을 떼어 낸 이음매에만** 적용하는 것(`before`의 끝 개행과 `after`의 앞 개행만 다듬고, 둘 사이에 빈 줄 하나). 리포트에는 수정 뒤 다섯 입력에 대한 재현 결과가 `PASS`로 붙어 있고, 테스트 파일에도 "preserves pre-existing 3+ blank-line runs and stays idempotent" 검사가 들어가 있습니다. 적대적 테스트가 잡은 결함을 같은 커밋 안에서 고치고 기록까지 남긴 셈입니다.

## 06 bind-retry 39줄 — 주소가 아직 없을 때 listen()이 던지는 EADDRNOTAVAIL

재부팅 직후에는 브리지가 바인딩하려는 주소(예: Tailscale IP)가 아직 올라오지 않았을 수 있습니다. 그러면 `listen()`이 **EADDRNOTAVAIL**로 던지고, 예전 코드는 거기서 죽었습니다. `lib/bind-retry.js` 39줄이 판단을 두 순수 함수로 빼서 시험 가능하게 만듭니다.

- `classifyBindError(err)` — `EADDRNOTAVAIL`은 **retry-address**(주소를 기다렸다 같은 후보 집합을 다시 시도), `EADDRINUSE`는 **next-port**(다음 후보 포트로), 나머지(`EACCES` 등)는 **fatal**(즉시 던짐).
- `nextBackoff(prevMs, baseMs, capMs)` — 처음엔 base, 이후 두 배, 상한에서 멈춤.
- `server.js`의 `bindWithRetry`는 예산 **120초**(`CMUX_IPHONE_BIND_TIMEOUT_MS`), 시작 간격 **1초**(`CMUX_IPHONE_BIND_RETRY_MS`), 상한 **5초**로 후보 포트(기본 7860~7869, 훅 포트 7861은 건너뜀)를 돕니다. 예산이 끝나면 마지막 오류를 그대로 던져 감독자가 다시 띄우게 합니다.
- 적대적 시험(`bind-retry.adversarial.test.mjs` 40줄)은 비객체 입력 `42`·문자열 `"EADDRINUSE"`(`.code`가 없으니 fatal)·`MAX_SAFE_INTEGER` 이전 지연의 상한 클램프·base가 cap보다 큰 경우의 클램프·정확히 cap인 고정점을 확인합니다. 전체 9검사가 `test-output.txt`에 통과로 찍혀 있습니다.

## 07 루프백 프록시 뒤의 레이트리밋 — net-identity 47줄

https를 Tailscale Serve가 받아 루프백으로 넘기면, 서버가 보는 모든 요청의 소켓 상대는 `127.0.0.1`입니다. 페어링 시도는 5분에 5회로 제한되는데(기존 업스트림 보안), **모든 기기가 한 버킷**으로 뭉치면 한 명의 남용자가 다른 사람의 페어링을 막을 수 있습니다. 리포트는 이걸 **F2**라고 부릅니다.

- `clientIdentity(remoteAddress, headers)` — 소켓이 루프백일 때만 `X-Forwarded-For`의 **첫 홉**을 신뢰해 `fwd:<IP>`를 키로 씁니다. 루프백이 아닌 소켓은 헤더를 무시하고 진짜 `remoteAddress`를 씁니다. 원격 클라이언트가 헤더를 위조해 레이트리밋을 피하거나 남의 버킷을 더럽히지 못하게(fail-closed) 한 것입니다. Serve가 헤더를 안 넣으면 루프백 하나의 공유 버킷으로 떨어집니다.
- `isSecureRequest(remoteAddress, headers)` — **루프백이고 `X-Forwarded-Proto: https`일 때만** 참. 평문 http로 직접 들어온 요청은 절대 참이 되지 않습니다. 이 함수가 Web Push 구독과 WebAuthn 등록의 412 게이트입니다.
- 시험 6개: 하위 버킷 독립, 첫 홉만, 비루프백은 XFF 무시, 헤더 없는 루프백은 공유 버킷, https만 루프백 Serve로 인정.

## 08 FaceID 잠금의 뼈대 — WebAuthn 검증 105줄, 그리고 꺼 둔 잠금

`lib/webauthn.js`(105줄)는 의존성 없이 WebAuthn을 검증하는 최소 구현입니다. 앱 잠금에 필요한 만큼만 담았습니다.

- **CBOR 부분 디코더**: WebAuthn이 쓰는 정수·음수·바이트열·문자열·배열·맵 다섯 형식만 읽습니다. COSE 키(EC2/P-256, alg ES256)를 JWK로 바꿉니다.
- **등록 검증**: `clientDataJSON`의 `type`이 `webauthn.create`인지, challenge가 맞는지, origin이 맞는지 확인하고, `attestationObject`에서 `authData`를 꺼내 `rpIdHash`(32바이트 SHA-256)·UP 플래그·UV 플래그·증명 자격증명 데이터를 봅니다. 증명(attestation) 체인은 검사하지 않습니다 — 이미 기기 토큰으로 인증된 채널 위에 **추가 요인**으로 얹는 것이라 "none" 증명을 받습니다.
- **어서션 검증**: 서명 대상은 `authenticatorData` + `SHA-256(clientDataJSON)`. `rpIdHash`·UP·UV를 확인하고 저장된 공개키로 서명을 검증합니다. challenge 재사용, 다른 origin, 다른 rpId, 서명 변조, UV 미충족을 모두 던집니다.
- **rpId는 전체 호스트**: `ts.net`은 공용 접미사 목록(PSL)에 있어 `ts.net` 같은 꼬리 rpId는 무효입니다. 그래서 rpId를 요청 Host 전체(또는 설정의 `serve.host`)로 못 박고, 시험에서 rpId를 `ts.net`으로 주면 `rpIdHash mismatch`로 거절하는지 확인합니다(F4).
- **자격증명 저장소**(`credential-store.js` 45줄): 기기마다 하나의 플랫폼 자격증명 — **공개키와 자격증명 id만** 저장하고 `webauthn-credentials.json`에 **0600**. 비밀값은 저장하지 않습니다. 기기를 철회하면 자격증명도 지웁니다.
- **서버 라우트 5개**: `GET /webauthn/state`, `POST /webauthn/register-challenge`·`register-verify`, `POST /webauthn/assert-challenge`·`assert-verify`. 등록 두 라우트는 https가 아니면 412. challenge는 기기별 2분, 잠금 해제 유효시간은 15분으로 코드에 있습니다. 웹 클라이언트의 잠금 화면은 iOS가 사용자 제스처를 유지하도록 **challenge를 미리 받아 두고** 탭 한 번에 `navigator.credentials.get`을 부릅니다.

**솔직하게 적을 것**: 이 커밋이 적은 대로 WebAuthn은 **뼈대(scaffold)**이고, 서버의 잠금 판정은 커밋 시점부터 **꺼져 있습니다**. `server.js`의 `isLocked()`는 `return false; // FaceID app-lock removed — sensitive reads are never gated` 한 줄입니다. 검증·저장·라우트·화면은 다 있지만, 기기 토큰만 있으면 화면은 잠기지 않습니다(웹 클라이언트는 423 응답을 받을 때만 잠금 화면을 띄웁니다). "만들어 두었지만 켜지 않았다"를 이 글은 "켜졌다"고 쓰지 않습니다.

## 09 cmux 화면을 더 읽게 — replay·슬래시 메뉴·6초 작업 감시

`cmux.js`(222/−21)와 `server.js`의 라우트 6개, `webclient.html` 454줄이 이어 붙인 부분입니다.

- **화면 replay 리치 읽기**: `readTerminalRich(id)`가 cmux RPC `mobile.terminal.replay`의 `render_grid`를 읽어, 스팬(글자·스타일 id)을 행별로 묶고 스타일 표에서 배경·전경을 찾아 색을 붙입니다. 스크롤백과 현재 행을 합쳐 **마지막 140줄**을 돌려줍니다(`GET /cmux/screen-rich`).
- **슬래시 명령**: `runSlashCommand(terminalId, slash)`는 터미널에 문자를 키 하나씩 보내고(백스페이스·엔터·이스케이프 포함), `listMenuItems(id, seed)`는 메뉴의 `❯` 강조 행을 읽어 명령 목록을 만듭니다. 웹 클라이언트의 슬래시 시트가 이걸로 목록을 띄웁니다(`GET /cmux/commands`).
- **작업 감시**: `workingTerminals(ids)`가 "esc to interrupt"·"Working…" 같은 표시로 작업 중인 터미널을 가리고, `taskSummary(id)`가 UI 문장(프롬프트·상태줄)을 걸러 요약을 만듭니다. 서버는 **6초마다** `startCmuxWorkWatch`를 돌려 작업 집합이 줄면 `✓ 작업 완료` 푸시를 보냅니다(`GET /cmux/working`, `POST /cmux/new-workspace`도 새로 생김).
- **라우트 수**: 라우터 표가 **20개에서 41개**로 늘었습니다(+21) — 매니페스트·아이콘·`sw.js` 6, push 5, webauthn 5, cmux 4, 그리고 기존 라우트 1개의 교체.
- **Xcode 4파일**: `project.pbxproj`·두 스킴·`project.yml`이 2026년 8월 Xcode에 맞게 소폭 갱신됐습니다(합계 +18/−26줄).

## 10 시험 60개와 적대적 리포트 — 결과가 커밋 안에 같이 들어 있다

- **시험 실행 명령**: `npm test` → `node --test test/unit/*.test.mjs`. 시험 파일은 3개 217줄에서 **10개 764줄**로 늘었고, 새 7파일이 **547줄**(autostart-install 154 · webauthn 119 · vapid 92 · push-store 69 · net-identity 43 · bind-retry 적대적 40 · bind-retry 30)입니다.
- **커밋된 결과**(`test/artifacts/test-output.txt`): `tests 60 · pass 60 · fail 0 · cancelled 0 · skipped 0 · duration_ms 398.52`. 결과 파일의 검사 이름으로 갈라 보면 **새 파일이 46개** — autostart-install 14, bind-retry 9, webauthn 7, push-store 6, net-identity 6, vapid 4 — 이고, **기존 3파일이 14개** — devices 6, codex-approval-select 6, hook-scope 2 — 입니다. 46 + 14 = 60.
- **산출물 5개 225줄**: `test-output.txt` 68 · `adversarial-report.txt` 99 · `native-surface.txt` 24 · `reboot-heal-transcript.txt` 23 · `cli-replay.json` 11. 결과를 커밋 안에 같이 넣으면 나중에 "그때 뭐가 통과했는지"를 저장소만으로 확인할 수 있습니다. 대신 이 산출물에 남은 값은 아래 12절에서 따로 다룹니다.
- **CI 2회, 둘 다 success**:
  - `30979756583` — `463cae8` 푸시, 2026-08-05 14:57:59 KST 시작. `bridge (node unit tests)` 14:58:04→14:58:12(8초), `app (xcode build)` 14:58:03→14:59:27(84초).
  - `30979960050` — `81ccb48` 푸시, 15:01:33 KST 시작. `bridge` 15:01:36→15:01:47(11초), `app` 15:01:36→15:02:30(54초).
  - 워크플로(`ci.yml`)는 `bridge`에서 `npm ci`·`npm test`·`node scripts/sync-version.mjs --check`(버전 일치 검사)를, `app`에서 `xcodegen generate` 뒤 `xcodebuild … CODE_SIGNING_ALLOWED=NO CODE_SIGNING_REQUIRED=NO build`(iOS Simulator)를 돌립니다. `test:integration`은 실제 cmux와 토큰이 필요해 CI에서 **일부러 빼 두었습니다**(워크플로 주석). Actions 로그는 2026-12-26 기준 만료(HTTP 410)되어 **결론과 시각만** 확인했습니다.
- **적대적 리포트의 위상**: 이 파일은 시험 실행 결과가 아니라 별도 에이전트("2-RedTeamQA")가 소스 수정 없이 두드려 적은 기록이고, 그 안에 "PRIOR DEFECT (now FIXED)"로 결함 1건과 재검증이 적혀 있습니다. 제가 다시 돌려 확인한 것이 아님을 분명히 해 둡니다.

## 11 이 커밋이 하지 않은 것 — 0.1.1 그대로, 릴리스·체인지로그·README

- **버전을 올리지 않았습니다**. `VERSION`·`package.json` 모두 0.1.1, 태그는 `v0.1.1`(88c3a27)에서 멈춰 있고 GitHub Release는 0개입니다. 이 커밋의 기능은 2026-08-05부터 `main`에 있지만 **공개 릴리스로 나가지 않았습니다**.
- **체인지로그가 그대로입니다**. `CHANGELOG.md`의 마지막 항목은 `[0.1.0] - Unreleased`이고, Web Push·자동시작·바인드 재시도·WebAuthn은 한 줄도 적히지 않았습니다.
- **README도 일부만**. `463cae8`의 README 변경은 `+11줄` — "Survives reboot" 문단과 문제 해결 한 줄뿐입니다. Web Push 설정법(Tailscale HTTPS·Serve), FaceID 잠금 상태, 새 CLI `pair --set`은 README에 없습니다.
- **잠금은 꺼져 있습니다** — 8절에서 본 `isLocked()`의 `return false`. WebAuthn 등록·해제 화면과 검증 코드는 있지만, 서버는 화면 읽기를 잠그지 않습니다.
- **통합 시험은 안 돌았습니다**. `test:integration`은 CI에서 빠져 있고, 이 환경에는 Node가 없어 단위 시험도 다시 돌리지 못했습니다.
- **아이폰 실기기 확인 기록은 이 커밋에 없습니다**. 커밋된 `native-surface.txt`는 Mac 쪽 `doctor` 출력이고, 실제 폰에서 알림이 떴는지·FaceID가 동작했는지는 산출물에 없습니다.
- **포크가 아닌데 크레딧은 그대로**: 저장소는 비포크(re-home)이지만 `LICENSE`는 "Cmux iPhone contributors and shobhit99 (original claude-watch author)", `NOTICE.md`는 "fork of claude-watch by shobhit99 … MIT"를 유지합니다. 원작자 표시를 지우지 않고 소유권만 옮긴 것은 의도적인 선 긋기로 읽힙니다.

## 12 보안 점검 — 0600과 .gitignore, 그리고 산출물에 남은 것

- **`.gjc/` 제외(3줄)**: `.gitignore` 끝에 "# gjc coding-agent local session state (plans/state/token-logs) — never commit"과 `.gjc/`가 붙었습니다. 코딩 에이전트의 세션 상태·토큰 로그가 공개 저장소로 새지 않게 하는 방어선입니다. 기존 `.gitignore`에는 `**/session-token`·`**/hook-secret`·`**/cmux-password`·`*.p12`·`.env`가 이미 있었습니다.
- **새로 생긴 비밀 파일 3개, 모두 0600**: `vapid-keys.json`(VAPID 개인키), `push-subscriptions.json`(기기 구독), `webauthn-credentials.json`(공개키만). 전부 저장소 밖 데이터 디렉터리에 쓰고 권한 0600으로 저장합니다.
- **게이트 3겹**: Push 구독·WebAuthn 등록은 https(Serve 경유)만(412), 기존 Bearer 토큰 인증은 그대로, 기기를 철회하면 푸시 구독과 WebAuthn 자격증명이 연쇄 삭제.
- **이 글과 diff의 점검**: `463cae8`의 추가 줄에서 찾은 이메일 모양 문자열은 시험용 `admin@example.com` 2건과 VAPID 기본 주체 `mailto:cmux-iphone@cmux.app` 1건뿐입니다. API 키·토큰·비밀번호 값, 개인 이메일·전화번호는 넣지 않았습니다. 이 글에도 개인 연락처는 저자 공개 주소 외에 싣지 않았습니다.
- **발견한 결함 — 시험 산출물에 실기기 정보가 남아 있습니다**: 커밋된 `test/artifacts/native-surface.txt`와 `reboot-heal-transcript.txt`, 그리고 `webauthn.test.mjs`·`net-identity.test.mjs`에 작성자 맥의 홈 디렉터리 사용자 이름 경로, tailnet MagicDNS 호스트 이름, Tailscale IP가 그대로 들어 있습니다. 2026-08-05부터 공개 저장소에 있던 값이고, 이 글에는 옮기지 않았습니다. 공개 전에 지웠어야 할 값이라 한계로 적습니다.
- **비포크의 흔적**: `.github/ISSUE_TEMPLATE/config.yml`의 보안 신고 링크는 `81ccb48`에서 skyman200 저장소로 바뀌었지만, `SECURITY.md` 문구는 여전히 "maintainer listed in the repo profile"입니다.

## 13 이 연재 안에서 — 49편·48편·47편과 나란히

| 편 | 날짜 | 저장소 | 규모 | 시험·CI |
| --- | --- | --- | --- | --- |
| 47편 `ctl-learning-ops` | 2026-12-23 | `skyman200/ctl-learning` (비공개) | 41일·12커밋·11,732줄 | 학교 Spark 두 대 |
| 48편 `qna-toast-windows-test` | 2026-12-24 | `skyman200/qna-toast-windows-test` (비공개) | 6커밋·22파일·1,111줄(1시간 18분) | GitHub 러너 7회 · 최종 49검사 × 2 OS |
| 49편 `centernote-ops` | 2026-12-25 | `skyman200/centernote` (비공개) | 213커밋·32 PR·1,883파일(13일 8시간) | AI 연결 Windows CI 2회 · 단위 시험 1,578 |
| **50편 `cmux-iphone`** | **2026-12-26** | `skyman200/cmux-iphone` (**공개**·비포크·MIT) | **99커밋 중 내 2커밋 · 43파일 +3,096/−113 · 1시간 3분** | **CI 2회 모두 성공 · 단위 시험 60(60/60)** |

- **49편과 50편**: 49편은 비공개 저장소 `centernote`의 13일 운영기(213커밋, 내 커밋이 대부분)였고, 50편은 공개 저장소 `cmux-iphone`의 132일 중 내 커밋 2개입니다. 같은 기준 — "실측 숫자, 해시, 파일 경로, 안 한 것은 안 했다고" — 을 그대로 적용했습니다.
- **48편과 50편**: 48편은 하루 1시간 18분에 커밋 6개(내 것), 50편은 132일 중 커밋 2개(내 것). 48편의 CI 7회 중 3번 실패와 50편의 CI 2회 모두 성공이 대비됩니다.
- **47편과 50편**: 47편은 무료 DB가 300명에서 멈춘 것을 학교 서버 두 대로 옮긴 이야기, 50편은 오픈소스 브리지가 재부팅 뒤 잠드는 것을 셸 rc 가드로 깨운 이야기입니다. 둘 다 "인프라가 조용히 죽는 자리"를 다룹니다.
- **시리즈 허브**: 1~50편 전체 목차는 [바이브 코딩 실전기](https://skyman200.github.io/vibe-coding/)에 있습니다.

## 14 정리 — 50편이 남기는 일곱 줄

1. **숫자로 선을 긋는다.** "99커밋 중 내 것은 2개"라고 첫 문단에 쓰면, 그 뒤의 43파일·+3,096줄은 원작을 뺏는 이야기가 아니라 **얹은 이야기**가 됩니다. 커밋 메시지("Consolidate local work done after v0.1.1 that was never committed")와 `NOTICE.md`가 같은 선을 가리킵니다.
2. **의존성을 0으로 둔 대가는 정답지다.** VAPID와 RFC 8291을 직접 쓰고, RFC 부록 A의 알려진 답 벡터를 시험에 걸었습니다. 라이브러리를 안 늘리려면 공식 시험 벡터 하나가 병합 관문이 되어야 합니다.
3. **"복원됐다"와 "살아 있다"는 다르다.** cmux는 창을 되살렸지만 셸은 안 돌았습니다(dormant). 재부팅 생존은 "무엇이 언제 다시 실행되는가"를 실제로 확인하지 않으면 믿을 수 없고, 그래서 가드는 휴면 창이 아니라 **보이는 셸의 rc**에 걸었습니다.
4. **detached subshell은 권한을 잃는다.** cmux는 감사 세션으로 소켓을 막습니다. 프로세스를 launchd 밑으로 보내는 순간 문이 닫히므로, `( … & )`가 아니라 `{ … & disown ; }` — 같은 셸의 자식으로 남겨야 합니다.
5. **적대적 테스트는 커밋 안에서 결함을 잡는다.** 빈 줄 3개가 두 번째 적용에서 2개가 되는 멱등성 위반은 일반 시험이 놓치기 쉬운 자리였고, 리포트와 수정·재검증이 같은 커밋에 남았습니다.
6. **프록시 뒤에서는 "누가"가 사라진다.** 루프백 프록시는 모든 요청을 `127.0.0.1`로 만듭니다. 레이트리밋 키를 소켓이 아니라 **신뢰하는 프록시일 때만** 헤더의 첫 홉으로 바꾸고, 그 판단을 순수 함수 47줄로 빼서 시험했습니다.
7. **만들었는데 꺼 둔 것은 꺼 뒀다고 쓴다.** WebAuthn 검증과 화면은 들어왔지만 `isLocked()`는 `return false`입니다. 버전도 0.1.1 그대로, 체인지로그도 그대로, 릴리스도 없습니다. 50편이 49편에서 이어받은 규칙은 하나입니다 — **확인하지 않은 것은 확인하지 않았다고 적는다.**
