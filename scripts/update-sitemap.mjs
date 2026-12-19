// sitemap.xml의 lastmod를 "그 URL의 파일이 실제로 마지막 커밋된 날짜"로 맞춘다.
//
// 이전 버전은 실행일(오늘)을 모든 <lastmod>에 일괄로 덮어썼다. 매주 월요일
// 모든 URL이 같은 날짜가 되면 검색엔진은 lastmod 신호를 신뢰하지 않는다.
// 그래서 지금은 URL → 파일 경로를 매핑해 `git log -1 --format=%cs -- <file>`로
// 그 파일을 마지막으로 바꾼 커밋 날짜(KST 작성일)만 반영한다.
// - 다른 저장소에서 배포하는 URL(/profcook/, /aid-lab/, /master/ 등)은 이 저장소에
//   파일이 없으므로 손대지 않고 기존 lastmod를 그대로 둔다.
// - 바뀐 것이 없으면 파일을 쓰지 않는다(워크플로 커밋도 발생하지 않는다).
//
// 사용법: node scripts/update-sitemap.mjs [--dry-run]

import { readFileSync, writeFileSync, existsSync } from 'node:fs'
import { execFileSync } from 'node:child_process'
import { fileURLToPath } from 'node:url'
import { dirname, resolve, relative } from 'node:path'

const __dirname = dirname(fileURLToPath(import.meta.url))
const root = resolve(__dirname, '..')
const smPath = resolve(root, 'sitemap.xml')
const SITE = 'https://skyman200.github.io/'
const dryRun = process.argv.includes('--dry-run')

// sitemap에서 제외할 URL.
// - /profcook/ : 별도 저장소(skyman200/profcook)가 자체 sitemap으로 최신 lastmod와 함께 제출한다(중복·상충 방지).
// - /apply/    : `noindex, follow` 신청서 페이지 — sitemap에 있으면 "noindex 제출 URL"이 된다.
// - /master/   : 별도 저장소(skyman200/master)의 빈 보드(본문 190자, h1·canonical·JSON-LD 없음) — 색인 후보에서 제외.
// 이 스크립트는 URL을 새로 만들지 않지만, 실수로 다시 들어온 블록도 매 실행마다 걷어낸다.
const EXCLUDED = new Set([
  'https://skyman200.github.io/profcook/',
  'https://skyman200.github.io/apply/',
  'https://skyman200.github.io/master/',
])

// actions/checkout 기본값(fetch-depth: 1) 같은 얕은 클론에서는 `git log -1`이 모든 파일을
// 클론 시점 커밋 하나로 계산해 전체 lastmod를 실행일로 덮어쓴다. 얕은 클론이면 전체 히스토리를
// 가져와 보정하고, 그래도 얕다면 lastmod를 건드리지 않고 끝낸다.
function ensureFullHistory() {
  try {
    const isShallow = () =>
      execFileSync('git', ['rev-parse', '--is-shallow-repository'], { cwd: root, encoding: 'utf8' }).trim() === 'true'
    if (!isShallow()) return true
    execFileSync('git', ['fetch', '--unshallow', '--quiet'], { cwd: root, stdio: ['ignore', 'ignore', 'pipe'] })
    return !isShallow()
  } catch {
    return false
  }
}

if (!ensureFullHistory()) {
  console.warn('[sitemap] 얕은 클론이라 전체 히스토리를 가져오지 못했습니다 — lastmod를 덮어쓰지 않고 종료합니다. (checkout fetch-depth: 0 필요)')
  process.exit(0)
}

/** URL → 이 저장소 안의 파일 경로 (없으면 null) */
function locToFile(loc) {
  if (!loc.startsWith(SITE)) return null
  const rel = loc.slice(SITE.length).split('?')[0].split('#')[0]
  const file = rel === '' || rel.endsWith('/') ? `${rel}index.html` : rel
  const abs = resolve(root, file)
  return existsSync(abs) ? abs : null
}

/** 그 파일을 마지막으로 바꾼 커밋의 작성일(YYYY-MM-DD). 없으면 null */
function gitDate(abs) {
  try {
    const out = execFileSync('git', ['log', '-1', '--format=%cs', '--', relative(root, abs)], {
      cwd: root,
      encoding: 'utf8',
      stdio: ['ignore', 'pipe', 'ignore'],
    }).trim()
    return /^\d{4}-\d{2}-\d{2}$/.test(out) ? out : null
  } catch {
    return null
  }
}

let xml = readFileSync(smPath, 'utf8')
const urlRe = /<url>[\s\S]*?<\/url>/g
let urls = 0
let changed = 0
let removed = 0
const notes = []

xml = xml.replace(urlRe, (block) => {
  urls += 1
  const loc = (block.match(/<loc>([^<]+)<\/loc>/) || [])[1]
  if (!loc) return block
  if (EXCLUDED.has(loc)) {
    notes.push(`${loc}  제외(sitemap에서 삭제)`)
    removed += 1
    return ''
  }
  const file = locToFile(loc)
  if (!file) return block // 다른 저장소에서 배포하는 URL — 그대로 둔다

  const dated = gitDate(file)
  if (!dated) return block
  if (!block.includes('<lastmod>')) return block

  const current = (block.match(/<lastmod>([^<]+)<\/lastmod>/) || [])[1]
  if (current === dated) return block

  notes.push(`${loc}  ${current ?? '(없음)'} → ${dated}`)
  changed += 1
  return block.replace(/<lastmod>[^<]*<\/lastmod>/, `<lastmod>${dated}</lastmod>`)
})

if ((changed > 0 || removed > 0) && !dryRun) {
  if (removed > 0) {
    // 제외한 블록이 남긴 빈 줄 정리
    xml = xml.replace(/\n[ \t]*\n(?=[ \t]*<url>)/g, '\n').replace(/\n[ \t]*\n(?=[ \t]*<\/urlset>)/g, '\n')
  }
  writeFileSync(smPath, xml)
}

console.log(`[sitemap] 검사 ${urls}개 URL · 갱신 ${changed}개 · 제외 ${removed}개${dryRun ? ' (dry-run, 저장 안 함)' : ''}`)
for (const n of notes) console.log(`  - ${n}`)
if (changed === 0 && removed === 0) console.log('[sitemap] 실제 변경 없음 — lastmod를 건드리지 않았습니다.')
