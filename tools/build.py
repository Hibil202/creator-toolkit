#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the static pages for HookCraft.

  python3 tools/build.py [--site https://example.com]

Renders guides/*.html, about.html, privacy.html, contact.html, 404.html,
sitemap.xml and robots.txt from the content modules next to this file.
The output is plain static HTML — there is no runtime.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from content_guides_a import GUIDES_A          # noqa: E402
from content_guides_b import GUIDES_B          # noqa: E402
from content_pages import PAGES                # noqa: E402

GUIDES = GUIDES_A + GUIDES_B

DEFAULT_SITE = "https://hookcraft.pages.dev"
SITE = DEFAULT_SITE
for i, a in enumerate(sys.argv):
    if a.startswith("--site="):
        SITE = a.split("=", 1)[1].rstrip("/")
    elif a == "--site" and i + 1 < len(sys.argv):
        SITE = sys.argv[i + 1].rstrip("/")

CONTACT = {"github": "https://github.com/Hibil202/creator-toolkit/issues",
           "email": '<a href="mailto:skysong90@gmail.com">skysong90@gmail.com</a>'}

YEAR = "2026"
ADSENSE_CLIENT = "ca-pub-6357760379773666"
GA4_ID = "G-KHGJPR4GH3"
GA4_TAG = (
    "<!-- Google tag (gtag.js) · GA4 %s -->\n"
    "<script async src=\"https://www.googletagmanager.com/gtag/js?id=%s\"></script>\n"
    "<script>\n"
    "window.dataLayer = window.dataLayer || [];\n"
    "function gtag(){dataLayer.push(arguments);}\n"
    "gtag('js', new Date());\n"
    "gtag('config', '%s');\n"
    "window.__GA4_STATIC = true;\n"
    "</script>" % (GA4_ID, GA4_ID, GA4_ID)
)
BRAND_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" '
             'stroke-linejoin="round"><path d="M4 5v14"/><path d="M10 8.5v7"/><path d="M16 6v12"/>'
             '<circle cx="20.5" cy="12" r="1.4" fill="#fff" stroke="none"/></svg>')


def strip_tags(html: str) -> str:
    text = re.sub(r"<[^>]+>", "", html)
    text = text.replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")
    return re.sub(r"\s+", " ", text).strip()


def shell(path_prefix, title, desc, body, canonical, jsonld=None, extra_class=""):
    p = path_prefix
    ld = ""
    if jsonld is not None:
        ld = ('\n<script type="application/ld+json">\n'
              + json.dumps(jsonld, ensure_ascii=False, indent=2)
              + "\n</script>")
    return f"""<!DOCTYPE html>
<html lang="ko" data-lang="ko" data-theme="dark">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="object-src 'none'; base-uri 'self'; upgrade-insecure-requests">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}{canonical}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:site_name" content="HookCraft">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{SITE}{canonical}">
<meta property="og:image" content="{SITE}/assets/og-cover.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0a0d13">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{p}style.css">
<script>
  (function () {{
    var d = document.documentElement;
    try {{
      var l = localStorage.getItem('hc-lang');
      if (!l) {{
        
        l = 'ko'; // 한국어 기본, 영어는 버튼으로
      }}
      d.setAttribute('data-lang', l);
      d.setAttribute('lang', l);
      var t = localStorage.getItem('hc-theme');
      d.setAttribute('data-theme', t || (window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark'));
    }} catch (e) {{}}
  }})();
</script>{ld}
<meta name="google-adsense-account" content="{ADSENSE_CLIENT}">
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={ADSENSE_CLIENT}" crossorigin="anonymous"></script>
{GA4_TAG}
</head>
<body class="{extra_class}">
<a class="sr-only" href="#main">Skip to content</a>

<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{p}index.html" aria-label="HookCraft home">
      <span class="brand-mark" aria-hidden="true">{BRAND_SVG}</span>
      <span>HookCraft<small><span class="ko">크리에이터 툴킷</span><span class="en">Creator Toolkit</span></small></span>
    </a>
    <nav class="nav" aria-label="Main">
      <a href="{p}index.html#tool-thumb"><span class="ko">썸네일</span><span class="en">Thumbnail</span></a>
      <a href="{p}index.html#tool-title"><span class="ko">제목·CTR</span><span class="en">Titles</span></a>
      <a href="{p}index.html#tool-script"><span class="ko">쇼츠 대본</span><span class="en">Shorts script</span></a>
      <a href="{p}guides/index.html"><span class="ko">가이드</span><span class="en">Guides</span></a>
      <a href="{p}about.html"><span class="ko">소개</span><span class="en">About</span></a>
    </nav>
    <div class="header-actions">
      <button class="icon-btn lang-switch" id="langToggle" type="button" aria-label="Switch language / 언어 전환"><span id="langKo" class="on">KO</span>/<span id="langEn">EN</span></button>
      <button class="icon-btn" id="themeToggle" type="button" aria-label="Toggle dark mode / 다크 모드 전환">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.2 5.2l1.4 1.4M17.4 17.4l1.4 1.4M18.8 5.2l-1.4 1.4M6.6 17.4l-1.4 1.4"/></svg>
      </button>
    </div>
  </div>
</header>

<main id="main">
{body}
</main>

<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-about">
        <a class="brand" href="{p}index.html" style="margin-bottom:10px">
          <span class="brand-mark" aria-hidden="true">{BRAND_SVG}</span>
          <span>HookCraft</span>
        </a>
        <p><span class="ko">업로드 전 30초 점검. 썸네일·제목·쇼츠 대본을 브라우저 안에서만 확인하는 무료 도구입니다.</span><span class="en">Thirty seconds before you publish. A free toolkit that checks thumbnails, titles and Shorts scripts entirely in your browser.</span></p>
        <p><span class="ko">YouTube·Google과 제휴하지 않은 독립 도구입니다.</span><span class="en">An independent tool, not affiliated with YouTube or Google.</span></p>
      </div>
      <div>
        <h4><span class="ko">도구</span><span class="en">Tools</span></h4>
        <ul>
          <li><a href="{p}index.html#tool-thumb"><span class="ko">썸네일 세이프존</span><span class="en">Thumbnail safe zones</span></a></li>
          <li><a href="{p}index.html#tool-title"><span class="ko">제목 CTR 체크</span><span class="en">Title CTR checker</span></a></li>
          <li><a href="{p}index.html#tool-script"><span class="ko">쇼츠 대본 계산</span><span class="en">Shorts script timer</span></a></li>
        </ul>
      </div>
      <div>
        <h4><span class="ko">가이드</span><span class="en">Guides</span></h4>
        <ul>
          <li><a href="{p}guides/thumbnail-safe-zones.html"><span class="ko">썸네일 규격</span><span class="en">Thumbnail specs</span></a></li>
          <li><a href="{p}guides/shorts-hook-first-3-seconds.html"><span class="ko">첫 3초 공식</span><span class="en">First 3 seconds</span></a></li>
          <li><a href="{p}guides/youtube-seo-basics.html"><span class="ko">유튜브 SEO</span><span class="en">YouTube SEO</span></a></li>
          <li><a href="{p}guides/index.html"><span class="ko">전체 보기</span><span class="en">All guides</span></a></li>
        </ul>
      </div>
      <div>
        <h4><span class="ko">사이트</span><span class="en">Site</span></h4>
        <ul>
          <li><a href="{p}about.html"><span class="ko">소개</span><span class="en">About</span></a></li>
          <li><a href="{p}privacy.html"><span class="ko">개인정보처리방침</span><span class="en">Privacy</span></a></li>
          <li><a href="{p}contact.html"><span class="ko">문의</span><span class="en">Contact</span></a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© {YEAR} HookCraft. <span class="ko">모든 이미지 처리는 사용자의 브라우저에서 이루어집니다.</span><span class="en">All image processing happens in your browser.</span></span>
      <span><a href="{p}privacy.html"><span class="ko">광고·쿠키 안내</span><span class="en">Ads &amp; cookies</span></a></span>
    </div>
  </div>
</footer>

<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{p}config.js"></script>
<script src="{p}app.js"></script>
<script src="https://hibil202.github.io/pwa-hint.js" data-name="HookCraft" defer></script>
</body>
</html>
"""


def faq_html(faq, lang):
    out = ['<div class="faq">']
    for item in faq:
        out.append("<details><summary>%s</summary><p>%s</p></details>" % (item[0], item[1]))
    out.append("</div>")
    return "\n".join(out)


def guide_page(g):
    slug = g["slug"]
    # Both languages in the title: the tab and the SERP snippet carry Korean first
    # (site default) and the English title after it, which is what global search matches.
    ko_t = strip_tags(g["ko"]["title"])
    en_t = strip_tags(g["en"]["title"])
    title = "%s · %s | HookCraft" % (ko_t, en_t)
    if len(title) > 110:
        title = "%s | HookCraft" % ko_t
    desc = strip_tags(g["en"]["desc"])
    body_ko = g["ko"]["body"] + "<h2>자주 묻는 질문</h2>\n" + faq_html(g["ko"]["faq"], "ko")
    body_en = g["en"]["body"] + "<h2>FAQ</h2>\n" + faq_html(g["en"]["faq"], "en")
    rel = "".join(
        '<a href="./%s.html"><span class="ko">%s</span><span class="en">%s</span></a>' % (
            r["slug"], strip_tags(r["ko"]["title"]), strip_tags(r["en"]["title"]))
        for r in GUIDES if r["slug"] in g.get("related", [])
    )
    body = f"""<div class="wrap">
  <nav class="breadcrumb" aria-label="Breadcrumb">
    <a href="../index.html">HookCraft</a><span>/</span><a href="index.html"><span class="ko">가이드</span><span class="en">Guides</span></a><span>/</span>
    <span class="ko">{strip_tags(g['ko']['title'])[:28]}</span><span class="en">{strip_tags(g['en']['title'])[:28]}</span>
  </nav>
  <article class="prose">
    <p class="eyebrow">{g['tag']['ko']} · {g['tag']['en']}</p>
    <h1><span class="ko">{g['ko']['title']}</span><span class="en">{g['en']['title']}</span></h1>
    <p class="meta">{g['date']} · HookCraft</p>
    <div class="ko">
      <p class="lead">{g['ko']['lead']}</p>
      {body_ko}
    </div>
    <div class="en">
      <p class="lead">{g['en']['lead']}</p>
      {body_en}
    </div>
    <div class="related">{rel}</div>
  </article>
  <div class="ad-slot" data-ad-slot="bottom" aria-hidden="true"></div>
</div>"""

    qa = []
    for item in g["ko"]["faq"]:
        qa.append({"@type": "Question", "name": strip_tags(item[0]),
                   "acceptedAnswer": {"@type": "Answer", "text": strip_tags(item[1])}})
    for item in g["en"]["faq"]:
        qa.append({"@type": "Question", "name": strip_tags(item[0]),
                   "acceptedAnswer": {"@type": "Answer", "text": strip_tags(item[1])}})
    jsonld = [{
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": strip_tags(g["en"]["title"]),
        "description": desc,
        "datePublished": g["date"],
        "dateModified": g["date"],
        "inLanguage": ["ko", "en"],
        "author": {"@type": "Organization", "name": "HookCraft"},
        "publisher": {"@type": "Organization", "name": "HookCraft"},
        "mainEntityOfPage": {"@type": "WebPage", "@id": "%s/guides/%s.html" % (SITE, slug)},
    }, {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": qa,
    }]
    return shell("../", title, desc, body, "/guides/%s.html" % slug, jsonld)


def guides_index():
    cards = []
    for g in GUIDES:
        cards.append(
            '<a class="gcard" href="./%s.html">\n'
            '<span class="gk">%s</span>\n'
            '<h3><span class="ko">%s</span><span class="en">%s</span></h3>\n'
            '<p><span class="ko">%s</span><span class="en">%s</span></p>\n'
            '</a>' % (g["slug"], g["tag"]["en"], g["ko"]["title"], g["en"]["title"],
                      g["ko"]["desc"], g["en"]["desc"]))
    body = f"""<div class="wrap">
  <nav class="breadcrumb" aria-label="Breadcrumb"><a href="../index.html">HookCraft</a><span>/</span><span class="ko">가이드</span><span class="en">Guides</span></nav>
  <article class="prose">
    <h1><span class="ko">크리에이터 가이드 11편</span><span class="en">Eleven creator guides</span></h1>
    <p class="lead"><span class="ko">썸네일 규격과 세이프존, 모바일에서 읽히는 글자, 제목 공식, 쇼츠 첫 3초, 자막 타이밍, 컷 리듬, SEO, A/B 테스트, 영상 규격, 장비까지. 숫자가 필요한 곳에는 유튜브 공식 기준을 적었습니다.</span>
    <span class="en">Thumbnail specs and safe zones, text that reads on a phone, the title formula, the first three seconds of a Short, caption timing, cutting rhythm, SEO, A/B testing, video specs and gear. Wherever a number matters, it comes from YouTube's own documentation.</span></p>
    <div class="guides-grid">{''.join(cards)}</div>
  </article>
  <div class="ad-slot" data-ad-slot="bottom" aria-hidden="true"></div>
</div>"""
    jsonld = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "name": "HookCraft creator guides",
        "url": "%s/guides/index.html" % SITE,
        "hasPart": [{"@type": "Article", "name": strip_tags(g["en"]["title"]),
                     "url": "%s/guides/%s.html" % (SITE, g["slug"])} for g in GUIDES],
    }
    return shell("../", "크리에이터 가이드 11편 — 썸네일·제목·쇼츠 규격 | HookCraft",
                 "썸네일 세이프존 규격, 제목 CTR 공식, 쇼츠 첫 3초와 자막 타이밍, 영상 규격과 A/B 테스트까지 유튜브 공식 기준으로 정리한 가이드 11편.",
                 body, "/guides/index.html", jsonld)


def split_h1(body):
    m = re.search(r"<h1[^>]*>(.*?)</h1>", body, re.S)
    if not m:
        return "", body
    return m.group(1).strip(), body.replace(m.group(0), "", 1)


def simple_page(slug):
    pg = PAGES[slug]
    prefix = "../" if slug.startswith("guides/") else ""
    h1_ko, body_ko = split_h1(pg["ko"])
    h1_en, body_en = split_h1(pg["en"])
    body_ko = body_ko.replace("{github}", CONTACT["github"])
    body_en = body_en.replace("{github}", CONTACT["github"])
    email = CONTACT["email"] or ("<span class='ko'>이메일 주소는 준비 중입니다. GitHub 이슈를 이용해 주세요.</span>"
                                 "<span class='en'>An email address is being set up — please use GitHub issues.</span>")
    body_ko = body_ko.replace("{email}", email)
    body_en = body_en.replace("{email}", email)
    body = f"""<div class="wrap">
  <article class="prose">
    <h1><span class="ko">{h1_ko}</span><span class="en">{h1_en}</span></h1>
    <div class="ko">{body_ko}</div>
    <div class="en">{body_en}</div>
  </article>
</div>"""
    ko_title = pg["title"]["ko"].replace(" — HookCraft", "").strip()
    title = ko_title + " | HookCraft"
    desc = strip_tags(pg["desc"]["en"])
    canonical = "/%s.html" % slug
    extra = ""
    if slug == "404":
        canonical = "/404.html"
    jsonld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": strip_tags(pg["title"]["en"]),
        "description": desc,
        "url": SITE + canonical,
        "inLanguage": ["ko", "en"],
        "isPartOf": {"@type": "WebSite", "name": "HookCraft", "url": SITE + "/"},
    }
    return shell(prefix, title, desc, body, canonical, jsonld)


def write(rel_path, text):
    path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return rel_path, len(text.encode("utf-8"))


def sync_index(site):
    """Keep the hand-written index.html pointing at the deployed address."""
    path = os.path.join(ROOT, "index.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()
    if site != DEFAULT_SITE:
        html = html.replace(DEFAULT_SITE, site)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)


def main():
    out = []
    sync_index(SITE)
    os.makedirs(os.path.join(ROOT, "guides"), exist_ok=True)
    for g in GUIDES:
        out.append(write("guides/%s.html" % g["slug"], guide_page(g)))
    out.append(write("guides/index.html", guides_index()))
    for slug in ("about", "privacy", "contact", "404"):
        out.append(write("%s.html" % slug, simple_page(slug)))

    urls = [("/", "1.0", "2026-12-12"), ("/guides/index.html", "0.8", "2026-12-12")]
    for g in GUIDES:
        urls.append(("/guides/%s.html" % g["slug"], "0.7", g["date"]))
    for slug in ("about", "privacy", "contact"):
        urls.append(("/%s.html" % slug, "0.4", "2026-12-12"))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u, pri, mod in urls:
        sm.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>" % (SITE, u, mod, pri))
    sm.append("</urlset>\n")
    out.append(write("sitemap.xml", "\n".join(sm)))

    robots = ("User-agent: *\nAllow: /\n\n"
              "# Block nothing here: the site only serves pages people can read.\n"
              "Sitemap: %s/sitemap.xml\n" % SITE)
    out.append(write("robots.txt", robots))

    total = 0
    for name, size in out:
        total += size
        print("%-46s %7.1f KB" % (name, size / 1024))
    print("-" * 56)
    print("%d files, %.1f KB total, site=%s" % (len(out), total / 1024, SITE))


if __name__ == "__main__":
    main()
