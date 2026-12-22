# HookCraft — YouTube &amp; Shorts Creator Toolkit

A static web app that checks a video before it is published: how the thumbnail looks in the
feed, where the title gets cut, and whether a Shorts script fits its time budget.

Everything runs in the browser. No build step, no server, no database. Images are read with
`FileReader` and drawn on a canvas — they are never uploaded, which is also what the privacy
page promises.

---

## What is in the box

| Tool | What it does |
| --- | --- |
| **Thumbnail preview & safe-zone checker** | One image rendered in the desktop feed, mobile feed, Shorts player and watch page at once; drag/zoom to reframe; per-zone report that measures pixel contrast inside the areas the duration badge, progress bar and action rail cover; export the exact crop as 1280×720 / 1920×1080 / 3840×2160 JPG. |
| **Title length & CTR checker** | Live character count against the 100-character limit, truncation previews for mobile / desktop / search, a 100-point score across seven factors (length, number, question, curiosity gap, power words, label, front-loading), plus bilingual hook-title and intro-script templates with copy buttons. |
| **Shorts script & caption calculator** | Estimated read time from Korean characters or English words per minute, a pace slider, the 60-second and 3-minute marks, caption chunks split at 15–20 characters with timecodes, SRT export and clipboard copy. |

Plus ten bilingual guides written against YouTube's published specs, and the trust pages
AdSense review looks for (about, privacy, contact, sitemap, robots).

## Files

```
creator-toolkit/
├── index.html              the app (three tools, one page)
├── style.css               single stylesheet, dark + light themes
├── app.js                  all client logic, no dependencies
├── config.js               site config: ads, affiliate items, contact
├── about.html              what/why/how, disclaimers
├── privacy.html            local processing, cookies, ads
├── contact.html            GitHub issues + optional email
├── 404.html
├── robots.txt
├── sitemap.xml             generated
├── ads.txt                 fill in when AdSense is approved
├── .nojekyll               stops GitHub Pages from running Jekyll
├── assets/
│   ├── favicon.svg
│   └── og-cover.png        1200×630 social card
├── guides/
│   ├── index.html          guide hub
│   ├── thumbnail-safe-zones.html
│   ├── thumbnail-text-design.html
│   ├── youtube-title-ctr.html
│   ├── shorts-hook-first-3-seconds.html
│   ├── shorts-caption-timing.html
│   ├── retention-editing.html
│   ├── youtube-seo-basics.html
│   ├── ab-testing-thumbnails.html
│   ├── video-formats-length.html
│   └── creator-gear-budget.html
└── tools/
    ├── build.py            renders the guide + trust pages, sitemap, robots
    ├── content_guides_a.py guide content (1–5), Korean + English
    ├── content_guides_b.py guide content (6–10)
    ├── content_pages.py    about / privacy / contact / 404 text
    ├── make_assets.py      favicon + Open Graph cover
    ├── validate.py         tag balance, links, anchors, ids, metadata, JSON-LD
    ├── run_logic_tests.py  37 logic checks in QuickJS
    ├── run_dom_tests.py    32 integration checks against a DOM stub
    ├── test_dom.js
    ├── dom_stub_full.js
    ├── test_logic.js
    └── dom_stub.js         minimal DOM so app.js can be loaded outside a browser
```

`index.html`, `style.css` and `app.js` are hand-written and deployable as-is. The guides and
trust pages are generated — edit the content modules, then rebuild.

## Local preview

```bash
cd projects/creator-toolkit
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploy

### GitHub Pages (project site)

```bash
gh repo create creator-toolkit --public --source=. --remote=origin --push
gh api -X POST repos/:owner/creator-toolkit/pages \
  -f 'source[branch]=main' -f 'source[path]=/'
```

Site URL: `https://<user>.github.io/creator-toolkit/`

### Cloudflare Pages

Dashboard → Workers &amp; Pages → Create → Pages → Connect to Git → pick the repo,
framework preset **None**, build command empty, output directory `/`.

Site URL: `https://<project>.pages.dev`

Every internal link is relative, so both layouts work without changes. Only the canonical
URLs and the sitemap need the real address.

### After the first deploy: set the address

```bash
python3 tools/build.py --site https://your-real-url.example
```

That rewrites the canonical/`og:url` values in every generated page, the sitemap and
`robots.txt`, and syncs `index.html`. Also update `siteUrl` in `config.js` (used by the app).

## Turning on ads

1. Get the site approved by AdSense (or sign up for Kakao AdFit) with a live URL and the
   contact page working.
2. In `config.js`:

```js
ads: {
  enabled: true,
  provider: 'adsense',
  adsense: { client: 'ca-pub-0000000000000000',
             slots: { top: '1111111111', mid: '2222222222', bottom: '3333333333' } }
}
```

3. Put the AdSense line in `ads.txt` (`google.com, pub-…, DIRECT, f08c47fec0942fa0`).
4. For AdFit use `provider: 'adfit'` and set `adfit.unit`.

With `enabled: false` — the default — the ad containers are removed from the DOM, so there is
no empty box and no layout shift before approval.

Affiliate items live in the same file (`affiliates.items`). The defaults point at a plain
retailer search with no tracking parameters; replace each `url` with your own Coupang Partners
or Amazon Associates link. The disclosure line is rendered automatically.

## Checks

```bash
python3 tools/run_logic_tests.py   # 37 logic checks (scoring, splitting, timing, SRT)
python3 tools/run_dom_tests.py     # 32 integration checks: boots the app, drives every control
python3 tools/validate.py          # tag balance, internal links + anchors, ids, meta, JSON-LD, sitemap
python3 tools/build.py             # regenerate guides/pages/sitemap
python3 tools/make_assets.py       # regenerate favicon + og-cover.png
```

Both suites load the real `app.js` in QuickJS, so they exercise the shipped code rather than a
copy — a JS syntax error fails the run. `run_dom_tests.py` boots the page against a DOM stub
and fires the actual handlers: typing a title, loading a sample thumbnail, painting the four
canvases, reading the safe-zone report, exporting, switching language and theme.

## Editing the guides

Guide bodies are HTML fragments inside `tools/content_guides_a.py` / `_b.py`:

```python
{
 "slug": "thumbnail-safe-zones",
 "tag": {"ko": "썸네일", "en": "Thumbnail"},
 "date": "2026-12-12",
 "ko": {"title": ..., "desc": ..., "lead": ..., "body": "...", "faq": [(q, a), ...]},
 "en": {...},
 "related": ["thumbnail-text-design", "ab-testing-thumbnails"],
}
```

Rebuild and the page, its JSON-LD (`Article` + `FAQPage`), the guide hub card, the related
links and the sitemap entry are all regenerated together. Language switching is CSS-only
(`html[data-lang]`), so both languages are present in the HTML for search engines.

## Design notes

* **No third-party requests** until ads are enabled: fonts are system fonts, icons are inline
  SVG, no CDN, no framework.
* **Language and theme** are set by an inline script in `<head>` before first paint, so
  English visitors never see a flash of Korean (or a white flash in dark mode).
* **Safe zones are approximations.** YouTube does not publish the pixel geometry of its
  overlays and changes them between versions, so the checker measures contrast inside the
  regions where the UI has historically sat and says so on the page.
* **Specs are cited, not remembered.** 3840×2160 recommended / 640 px minimum, 50 MB desktop
  and 2 MB mobile, 100-character titles, three-minute Shorts — all from YouTube Help pages
  checked in December 2026. Where YouTube publishes no number (title cut-off), the page says so.

## Known limitations

* The truncation previews use character budgets per language, not real text measurement. They
  are labelled as estimates.
* The Shorts 9:16 preview crops from the same source image; there is no separate vertical
  artwork upload.
* SRT export uses proportional timing across caption chunks, not forced alignment. Check
  timings in the editor before publishing.

- 다시 빌드한 뒤에는 `hibil202.github.io/tools/tidy_policy_pages.py <이 폴더>`를 실행한다(문의·약관·404의 광고 코드 제거와 noindex).

- 다시 빌드한 뒤에는 `hibil202.github.io/tools/add_disclosure.py <이 폴더>`도 실행한다(쿠팡 문구를 페이지 맨 위에 넣음).
