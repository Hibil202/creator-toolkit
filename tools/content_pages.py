# -*- coding: utf-8 -*-
"""Static trust pages, rendered by build.py."""

PAGES = {

# ---------------------------------------------------------------------------
"about": {
  "title": {
    "ko": "소개 — HookCraft는 무엇이고 왜 무료인가",
    "en": "About — what HookCraft is and why it is free",
  },
  "desc": {
    "ko": "HookCraft는 유튜브·쇼츠 썸네일과 제목, 대본을 업로드 전에 점검하는 무료 도구입니다. 모든 처리는 브라우저에서 이루어집니다.",
    "en": "HookCraft is a free toolkit that checks YouTube and Shorts thumbnails, titles and scripts before you publish. Everything runs in your browser.",
  },
  "ko": """
<h1>업로드 전 30초를 아껴 주는 도구</h1>
<p class="lead">영상을 만들고 업로드 버튼을 누르기 직전, 대부분의 실수는 이미 정해져 있습니다. 썸네일 글자가 배지에 가려지고, 제목이 모바일에서 잘리고, 쇼츠 대본이 60초를 넘깁니다. HookCraft는 그 세 가지를 30초 안에 확인하는 도구입니다.</p>

<h2>무엇을 할 수 있나요</h2>
<ul>
<li><strong>썸네일 미리보기 &amp; 세이프존 체커</strong> — PC·모바일 홈 피드, 쇼츠 플레이어, 시청 페이지에서 어떻게 보이는지 동시에 확인하고, 재생시간 배지와 버튼이 덮는 영역에 중요한 요소가 있는지 진단합니다.</li>
<li><strong>제목 길이 &amp; CTR 체크</strong> — 잘리는 위치를 미리 보여 주고, 숫자·질문·호기심 갭·감정어 같은 요소를 점수로 정리합니다. 카테고리별 후킹 제목과 인트로 대본 템플릿도 있습니다.</li>
<li><strong>쇼츠 대본 계산기</strong> — 대본의 예상 낭독 시간을 계산하고, 자막을 15~20자 단위로 끊어 타임코드와 함께 SRT로 내려받게 해 줍니다.</li>
</ul>

<h2>이미지는 어디로 가나요</h2>
<p>아무 데도 가지 않습니다. 이미지 파일은 브라우저 안에서만 읽고 그리며, 서버로 전송되지 않습니다. 서버가 아예 없는 정적 사이트이기 때문에 구조적으로 업로드될 수 없습니다. 자세한 내용은 <a href="privacy.html">개인정보처리방침</a>에 적어 두었습니다.</p>

<h2>왜 무료인가요</h2>
<p>서버 비용이 들지 않는 구조(정적 호스팅)로 만들었고, 운영비는 화면의 광고와 장비 추천 링크로 충당합니다. 광고는 도구 사용을 방해하지 않는 위치에만 두고, 제휴 링크에는 항상 표시를 붙입니다.</p>

<h2>누가 만드나요</h2>
<p>영상 편집과 업로드를 하면서 직접 필요해서 만든 1인 프로젝트입니다. 그래서 기능은 “있으면 좋은 것”보다 “업로드 전에 실제로 확인하는 것”에 맞춰져 있습니다.</p>

<h2>알아 두실 점</h2>
<ul>
<li>HookCraft는 <strong>YouTube, Google과 제휴하지 않은</strong> 독립 도구입니다.</li>
<li>유튜브의 화면 구성과 규격은 예고 없이 바뀝니다. 수치는 작성 시점의 공식 도움말을 기준으로 했으며, 업로드 전에 <a href="https://support.google.com/youtube/" target="_blank" rel="noopener">유튜브 공식 도움말</a>을 한 번 더 확인하시길 권합니다.</li>
<li>세이프존 진단은 픽셀 대비를 계산한 추정치이며, 실제 가림 여부를 보장하지 않습니다.</li>
</ul>

<h2 id="contact">문의</h2>
<p>오류 제보, 기능 제안, 광고·제휴 문의는 <a href="contact.html">문의 페이지</a>로 부탁드립니다.</p>
""",
  "en": """
<h1>A toolkit for the thirty seconds before you upload</h1>
<p class="lead">By the time you reach the publish button, most of the mistakes are already made: thumbnail text sits under the duration badge, the title gets cut on mobile, the Shorts script runs past sixty seconds. HookCraft checks those three things in half a minute.</p>

<h2>What it does</h2>
<ul>
<li><strong>Thumbnail preview and safe-zone checker</strong> — see one image in the desktop feed, the mobile feed, the Shorts player and the watch page at the same time, and find out whether anything important sits under the duration badge, the progress bar or the action buttons.</li>
<li><strong>Title length and CTR checker</strong> — shows where a title is likely to be cut and scores the elements that earn clicks: numbers, questions, curiosity gaps, emotional words. Hook templates and intro scripts included.</li>
<li><strong>Shorts script timer</strong> — estimates read time, splits the script into 15–20 character caption chunks with timecodes, and exports an SRT.</li>
</ul>

<h2>Where do my images go?</h2>
<p>Nowhere. Images are read and drawn inside your browser and are never uploaded. The site is static with no server of its own, so there is no endpoint that could receive them. The details are in the <a href="privacy.html">privacy policy</a>.</p>

<h2>Why is it free?</h2>
<p>It is built as a static site, so hosting costs nothing, and running costs are covered by the ads on the page and by gear links. Ads only appear where they do not interrupt the tools, and affiliate links are always labelled.</p>

<h2>Who makes it</h2>
<p>A one-person project, built out of a real need while editing and uploading video. That is why the features are about what you actually check before publishing, not about what would be nice to have.</p>

<h2>Worth knowing</h2>
<ul>
<li>HookCraft is <strong>not affiliated with YouTube or Google</strong>.</li>
<li>YouTube's layout and specs change without notice. The numbers here follow the official help pages at the time of writing; check <a href="https://support.google.com/youtube/" target="_blank" rel="noopener">YouTube Help</a> once more before you upload.</li>
<li>The safe-zone report is an estimate based on pixel contrast. It does not guarantee what the interface will cover.</li>
</ul>

<h2 id="contact">Contact</h2>
<p>Bug reports, feature requests and advertising enquiries go through the <a href="contact.html">contact page</a>.</p>
""",
},

# ---------------------------------------------------------------------------
"privacy": {
  "title": {
    "ko": "개인정보처리방침 — HookCraft",
    "en": "Privacy policy — HookCraft",
  },
  "desc": {
    "ko": "HookCraft의 개인정보처리방침. 이미지는 서버로 전송되지 않으며, 브라우저에 저장되는 것은 언어·테마 설정뿐입니다. 광고와 쿠키 사용을 안내합니다.",
    "en": "HookCraft privacy policy. Images are never uploaded; only your language and theme settings are stored locally. How ads and cookies are used.",
  },
  "ko": """
<h1>개인정보처리방침</h1>
<p class="meta">시행일 2026년 12월 12일 · 최종 수정 2026년 12월 12일</p>

<p class="lead">HookCraft(이하 “사이트”)는 이용자의 개인정보를 최소한으로 다룹니다. 아래 내용은 실제 동작을 그대로 적은 것입니다.</p>

<h2>1. 수집하지 않는 것</h2>
<ul>
<li><strong>업로드한 이미지</strong>: 사이트는 이미지를 서버로 전송하지 않습니다. 파일은 브라우저의 FileReader와 Canvas로만 처리되며, 창을 닫으면 사라집니다.</li>
<li><strong>입력한 제목·대본</strong>: 서버로 보내지 않습니다. 화면에서 계산되고 끝납니다.</li>
<li><strong>회원가입 정보</strong>: 계정 기능이 없습니다. 이름·이메일·비밀번호를 받지 않습니다.</li>
</ul>

<h2>2. 브라우저에 저장되는 것</h2>
<p>사이트는 다음 두 가지만 이용자의 브라우저(localStorage)에 저장합니다. 서버로 전송되지 않습니다.</p>
<ul>
<li><code>hc-lang</code>: 선택한 언어(ko/en)</li>
<li><code>hc-theme</code>: 선택한 화면 테마(dark/light)</li>
</ul>
<p>브라우저 설정에서 사이트 데이터를 삭제하면 함께 지워집니다.</p>

<h2>3. 광고와 쿠키</h2>
<p>사이트 운영을 위해 광고를 게재할 수 있습니다. 광고가 활성화된 경우 다음 사항이 적용됩니다.</p>
<ul>
<li><strong>Google AdSense</strong>: Google을 포함한 제3자 판매자는 쿠키를 사용해 이용자의 이전 방문 기록을 기반으로 광고를 게재할 수 있습니다.</li>
<li>Google의 광고 쿠키 사용에 대한 자세한 내용과 거부 방법은 <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">Google 광고 정책</a>과 <a href="https://adssettings.google.com" target="_blank" rel="noopener">광고 설정</a>에서 확인할 수 있습니다.</li>
<li><strong>카카오 애드핏</strong>을 사용하는 경우 카카오의 쿠키 정책이 함께 적용됩니다.</li>
<li>유럽경제지역·영국·스위스 이용자에게는 동의 관리 플랫폼을 통해 광고 쿠키 동의를 받습니다.</li>
</ul>
<p>광고 쿠키를 거부해도 사이트의 도구는 모두 정상적으로 동작합니다.</p>

<h2>4. 접속 통계</h2>
<p>방문 수를 세기 위해 Google Analytics 4(측정 ID G-KHGJPR4GH3)를 사용합니다. 페이지 조회·유입 경로·대략적인 접속 지역 같은 집계 데이터만 수집하며, 사이트는 이를 개인을 식별하는 목적에 쓰지 않습니다. Google의 처리 방식은 <a href="https://policies.google.com/privacy/partners" target="_blank" rel="noopener">Google 파트너 사이트 개인정보 안내</a>에서 확인할 수 있고, <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google 애널리틱스 차단 브라우저 부가기능</a>으로 수집을 거부할 수 있습니다.</p>

<h2>5. 외부 링크</h2>
<p>사이트에는 장비 추천 등 외부 쇼핑몰로 가는 링크가 있습니다. 장비 추천 링크는 쿠팡 파트너스 제휴 링크로, 이를 통해 구매가 이루어지면 사이트는 일정액의 수수료를 받습니다. 링크를 누르면 쿠팡이 구매 연결을 확인하려고 쿠키를 쓸 수 있으며, 이때부터는 쿠팡의 개인정보처리방침이 적용됩니다. 사이트는 외부 사이트의 처리 방식에 대해 책임지지 않습니다.</p>

<h2>6. 아동의 개인정보</h2>
<p>사이트는 만 14세 미만 아동을 대상으로 하지 않으며, 아동의 개인정보를 의도적으로 수집하지 않습니다.</p>

<h2>7. 이용자의 권리</h2>
<p>사이트는 개인정보를 보관하지 않으므로 열람·정정·삭제를 요청할 대상이 제한적입니다. 브라우저에 저장된 설정은 이용자가 직접 삭제할 수 있습니다. 광고 쿠키와 관련된 권리는 위 3항의 링크에서 행사할 수 있습니다. 그 밖의 문의는 <a href="contact.html">문의 페이지</a>를 이용해 주세요.</p>

<h2>8. 방침의 변경</h2>
<p>기능이나 광고 구성이 바뀌면 이 방침을 함께 수정하고, 이 페이지 상단의 최종 수정일을 갱신합니다.</p>
""",
  "en": """
<h1>Privacy policy</h1>
<p class="meta">Effective 12 December 2026 · Last updated 12 December 2026</p>

<p class="lead">HookCraft ("the site") handles as little personal information as possible. Everything below describes what the site actually does.</p>

<h2>1. What is not collected</h2>
<ul>
<li><strong>Images you open</strong>: the site never uploads them. Files are read with FileReader and drawn on a canvas, and they disappear when you close the tab.</li>
<li><strong>Titles and scripts you type</strong>: never sent to a server. They are computed on screen and discarded.</li>
<li><strong>Account details</strong>: there are no accounts. No name, email address or password is requested.</li>
</ul>

<h2>2. What your browser stores</h2>
<p>Two values are kept in your browser's localStorage. Neither is transmitted.</p>
<ul>
<li><code>hc-lang</code>: your chosen language (ko/en)</li>
<li><code>hc-theme</code>: your chosen theme (dark/light)</li>
</ul>
<p>Clearing site data in your browser settings removes them.</p>

<h2>3. Advertising and cookies</h2>
<p>The site may show ads to cover its running costs. Where advertising is active, the following applies.</p>
<ul>
<li><strong>Google AdSense</strong>: third-party vendors, including Google, may use cookies to serve ads based on a user's prior visits to this or other websites.</li>
<li>Google's use of advertising cookies is described at <a href="https://policies.google.com/technologies/ads" target="_blank" rel="noopener">Google's advertising policies</a>, and you can opt out at <a href="https://adssettings.google.com" target="_blank" rel="noopener">Ads Settings</a>.</li>
<li>Where <strong>Kakao AdFit</strong> is used, Kakao's cookie policy also applies.</li>
<li>For visitors in the EEA, the UK and Switzerland, advertising cookie consent is collected through a consent management platform.</li>
</ul>
<p>Declining advertising cookies does not affect any of the tools on this site.</p>

<h2>4. Analytics</h2>
<p>The site uses Google Analytics 4 (measurement ID G-KHGJPR4GH3) to count visits. It collects aggregate data such as page views, referrers and approximate region, and the site does not use it to identify individuals. See <a href="https://policies.google.com/privacy/partners" target="_blank" rel="noopener">How Google uses information from sites that use our services</a>, and you can refuse collection with the <a href="https://tools.google.com/dlpage/gaoptout" target="_blank" rel="noopener">Google Analytics opt-out browser add-on</a>.</p>

<h2>5. Outbound links</h2>
<p>The site links to external retailers for gear recommendations. The gear links are Coupang Partners affiliate links: if you buy through one, the site earns a commission. Following one may let Coupang set a cookie to attribute the purchase, and from then on Coupang's privacy policy applies. This site is not responsible for how external sites handle your data.</p>

<h2>6. Children's privacy</h2>
<p>The site is not directed at children under 14 and does not knowingly collect their personal information.</p>

<h2>7. Your rights</h2>
<p>Because the site does not store personal information, there is little to access, correct or delete. Settings stored in your browser can be cleared by you at any time. Advertising cookie rights can be exercised through the links in section 3. For anything else, use the <a href="contact.html">contact page</a>.</p>

<h2>8. Changes</h2>
<p>If features or advertising change, this policy changes with them and the "last updated" date above is revised.</p>
""",
},

# ---------------------------------------------------------------------------
"contact": {
  "title": {
    "ko": "문의 — HookCraft",
    "en": "Contact — HookCraft",
  },
  "desc": {
    "ko": "HookCraft 오류 제보, 기능 제안, 광고·제휴 문의 방법.",
    "en": "How to report a bug, suggest a feature or reach HookCraft about advertising.",
  },
  "ko": """
<h1>문의</h1>
<p class="lead">도구가 이상하게 동작하거나, 규격이 바뀌어 수정이 필요하거나, 광고·제휴를 논의하고 싶으시면 아래 경로로 알려 주세요.</p>

<h2>가장 빠른 방법</h2>
<div class="callout">
<p><strong>GitHub 이슈</strong> — {github}<br>
브라우저 이름과 버전, 어떤 화면에서 무엇이 잘못됐는지, 가능하면 스크린샷 한 장을 함께 적어 주시면 바로 확인할 수 있습니다.</p>
</div>

<h2>이메일</h2>
<p>{email}</p>

<h2>이런 문의를 받습니다</h2>
<ul>
<li>썸네일 세이프존 판정이 실제 화면과 다른 경우 (기기·브라우저 정보를 함께)</li>
<li>유튜브 규격이 바뀌어 수치 수정이 필요한 경우 (공식 도움말 링크를 함께)</li>
<li>번역·표현 오류</li>
<li>기능 제안</li>
<li>광고·제휴 문의</li>
</ul>

<h2>이런 문의는 어렵습니다</h2>
<ul>
<li>개별 채널의 컨설팅이나 썸네일 제작 대행 — 도구 사용법 안내까지는 도와드릴 수 있습니다.</li>
<li>업로드한 이미지의 복구 — 이미지는 애초에 서버로 전송되지 않아 보관하고 있지 않습니다.</li>
</ul>

<h2>응답 시간</h2>
<p>1인 운영이라 보통 2~5일 안에 답변드립니다. 버그 제보는 더 빠를 수 있습니다.</p>
""",
  "en": """
<h1>Contact</h1>
<p class="lead">If a tool misbehaves, a spec has changed and needs updating, or you want to talk about advertising or partnerships, use the routes below.</p>

<h2>Fastest route</h2>
<div class="callout">
<p><strong>GitHub issues</strong> — {github}<br>
Include your browser and version, which screen you were on, what went wrong and a screenshot if you can. That is usually enough for a fix.</p>
</div>

<h2>Email</h2>
<p>{email}</p>

<h2>What to send</h2>
<ul>
<li>The safe-zone report disagrees with what you see (include device and browser)</li>
<li>A YouTube spec has changed and a number needs updating (include the official help link)</li>
<li>Translation or wording errors</li>
<li>Feature requests</li>
<li>Advertising and partnership enquiries</li>
</ul>

<h2>What is harder to help with</h2>
<ul>
<li>One-to-one channel consulting or thumbnail production — guidance on using the tools is fine.</li>
<li>Recovering an uploaded image — images are never sent to a server, so none are stored.</li>
</ul>

<h2>Response time</h2>
<p>Run by one person, so expect two to five days. Bug reports are often faster.</p>
""",
},

# ---------------------------------------------------------------------------
"404": {
  "title": {"ko": "페이지를 찾을 수 없습니다 — HookCraft", "en": "Page not found — HookCraft"},
  "desc": {"ko": "요청한 페이지가 없습니다. HookCraft 도구로 돌아가세요.", "en": "That page does not exist. Head back to the HookCraft tools."},
  "ko": """
<h1>페이지를 찾을 수 없습니다</h1>
<p class="lead">주소가 바뀌었거나, 아직 만들지 않은 페이지입니다.</p>
<p><a class="btn btn-primary" href="index.html">도구로 돌아가기</a></p>
<h2>찾으시던 것</h2>
<ul>
<li><a href="index.html#tool-thumb">썸네일 세이프존 체커</a></li>
<li><a href="index.html#tool-title">제목 CTR 체크기</a></li>
<li><a href="index.html#tool-script">쇼츠 대본 계산기</a></li>
<li><a href="guides/index.html">가이드 전체 보기</a></li>
</ul>
""",
  "en": """
<h1>Page not found</h1>
<p class="lead">The address moved, or the page does not exist yet.</p>
<p><a class="btn btn-primary" href="index.html">Back to the tools</a></p>
<h2>You may have been looking for</h2>
<ul>
<li><a href="index.html#tool-thumb">Thumbnail safe-zone checker</a></li>
<li><a href="index.html#tool-title">Title CTR checker</a></li>
<li><a href="index.html#tool-script">Shorts script timer</a></li>
<li><a href="guides/index.html">All guides</a></li>
</ul>
""",
},

}
