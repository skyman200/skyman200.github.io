#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""HTML → Markdown 정적 버전 생성기.

AI 에이전트·크롤러가 같은 URL 규칙(`.../index.md`)으로 읽을 수 있도록
핵심 페이지와 《바이브 코딩 실전기》 전편의 Markdown 파일을 만든다.
변환은 페이지의 실제 본문(HTML)에서만 하고, 없는 사실을 더하지 않는다.

사용:
    python3 scripts/md_build.py            # .md 생성 + <head> alternate 링크 삽입
    python3 scripts/md_build.py --md-only  # .md 만 생성
    python3 scripts/md_build.py --links-only
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys
from urllib.parse import urljoin

from bs4 import BeautifulSoup, NavigableString, Tag

SITE = "https://skyman200.github.io"
AUTHOR = "김강훈 (동의과학대학교 교수 · DIT AI 허브센터 팀장)"
GENERATED = "2026-12-08"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

BLOCK_TAGS = {
    "p", "h1", "h2", "h3", "h4", "h5", "h6", "ul", "ol", "table", "blockquote",
    "pre", "figure", "hr", "div", "section", "article", "header", "nav", "dl",
    "form", "details", "aside", "main", "address", "footer", "figcaption",
}
SKIP_INLINE = {
    "script", "style", "noscript", "svg", "button", "input", "select", "textarea",
    "label", "option", "source", "track", "template",
}

WS_RE = re.compile(r"[ \t\r\n\u00a0\u200b]+")


def norm(s: str) -> str:
    return WS_RE.sub(" ", s)


def classes(el) -> set:
    return set(el.get("class") or [])


def absu(href: str, ctx: dict) -> str:
    if not href:
        return ""
    href = href.strip()
    if href.startswith(("http://", "https://", "mailto:", "tel:", "#")):
        return href
    return urljoin(ctx["base"], href)


# --------------------------------------------------------------------------- inline

def inline_node(node, ctx: dict) -> str:
    if isinstance(node, NavigableString):
        return norm(str(node))
    if not isinstance(node, Tag):
        return ""
    name = node.name
    if name in ("script", "style", "noscript", "svg", "template"):
        return ""
    if name == "br":
        return " " if ctx.get("heading") else "\n"
    if name == "img":
        src = absu(node.get("src", ""), ctx)
        alt = re.sub(r"\s+", " ", node.get("alt") or "").strip()
        return f"![{alt}]({src})" if src else ""
    if name in ("input", "select", "textarea", "button", "label", "option"):
        return ""

    cls = classes(node)
    inner = inline_children(node, ctx)

    if name in ("strong", "b"):
        t = inner.strip()
        if not t:
            return ""
        if ctx.get("record"):
            return f"**{t}** "
        return f"**{t}**"
    if name in ("em", "i", "cite", "dfn"):
        t = inner.strip()
        return f"*{t}*" if t else ""
    if name == "code":
        t = inner.strip()
        return f"`{t}`" if t else ""
    if name in ("del", "s", "strike"):
        t = inner.strip()
        return f"~~{t}~~" if t else ""
    if name == "a":
        href = node.get("href")
        t = inner.strip()
        if not t:
            return ""
        if not href:
            return t
        return f"[{t}]({absu(href, ctx)})"
    if "when" in cls:
        t = inner.strip()
        return f"**{t}** —" if t else ""
    if "press" in cls:
        t = inner.strip()
        return f" · {t}" if t else ""
    if "tag" in cls:
        t = inner.strip()
        if not t:
            return ""
        return f"({t})" if ctx.get("heading") else f"**{t}**"
    return inner


def inline_children(node, ctx: dict) -> str:
    parts: list[str] = []
    prev_was_tag = False
    for ch in node.children:
        if isinstance(ch, Tag) and ch.name in SKIP_INLINE:
            continue
        s = inline_node(ch, ctx)
        if not s:
            continue
        if parts and prev_was_tag and isinstance(ch, Tag):
            if not parts[-1].endswith((" ", "\n")) and not s.startswith((" ", "\n")):
                parts.append(" ")
        parts.append(s)
        prev_was_tag = isinstance(ch, Tag)
        if isinstance(ch, Tag) and s.strip() in ("/", "·", "|", "›", "»", ":"):
            parts.append(" ")
    return "".join(parts)


def heading_text(el, ctx: dict) -> str:
    hctx = dict(ctx)
    hctx["heading"] = True
    parts: list[str] = []
    for ch in el.children:
        s = inline_node(ch, hctx)
        if not s:
            continue
        if isinstance(ch, Tag) and s.strip():
            if parts and not parts[-1].endswith(" "):
                parts.append(" ")
            parts.append(s)
            parts.append(" ")
        else:
            parts.append(s)
    return norm("".join(parts)).strip()


# --------------------------------------------------------------------------- blocks

def convert_children(el, ctx: dict) -> list[str]:
    out: list[str] = []
    buf = ""
    prev_tag = False

    def flush():
        nonlocal buf, prev_tag
        t = buf.strip()
        if t:
            out.append(t)
        buf = ""
        prev_tag = False

    for ch in el.children:
        if isinstance(ch, NavigableString):
            if not str(ch).strip() and not buf:
                continue
            buf += norm(str(ch))
            prev_tag = False
            continue
        if not isinstance(ch, Tag):
            continue
        if ch.name in SKIP_INLINE:
            continue
        if ch.name == "a" and "kit-cta" in classes(ch):
            flush()
            out.extend(kit_cta_md(ch, ctx))
            continue
        if ch.name in BLOCK_TAGS:
            flush()
            out.extend(convert_block(ch, ctx))
            prev_tag = False
        else:
            s = inline_node(ch, ctx)
            if buf and prev_tag and s and not buf.endswith((" ", "\n")) and not s.startswith((" ", "\n")):
                buf += " "
            buf += s
            prev_tag = True
    flush()
    return [b for b in out if b and b.strip()]


def fence(el, lang: str = "") -> str:
    code = el.find("code")
    target = code if code is not None else el
    text = target.get_text()
    if not lang:
        cls = classes(code) if code is not None else set()
        for c in cls:
            if c.startswith("language-"):
                lang = c[len("language-"):]
                break
        if not lang:
            for c in classes(el):
                if c.startswith("language-"):
                    lang = c[len("language-"):]
                    break
    text = text.strip("\n")
    return f"```{lang}\n{text}\n```"


def quote(blocks: list[str]) -> str:
    lines: list[str] = []
    for b in blocks:
        for line in b.split("\n"):
            lines.append("> " + line if line else ">")
        lines.append(">")
    while lines and lines[-1] == ">":
        lines.pop()
    return "\n".join(lines)


def cell_md(cell, ctx: dict) -> str:
    t = inline_children(cell, ctx)
    t = t.replace("\n", " ")
    t = norm(t).strip()
    return t.replace("|", "\\|")


def kit_cta_md(a, ctx: dict) -> list[str]:
    href = absu(a.get("href", ""), ctx)
    parts: list[str] = []
    for sp in a.find_all("span", recursive=False):
        c = classes(sp)
        t = norm(inline_children(sp, ctx)).strip()
        if not t:
            continue
        if "k" in c:
            parts.append(f"**{t}**")
        elif "go" in c:
            parts.append(f"[{t}]({href})" if href else t)
        else:
            parts.append(t)
    return ["\n\n".join(parts)] if parts else []


def table_md(el, ctx: dict) -> list[str]:
    header: list[str] = []
    body: list[list[str]] = []
    for tr in el.find_all("tr"):
        cells = tr.find_all(["th", "td"], recursive=False)
        if not cells:
            continue
        vals = [cell_md(c, ctx) for c in cells]
        if not header and any(c.name == "th" for c in cells):
            header = vals
        else:
            body.append(vals)
    if not header:
        if not body:
            return []
        header = ["" for _ in body[0]]
    width = len(header)
    out: list[str] = []
    cap = el.find("caption")
    if cap is not None:
        capt = norm(cap.get_text(" ")).strip()
        if capt:
            out.append(f"*{capt}*")
    tail: list[str] = []
    tail.append("| " + " | ".join(header) + " |")
    tail.append("| " + " | ".join(["---"] * width) + " |")
    for row in body:
        if len(row) < width:
            row = row + [""] * (width - len(row))
        else:
            row = row[:width]
        tail.append("| " + " | ".join(row) + " |")
    out.append("\n".join(tail))
    return ["\n\n".join(out)]


def li_blocks(li, ctx: dict) -> list[str]:
    kids = [
        c for c in li.children
        if (isinstance(c, Tag) and c.name not in SKIP_INLINE)
        or (isinstance(c, NavigableString) and str(c).strip())
    ]
    if kids and isinstance(kids[0], Tag) and kids[0].name in ("b", "strong", "span", "em", "i", "code"):
        raw = inline_node(kids[0], ctx)
        label = raw.strip()
        rest_html = "".join(str(c) for c in kids[1:])
        rest = convert_children(BeautifulSoup(rest_html, "html.parser"), ctx) if rest_html.strip() else []
        sep = "" if (label and raw != label and raw.endswith(" ")) else " "
        if rest:
            rest[0] = (label + sep + rest[0]) if label else rest[0]
            return rest
        return [label] if label else []
    return convert_children(li, ctx)


def list_md(el, ctx: dict, ordered: bool) -> str:
    items: list[str] = []
    lctx = dict(ctx)
    lctx["record"] = "record" in classes(el)
    n = 0
    for li in el.find_all("li", recursive=False):
        n += 1
        blocks = li_blocks(li, lctx)
        if not blocks:
            continue
        marker = f"{n}. " if ordered else "- "
        pad = " " * len(marker)
        lines = blocks[0].split("\n")
        text = marker + lines[0]
        for line in lines[1:]:
            text += "\n" + pad + line
        for b in blocks[1:]:
            for line in b.split("\n"):
                text += "\n" + pad + line
        items.append(text)
    return "\n".join(items)


def dl_md(el, ctx: dict) -> list[str]:
    out: list[str] = []
    for dt in el.find_all("dt"):
        label = norm(inline_children(dt, ctx)).strip()
        dd = dt.find_next_sibling("dd")
        if dd is None:
            dd = dt.find_next("dd")
        body = " ".join(convert_children(dd, ctx)).strip() if dd is not None else ""
        body = re.sub(r"\s+", " ", body)
        if label and body:
            out.append(f"- **{label}** — {body}")
        elif label:
            out.append(f"- **{label}**")
    return ["\n".join(out)] if out else []


def figcaption_md(el, ctx: dict) -> list[str]:
    spans = [c for c in el.children if isinstance(c, Tag) and c.name == "span"]
    if spans:
        out: list[str] = []
        for sp in spans:
            cls = classes(sp)
            t = norm(inline_children(sp, ctx)).strip()
            if not t:
                continue
            if "k" in cls or "kicker" in cls or "film__kicker" in cls:
                out.append(f"*{t}*")
            elif "t" in cls or "title" in cls or "film__title" in cls:
                out.append(f"**{t}**")
            else:
                out.append(t)
        return out
    out = convert_children(el, ctx)
    return out


def video_md(el, ctx: dict) -> str:
    label = re.sub(r"\s+", " ", el.get("aria-label") or "영상").strip()
    src = ""
    source = el.find("source")
    if source is not None and source.get("src"):
        src = absu(source.get("src"), ctx)
    elif el.get("src"):
        src = absu(el.get("src"), ctx)
    poster = absu(el.get("poster", ""), ctx) if el.get("poster") else ""
    bits = [f"▶ 영상 — {label}"]
    if src:
        bits.append(f"[MP4]({src})")
    if poster:
        bits.append(f"[포스터 이미지]({poster})")
    return " · ".join(bits)


def figure_md(el, ctx: dict) -> list[str]:
    out: list[str] = []
    for ch in el.children:
        if not isinstance(ch, Tag):
            continue
        if ch.name == "img":
            out.append(inline_node(ch, ctx))
        elif ch.name == "video":
            out.append(video_md(ch, ctx))
        elif ch.name == "figcaption":
            out.extend(figcaption_md(ch, ctx))
        elif ch.name in ("picture", "a"):
            out.extend(convert_children(ch, ctx))
        elif ch.name == "pre":
            out.append(fence(ch))
        elif ch.name == "p":
            out.extend(convert_block(ch, ctx))
        elif ch.name in ("div", "span"):
            out.extend(b for b in convert_children(ch, ctx) if b.strip())
    return [b for b in out if b and b.strip()]


def revsim_md(el, ctx: dict) -> list[str]:
    out: list[str] = []
    lanes: dict[str, str] = {}
    for lane in el.select(".revsim__lane"):
        key = lane.get("data-lane") or ""
        title = lane.select_one(".revsim__lane-title")
        lanes[key] = norm(title.get_text(" ")).strip() if title is not None else key
    for p in el.select(".revsim__kicker, .revsim__lead"):
        t = norm(p.get_text(" ")).strip()
        if t:
            out.append(t)
    chips = el.select(".revsim__chip")
    if chips:
        rows = ["| 업무 예시 | 분류 | 판단 이유 |", "| --- | --- | --- |"]
        for chip in chips:
            task = norm(chip.get_text(" ")).strip().replace("|", "\\|")
            zone = lanes.get(chip.get("data-zone") or "", chip.get("data-zone") or "")
            zone = zone.replace("|", "\\|")
            why = norm(chip.get("data-why") or "").strip().replace("|", "\\|")
            rows.append(f"| {task} | {zone} | {why} |")
        out.append("\n".join(rows))
    return out


def form_md(el, ctx: dict) -> list[str]:
    out: list[str] = []
    labels: list[str] = []
    for lb in el.select("label.funnel__label"):
        t = norm(lb.get_text(" ")).replace("*", "").strip()
        if t and "website" not in t:
            labels.append(t)
    if labels:
        out.append("*입력 항목 — " + " · ".join(labels) + "*")
    for sel in el.find_all("select"):
        field = sel.find_parent(class_="funnel__field")
        name = ""
        if field is not None:
            lb = field.find("label")
            if lb is not None:
                name = norm(lb.get_text(" ")).replace("*", "").strip()
        opts = [norm(o.get_text(" ")).strip() for o in sel.find_all("option")]
        opts = [o for o in opts if o and not o.startswith("선택해")]
        if opts:
            out.append("*" + (name + " 선택지 — " if name else "선택지 — ") + " · ".join(opts) + "*")
    for p in el.find_all("p"):
        cls = classes(p)
        if "funnel__note" in cls or "funnel__help" in cls:
            t = norm(inline_children(p, ctx)).strip()
            if t:
                out.append(f"*{t}*")
    for sp in el.select(".funnel__check span"):
        t = norm(sp.get_text(" ")).strip()
        if t:
            out.append(f"*동의 문구: {t}*")
    return out


def convert_block(el, ctx: dict) -> list[str]:
    name = el.name
    cls = classes(el)

    if name in ("script", "style", "noscript", "svg", "footer", "template"):
        return []
    if el.get("aria-hidden") == "true":
        return []

    if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
        t = heading_text(el, ctx)
        return [(("#" * int(name[1])) + " " + t) if t else ""]
    if name == "p":
        t = inline_children(el, ctx).strip()
        t = re.sub(r"[ \t]{2,}", " ", t)
        if not t:
            return []
        if re.search(r"\n\s*•", t):
            lines = [re.sub(r"^\s*•\s*", "", l).strip() for l in t.split("\n") if l.strip()]
            return ["\n".join("- " + l for l in lines)]
        return [t.replace("\n", " ")]
    if name == "hr":
        return ["---"]
    if name == "pre":
        return [fence(el)]
    if name == "blockquote":
        cites = [c for c in el.find_all("cite", recursive=False)]
        cite_txt = ""
        for c in cites:
            t = norm(c.get_text(" ")).strip()
            if t:
                cite_txt = t
            c.decompose()
        inner = [b for b in convert_children(el, ctx) if b.strip()]
        if not inner:
            return []
        q = quote(inner)
        if cite_txt:
            q += "\n>\n> — *" + cite_txt + "*"
        return [q]
    if name in ("ul", "ol"):
        t = list_md(el, ctx, ordered=(name == "ol"))
        return [t] if t else []
    if name == "table":
        return table_md(el, ctx)
    if name == "figure" or (name == "div" and "film" in cls):
        return figure_md(el, ctx)
    if name == "dl":
        return dl_md(el, ctx)
    if name == "details":
        summary = el.find("summary")
        out: list[str] = []
        if summary is not None:
            s = norm(inline_children(summary, ctx)).strip()
            if s:
                out.append(f"**{s}**")
        out.extend(b for b in convert_children(el, ctx) if b.strip())
        return out
    if name == "form":
        return form_md(el, ctx)
    if name == "video":
        return [video_md(el, ctx)]
    if name == "figcaption":
        return figcaption_md(el, ctx)

    if name == "div":
        if "revsim" in cls:
            return revsim_md(el, ctx)
        if "diagram" in cls:
            text = el.get_text().strip("\n")
            if text.strip():
                return ["```text\n" + text.strip() + "\n```"]
            return []
        if "note" in cls:
            inner = [b for b in convert_children(el, ctx) if b.strip()]
            return [quote(inner)] if inner else []
        if "stats" in cls:
            out = []
            for stat in el.select(".stat"):
                b = stat.find("b")
                label = norm(inline_children(b, ctx)).strip() if b is not None else ""
                rest = " ".join(
                    norm(inline_children(c, ctx)).strip()
                    for c in stat.children
                    if isinstance(c, Tag) and c.name == "span"
                ).strip()
                rest = re.sub(r"\s+", " ", rest)
                if label and rest:
                    out.append(f"- **{label}** — {rest}")
                elif label:
                    out.append(f"- **{label}**")
            if out:
                return ["\n".join(out)]
        if "callout" in cls:
            out = []
            tag = el.select_one(".tag")
            if tag is not None:
                t = norm(tag.get_text(" ")).strip()
                if t:
                    out.append(f"**{t}**")
            out.extend(b for b in convert_children(el, ctx) if b.strip())
            return out
        if "metaline" in cls:
            out = []
            for sp in el.find_all("span", recursive=False):
                b = sp.find(["b", "strong"])
                t = norm(inline_children(sp, ctx)).strip()
                if not t:
                    continue
                if b is not None:
                    label = inline_node(b, ctx).strip()
                    rest = t[len(label):].strip() if label and t.startswith(label) else t
                    out.append(f"- {label} — {rest}" if rest else f"- {label}")
                else:
                    out.append(f"- {t}")
            if out:
                return ["\n".join(out)]

    return convert_children(el, ctx)


# --------------------------------------------------------------------------- document

def jsonld_dates(soup) -> tuple:
    pub = mod = ""
    for sc in soup.find_all("script", attrs={"type": "application/ld+json"}):
        try:
            data = json.loads(sc.string or "{}")
        except Exception:
            continue
        stack = [data]
        while stack:
            cur = stack.pop()
            if isinstance(cur, dict):
                if not pub and isinstance(cur.get("datePublished"), str):
                    pub = cur["datePublished"].strip()
                if not mod and isinstance(cur.get("dateModified"), str):
                    mod = cur["dateModified"].strip()
                stack.extend(cur.values())
            elif isinstance(cur, list):
                stack.extend(cur)
    return pub, mod


def page_meta(path: str, soup) -> dict:
    rel = os.path.relpath(path, ROOT).replace(os.sep, "/")
    title = norm(soup.title.get_text()).strip() if soup.title is not None else rel
    desc = ""
    m = soup.find("meta", attrs={"name": "description"})
    if m is not None:
        desc = re.sub(r"\s+", " ", m.get("content") or "").strip()
    canon = ""
    link = soup.find("link", attrs={"rel": "canonical"})
    if link is not None:
        canon = (link.get("href") or "").strip()
    if not canon:
        url_dir = rel[:-len("index.html")] if rel.endswith("index.html") else rel
        canon = SITE + "/" + url_dir
    url_dir = canon if canon.endswith("/") else canon + "/"
    md_url = url_dir + "index.md" if rel.endswith("index.html") else SITE + "/" + rel
    pub, mod = jsonld_dates(soup)
    return {
        "rel": rel,
        "title": title,
        "desc": desc,
        "url": url_dir,
        "md_url": md_url,
        "published": pub,
        "modified": mod,
        "md_rel": rel.replace("index.html", "index.md"),
    }


def yaml_esc(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def frontmatter(meta: dict) -> str:
    lines = ["---"]
    lines.append('Title: "' + yaml_esc(meta["title"]) + '"')
    lines.append('URL: "' + meta["url"] + '"')
    lines.append('Markdown: "' + meta["md_url"] + '"')
    lines.append('Author: "' + yaml_esc(AUTHOR) + '"')
    if meta["desc"]:
        lines.append('Description: "' + yaml_esc(meta["desc"]) + '"')
    if meta["published"]:
        lines.append('Published: "' + meta["published"] + '"')
    lines.append('Updated: "' + (meta["modified"] or GENERATED) + '"')
    lines.append('Site: "' + SITE + '"')
    lines.append("---")
    return "\n".join(lines)


def tidy(text: str) -> str:
    out: list[str] = []
    in_fence = False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            continue
        if not in_fence:
            line = re.sub(r"[ \t]{2,}", " ", line).rstrip()
        out.append(line)
    return "\n".join(out)


def build_md(path: str) -> tuple:
    html = open(path, encoding="utf-8").read()
    soup = BeautifulSoup(html, "html.parser")
    meta = page_meta(path, soup)
    ctx = {"base": meta["url"]}

    root = (
        soup.select_one("main.article-wrap")
        or soup.select_one("main.wrap")
        or soup.select_one("main.paper")
        or soup.find("main")
        or soup.body
    )

    for sel in ("div.ambient", "div.progress-bar", "div.sitebar", "div.bar"):
        for el in soup.select(sel):
            el.decompose()

    nav_items: list[str] = []
    for nav in root.find_all("nav"):
        cls = classes(nav)
        label = nav.get("aria-label") or ""
        if "sections" in cls or "toc" in cls or label in ("페이지 목차", "목차"):
            nav.decompose()
            continue
        for a in nav.find_all("a"):
            t = norm(inline_children(a, ctx)).strip()
            href = absu(a.get("href", ""), ctx)
            if t and href:
                nav_items.append(f"- [{t}]({href})")
        nav.decompose()

    body_blocks = [b for b in convert_children(root, ctx) if b.strip()]

    parts = [frontmatter(meta), "\n\n".join(body_blocks)]
    if nav_items:
        parts.append("## 관련 링크\n\n" + "\n".join(dict.fromkeys(nav_items)))
    parts.append(
        "---\n\n*이 문서는 " + meta["url"] + " 의 Markdown 버전입니다. "
        "원본 HTML: " + meta["url"] + " · 사이트 요약: " + SITE + "/llms.txt · 전체 텍스트: "
        + SITE + "/llms-full.txt*"
    )
    text = "\n\n".join(p for p in parts if p.strip()) + "\n"
    text = re.sub(r"\n{3,}", "\n\n", text)
    return tidy(text), meta


def insert_link(path: str, md_url: str) -> bool:
    html = open(path, encoding="utf-8").read()
    if 'rel="alternate" type="text/markdown"' in html:
        return False
    line_tpl = ('<link rel="alternate" type="text/markdown" title="Markdown version" '
                'href="' + md_url + '" />')
    m = re.search(r'^([ \t]*)<link rel="canonical"[^>]*>[ \t]*$', html, re.M)
    if m:
        indent = m.group(1)
        html = html[:m.end()] + "\n" + indent + line_tpl + html[m.end():]
    elif "</head>" in html:
        html = html.replace("</head>", "    " + line_tpl + "\n  </head>", 1)
    else:
        return False
    open(path, "w", encoding="utf-8").write(html)
    return True


def targets() -> list:
    files = [
        os.path.join(ROOT, "index.html"),
        os.path.join(ROOT, "ai", "lectures", "index.html"),
        os.path.join(ROOT, "books", "index.html"),
        os.path.join(ROOT, "apply", "index.html"),
        os.path.join(ROOT, "vibe-coding", "index.html"),
    ]
    files += sorted(glob.glob(os.path.join(ROOT, "vibe-coding", "*", "index.html")))
    return files


def main() -> int:
    do_md = "--links-only" not in sys.argv
    do_link = "--md-only" not in sys.argv
    made = linked = 0
    for path in targets():
        rel = os.path.relpath(path, ROOT)
        if do_link:
            soup = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
            meta = page_meta(path, soup)
            if insert_link(path, meta["md_url"]):
                linked += 1
                print("[link] " + rel + "  <- " + meta["md_url"])
        if do_md:
            text, meta = build_md(path)
            out = os.path.join(os.path.dirname(path), "index.md")
            with open(out, "w", encoding="utf-8") as f:
                f.write(text)
            made += 1
            print("[md]   " + rel + " -> " + os.path.relpath(out, ROOT) + "  (" + format(len(text), ",") + "자)")
    print()
    print("완료: .md " + str(made) + "개 · alternate 링크 삽입 " + str(linked) + "개")
    return 0


if __name__ == "__main__":
    sys.exit(main())
