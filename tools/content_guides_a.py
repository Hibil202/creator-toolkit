# -*- coding: utf-8 -*-
"""Guide content, part 1 (guides 1-5). Rendered by build.py."""

GUIDES_A = [

# ---------------------------------------------------------------------------
{
 "slug": "thumbnail-safe-zones",
 "tag": {"ko": "썸네일", "en": "Thumbnail"},
 "date": "2026-12-12",
 "ko": {
   "title": "유튜브 썸네일 세이프존 규격 — 배지와 버튼이 덮는 자리",
   "desc": "유튜브 썸네일 권장 해상도(3840×2160)와 최소 규격, PC·모바일 홈 피드와 쇼츠에서 재생시간 배지·진행 바가 덮는 영역을 정리했습니다.",
   "lead": "썸네일은 16:9 한 장이지만, 실제로 보이는 면적은 화면마다 다릅니다. 재생시간 배지와 진행 바가 덮는 자리를 처음부터 비워 두면, 열심히 만든 글자가 가려지는 일이 없습니다.",
   "body": """
<h2 id="spec">1. 먼저 규격부터 확인하세요</h2>
<table>
<thead><tr><th>항목</th><th>유튜브 기준</th><th>실무 권장</th></tr></thead>
<tbody>
<tr><td>비율</td><td>16:9</td><td>16:9 (다른 비율은 잘려 나갑니다)</td></tr>
<tr><td>권장 해상도</td><td>3840 × 2160 px</td><td>3840 × 2160 (TV·태블릿에서도 선명)</td></tr>
<tr><td>최소 가로</td><td>640 px</td><td>1280 px 이상</td></tr>
<tr><td>파일 형식</td><td>JPG · PNG</td><td>JPG (사진) · PNG (글자 위주)</td></tr>
<tr><td>용량</td><td>PC 50 MB · 모바일 2 MB</td><td>2 MB 이하로 맞추면 어디서든 업로드됩니다</td></tr>
<tr><td>A/B 테스트</td><td>720p(1280×720) 미만이면 실험 썸네일이 모두 480p로 축소</td><td>테스트용은 1280×720 이상 고정</td></tr>
</tbody>
</table>
<p>많은 안내서가 “1280×720, 2MB”를 표준으로 적어 두었지만, 유튜브 도움말은 지금 <strong>3840×2160</strong>을 권장하고 용량은 <strong>PC 50MB · 모바일 2MB</strong>로 나눠 안내합니다. 1280×720은 최소 기준을 넘으므로 업로드는 되지만, A/B 테스트에 넣는 순간 해상도가 낮은 썸네일 하나 때문에 실험 전체가 480p로 깎입니다.</p>

<h2 id="covered">2. 화면마다 덮이는 자리가 다릅니다</h2>
<p>유튜브는 썸네일 위에 정보를 얹습니다. 위치는 기기와 버전에 따라 조금씩 움직이지만, 큰 틀은 오래 유지되어 왔습니다.</p>
<table>
<thead><tr><th>화면</th><th>덮이는 영역</th><th>대응</th></tr></thead>
<tbody>
<tr><td>PC 홈 피드</td><td>오른쪽 아래 재생시간 배지, 맨 아래 진행 바, 마우스를 올리면 오른쪽 위 저장·대기열 아이콘</td><td>오른쪽 아래 20%는 비워 둡니다</td></tr>
<tr><td>모바일 홈 피드</td><td>오른쪽 아래 재생시간 배지(화면이 작아 비율상 더 큼), 맨 아래 진행 바</td><td>배지 자리에 로고나 글자를 넣지 않습니다</td></tr>
<tr><td>쇼츠 플레이어</td><td>오른쪽 세로 버튼 줄(좋아요·댓글·공유), 아래쪽 채널명·설명·진행 바, 위쪽 탭 표시</td><td>세로 썸네일은 가운데와 위쪽에 핵심을 둡니다</td></tr>
<tr><td>시청 페이지</td><td>아래쪽 플레이어 컨트롤, 위쪽 제목·공유 오버레이</td><td>영상이 재생되므로 썸네일보다 덜 중요합니다</td></tr>
</tbody>
</table>
<div class="callout"><p><strong>핵심 원칙:</strong> 중요한 요소는 <strong>가운데 60%</strong> 안에, 가장 중요한 한 가지는 <strong>왼쪽 위~중앙</strong>에 두세요. 오른쪽 아래 20%는 항상 비어 있다고 생각하는 편이 안전합니다.</p></div>

<h2 id="shrink">3. 휴대폰 크기로 줄여서 1초 테스트</h2>
<p>PC에서 1280px로 편집한 썸네일은 실제로는 손바닥만 한 크기로 보입니다. 모바일 홈 피드에서 썸네일 폭은 대략 360px, 높이는 200px 남짓입니다. 그 크기에서 글자가 읽히지 않으면 클릭도 일어나지 않습니다.</p>
<ul>
<li>편집 화면을 25~30%로 축소해 보세요. 1초 안에 읽히면 통과입니다.</li>
<li>눈을 가늘게 뜨고 봤을 때 덩어리만 보인다면 글자가 너무 작습니다.</li>
<li>휴대폰을 팔 길이만큼 들어 놓고 보는 것이 가장 정확합니다.</li>
</ul>

<h2 id="shorts">4. 쇼츠 썸네일은 9:16으로 따로 만드세요</h2>
<p>쇼츠 썸네일은 2160 × 3840(9:16)을 권장하며, 최소 세로 640px입니다. 유튜브 스튜디오 <strong>데스크톱</strong>에서만 올릴 수 있고 채널 인증이 필요합니다. 세로 영상에 16:9 썸네일을 넣으면 홈·탐색·구독 피드에서는 유튜브가 자동 생성한 4:5 썸네일로 대체된다는 점도 기억해 두세요.</p>

<h2 id="checklist">5. 업로드 전 체크리스트</h2>
<ol>
<li>비율 16:9, 가로 1280px 이상인가</li>
<li>오른쪽 아래 20%에 글자·얼굴·로고가 없는가</li>
<li>모바일 크기에서 제목 역할을 하는 단어가 1초에 읽히는가</li>
<li>글자가 2줄을 넘지 않는가</li>
<li>용량이 2MB 이하인가 (모바일 업로드 대비)</li>
</ol>
<p><a href="../index.html#tool-thumb">세이프존 체커</a>에 이미지를 올리면 이 다섯 가지를 한 화면에서 확인할 수 있습니다.</p>
""",
   "faq": [
     ("유튜브 썸네일은 1280×720이면 충분한가요?",
      "업로드는 됩니다. 다만 유튜브 도움말의 권장치는 3840×2160이고, A/B 테스트에 720p 미만 썸네일이 하나라도 들어가면 실험 썸네일 전부가 480p로 축소됩니다. 여유 있게 3840×2160으로 만드는 편이 안전합니다."),
     ("재생시간 배지가 가리는 영역은 정확히 몇 픽셀인가요?",
      "유튜브가 공식 수치를 제공하지 않습니다. PC는 대략 1280×720 기준 가로 250px·세로 150px 남짓, 모바일은 비율상 조금 더 큽니다. 그래서 픽셀을 외우기보다 ‘오른쪽 아래 20%는 비운다’는 규칙이 실용적입니다."),
     ("쇼츠 썸네일은 모바일 앱에서 못 올리나요?",
      "현재 유튜브는 쇼츠 맞춤 썸네일을 스튜디오 데스크톱에서만, 인증된 채널에 한해 제공합니다. 앱에서는 영상 프레임을 고르는 방식만 됩니다."),
   ],
 },
 "en": {
   "title": "YouTube thumbnail safe zones — what the badge and buttons cover",
   "desc": "YouTube thumbnail specs (3840×2160 recommended, 640px minimum) and the areas the duration badge, progress bar and Shorts rail cover on desktop and mobile.",
   "lead": "A thumbnail is one 16:9 frame, but the visible area differs on every surface. Leave the space the duration badge and progress bar sit on empty from the start, and the text you spent an hour on will still be readable.",
   "body": """
<h2 id="spec">1. Start with the actual specs</h2>
<table>
<thead><tr><th>Item</th><th>YouTube's number</th><th>What to use</th></tr></thead>
<tbody>
<tr><td>Shape</td><td>16:9</td><td>16:9 — anything else gets cropped</td></tr>
<tr><td>Recommended resolution</td><td>3840 × 2160 px</td><td>3840 × 2160, still sharp on a TV</td></tr>
<tr><td>Minimum width</td><td>640 px</td><td>1280 px or more</td></tr>
<tr><td>Format</td><td>JPG or PNG</td><td>JPG for photos, PNG for flat text</td></tr>
<tr><td>File size</td><td>50 MB on a computer, 2 MB from the phone app</td><td>Keep under 2 MB and it uploads anywhere</td></tr>
<tr><td>A/B testing</td><td>Below 720p (1280×720), every test thumbnail is downscaled to 480p</td><td>Use 1280×720 or larger for every variant</td></tr>
</tbody>
</table>
<p>Plenty of older guides still call 1280×720 and 2 MB "the standard". YouTube's own help page now asks for <strong>3840×2160</strong>, with a 50 MB ceiling on desktop and 2 MB in the phone app. 1280×720 still uploads — but if one variant in an A/B test is under 720p, the whole experiment drops to 480p.</p>

<h2 id="covered">2. Every surface covers a different corner</h2>
<p>YouTube draws its own information on top of your image. The exact position shifts with device and version, but the broad layout has been stable for years.</p>
<table>
<thead><tr><th>Surface</th><th>Covered area</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Desktop home</td><td>Duration badge bottom-right, progress bar along the bottom, save/queue icons top-right on hover</td><td>Keep the bottom-right 20% clear</td></tr>
<tr><td>Mobile home</td><td>Duration badge bottom-right (proportionally larger), progress bar</td><td>No logo or text in that corner</td></tr>
<tr><td>Shorts player</td><td>Action rail down the right, channel name and caption along the bottom, tab label at the top</td><td>Put the point in the upper middle of a vertical frame</td></tr>
<tr><td>Watch page</td><td>Player controls bottom, title and share overlay top</td><td>Matters least: the video is playing</td></tr>
</tbody>
</table>
<div class="callout"><p><strong>Rule of thumb:</strong> everything important inside the <strong>middle 60%</strong>, the single most important thing <strong>upper-left to centre</strong>. Treat the bottom-right 20% as permanently occupied.</p></div>

<h2 id="shrink">3. Shrink it to phone size and give it one second</h2>
<p>A thumbnail edited at 1280px spends most of its life as something the size of a matchbox. In the mobile home feed the image is roughly 360 px wide and 200 px tall. If the words do not read at that size, nobody clicks.</p>
<ul>
<li>Zoom your editor out to 25–30%. If you read it in a second, it passes.</li>
<li>Squint: if you only see a smear, the text is too small.</li>
<li>Hold an actual phone at arm's length. That is the most honest test there is.</li>
</ul>

<h2 id="shorts">4. Shorts thumbnails are a separate 9:16 job</h2>
<p>Shorts thumbnails are recommended at 2160 × 3840 (9:16) with a minimum height of 640 px. They can only be added in YouTube Studio <strong>on a computer</strong>, and the channel must be verified. One more detail worth knowing: a vertical video with a 16:9 custom thumbnail is replaced by an auto-generated 4:5 thumbnail on the home, explore and subscription feeds.</p>

<h2 id="checklist">5. Pre-upload checklist</h2>
<ol>
<li>16:9 and at least 1280 px wide</li>
<li>Nothing important in the bottom-right 20%</li>
<li>The key word reads at phone size in under a second</li>
<li>No more than two lines of text</li>
<li>Under 2 MB, so it also uploads from a phone</li>
</ol>
<p>Drop the image into the <a href="../index.html#tool-thumb">safe-zone checker</a> and all five are visible at once.</p>
""",
   "faq": [
     ("Is 1280×720 still enough for a YouTube thumbnail?",
      "It uploads fine. But YouTube recommends 3840×2160, and if any variant in an A/B test is below 720p, every experiment thumbnail is downscaled to 480p. Making it at 3840×2160 gives you headroom."),
     ("Exactly how many pixels does the duration badge cover?",
      "YouTube does not publish that number. On a 1280×720 desktop thumbnail it is roughly 250 px wide by 150 px tall, a little more proportionally on mobile. That is why \"keep the bottom-right 20% clear\" is the practical rule rather than a pixel value."),
     ("Can I add a Shorts thumbnail from the phone app?",
      "Not currently. Custom Shorts thumbnails are available in Studio on a computer only, for verified channels. On the phone you can pick a frame from the video."),
   ],
 },
 "related": ["thumbnail-text-design", "ab-testing-thumbnails", "video-formats-length"],
},

# ---------------------------------------------------------------------------
{
 "slug": "thumbnail-text-design",
 "tag": {"ko": "썸네일", "en": "Thumbnail"},
 "date": "2026-12-12",
 "ko": {
   "title": "모바일에서 읽히는 썸네일 글자 디자인 — 2줄·3단 대비 규칙",
   "desc": "썸네일 글자가 휴대폰에서 사라지는 이유와 해결법. 2줄 제한, 3단 대비, 굵기와 외곽선, 얼굴과 글자의 배치를 예시와 함께 정리합니다.",
   "lead": "썸네일이 안 읽히는 이유는 대부분 디자인 감각이 아니라 크기와 대비입니다. 휴대폰에서 200px 높이로 줄어드는 이미지에 맞춰 글자를 설계하면 결과가 달라집니다.",
   "body": """
<h2 id="size">1. 200px 안에서 설계하세요</h2>
<p>PC 모니터에서 1280px짜리 썸네일을 보면 글자가 충분히 커 보입니다. 그러나 시청자의 대부분은 360px 폭, 200px 높이 남짓의 이미지를 봅니다. 이때 글자 높이가 화면 높이의 10%도 안 되면 읽히지 않습니다.</p>
<ul>
<li>가장 중요한 단어는 이미지 높이의 <strong>15~25%</strong> 크기로</li>
<li>전체 글자는 <strong>2줄, 3~5단어</strong>를 넘기지 않기</li>
<li>문장을 넣고 싶다면 그건 썸네일이 아니라 제목이 할 일입니다</li>
</ul>

<h2 id="contrast">2. 3단 대비: 배경 · 외곽선 · 글자</h2>
<p>글자가 배경에 묻히는 문제는 색을 바꾸는 것만으로는 해결되지 않습니다. 배경 밝기가 어디서든 달라지기 때문입니다. 가장 확실한 방법은 <strong>외곽선</strong>입니다.</p>
<ol>
<li><strong>배경</strong>: 어둡게 눌러 두거나, 흐리게(블러) 처리합니다.</li>
<li><strong>외곽선</strong>: 글자 두께의 6~10% 검은 테두리. 흰 글자에는 필수입니다.</li>
<li><strong>글자</strong>: 흰색 또는 노란색. 노란색은 어두운 배경에서 가장 멀리서도 눈에 들어옵니다.</li>
</ol>
<div class="callout"><p>흰 글자 + 검은 외곽선 조합은 어떤 배경 위에서도 읽힙니다. 화려한 색 조합보다 이 조합이 클릭률에 안정적입니다.</p></div>

<h2 id="font">3. 폰트는 굵기로 승부합니다</h2>
<ul>
<li>굵은 고딕(Black·ExtraBold) 계열을 쓰세요. 얇은 명조체는 축소되면 사라집니다.</li>
<li>자간을 조금 좁히면(<code>-2~-4%</code>) 덩어리로 보여 인식이 빨라집니다.</li>
<li>한 이미지에 폰트는 하나만. 강조가 필요하면 크기와 색으로 합니다.</li>
<li>이탤릭·그림자 여러 겹·그라데이션 글자는 모바일에서 뭉개집니다.</li>
</ul>

<h2 id="layout">4. 얼굴과 글자는 싸우지 않게</h2>
<p>얼굴은 시선을 끌고, 글자는 정보를 전합니다. 둘을 겹치면 둘 다 약해집니다.</p>
<table>
<thead><tr><th>구도</th><th>배치</th><th>잘 맞는 주제</th></tr></thead>
<tbody>
<tr><td>좌우 분할</td><td>얼굴 왼쪽 절반, 글자 오른쪽 절반 (오른쪽 아래는 비움)</td><td>정보·리뷰·인터뷰</td></tr>
<tr><td>상하 분할</td><td>얼굴 아래, 글자 위</td><td>스토리·감정형</td></tr>
<tr><td>배경 집중</td><td>글자만 크게, 인물 없음</td><td>제품·비교·튜토리얼</td></tr>
</tbody>
</table>
<p>어떤 구도든 오른쪽 아래 20%는 재생시간 배지가 덮습니다. 로고나 작은 텍스트를 그 자리에 두지 마세요.</p>

<h2 id="test">5. 3초 테스트</h2>
<ol>
<li>썸네일을 25%로 축소한다.</li>
<li>다른 사람에게 1초 보여 주고 무슨 내용인지 물어본다.</li>
<li>두 사람이 다른 답을 하면 글자가 아니라 메시지가 문제다. 단어를 줄인다.</li>
</ol>
<p><a href="../index.html#tool-thumb">썸네일 체커</a>에서 모바일 크기와 배지 가림 여부를 동시에 볼 수 있습니다.</p>
""",
   "faq": [
     ("썸네일 글자는 몇 자가 적당한가요?",
      "한국어 기준 10~14자, 영어 기준 4~7단어가 무난합니다. 2줄을 넘으면 모바일에서 읽는 데 2초 이상 걸려 클릭으로 이어지기 어렵습니다."),
     ("썸네일에 문장을 넣어도 되나요?",
      "짧은 구절은 괜찮지만 완전한 문장은 피하세요. 설명은 제목과 설명란이 맡고, 썸네일은 키워드 하나를 각인시키는 역할로 두는 편이 좋습니다."),
     ("얼굴이 꼭 들어가야 하나요?",
      "아닙니다. 다만 얼굴이나 눈이 있으면 시선이 먼저 가는 것은 사실입니다. 인물이 없는 주제라면 제품 사진이나 결과 화면을 크게 배치해 같은 역할을 하게 하세요."),
   ],
 },
 "en": {
   "title": "Thumbnail text that survives a phone — two lines, three levels of contrast",
   "desc": "Why thumbnail text disappears on mobile, and how to fix it: two-line limit, three-level contrast, weight and outline, and laying out a face next to text.",
   "lead": "Thumbnails fail to read because of size and contrast, not taste. Design the text for the 200-pixel-tall version people actually see and the result changes immediately.",
   "body": """
<h2 id="size">1. Design inside 200 pixels</h2>
<p>On a 27-inch monitor a 1280px thumbnail looks generous. Most of the audience sees roughly 360 px wide and 200 px tall. If your letters are less than a tenth of that height, they are decoration, not information.</p>
<ul>
<li>The single key word at <strong>15–25% of the image height</strong></li>
<li>Never more than <strong>two lines and three to five words</strong></li>
<li>If you need a sentence, that is the title's job, not the thumbnail's</li>
</ul>

<h2 id="contrast">2. Three levels: background, outline, letters</h2>
<p>Changing the text colour does not fix a weak contrast, because the background brightness changes across the frame. The reliable answer is an outline.</p>
<ol>
<li><strong>Background</strong>: darken it, or blur it back.</li>
<li><strong>Outline</strong>: a black stroke at 6–10% of the letter weight. Non-negotiable for white text.</li>
<li><strong>Letters</strong>: white or yellow. Yellow travels furthest on dark backgrounds.</li>
</ol>
<div class="callout"><p>White letters with a black outline read on any background. It is less fashionable than a colour palette and far more reliable.</p></div>

<h2 id="font">3. Win with weight, not with fonts</h2>
<ul>
<li>Black or ExtraBold sans. Thin serifs vanish when scaled down.</li>
<li>Tighten tracking slightly (<code>-2 to -4%</code>) so the words read as one block.</li>
<li>One typeface per image. For emphasis, change size and colour, not family.</li>
<li>Italics, stacked shadows and gradient text all mush together at phone size.</li>
</ul>

<h2 id="layout">4. Stop making the face fight the text</h2>
<p>A face pulls the eye, text delivers the information. Overlap them and both lose.</p>
<table>
<thead><tr><th>Layout</th><th>Placement</th><th>Works for</th></tr></thead>
<tbody>
<tr><td>Split left / right</td><td>Face on the left half, text on the right (keep bottom-right clear)</td><td>Explainers, reviews, interviews</td></tr>
<tr><td>Split top / bottom</td><td>Face low, text high</td><td>Story and emotion</td></tr>
<tr><td>Object hero</td><td>Text large, no person</td><td>Products, comparisons, tutorials</td></tr>
</tbody>
</table>
<p>Whatever the layout, the bottom-right 20% belongs to the duration badge. No logo, no small print there.</p>

<h2 id="test">5. The three-second test</h2>
<ol>
<li>Scale the thumbnail to 25%.</li>
<li>Show it to someone for one second and ask what it is about.</li>
<li>If two people answer differently, the problem is the message, not the font. Cut words.</li>
</ol>
<p>The <a href="../index.html#tool-thumb">thumbnail checker</a> shows mobile size and badge coverage side by side.</p>
""",
   "faq": [
     ("How many characters should a thumbnail have?",
      "About 10–14 Korean characters, or four to seven English words. Past two lines, reading takes more than two seconds and the click rarely happens."),
     ("Can a thumbnail contain a full sentence?",
      "Short phrases are fine; complete sentences are not. Let the title and description explain, and keep the thumbnail to one imprinted keyword."),
     ("Does a thumbnail need a face?",
      "No. But eyes and faces do attract attention first. Without a person, give a product shot or a result screen the same visual weight."),
   ],
 },
 "related": ["thumbnail-safe-zones", "youtube-title-ctr", "ab-testing-thumbnails"],
},

# ---------------------------------------------------------------------------
{
 "slug": "youtube-title-ctr",
 "tag": {"ko": "제목", "en": "Title"},
 "date": "2026-12-12",
 "ko": {
   "title": "유튜브 제목 CTR 높이는 법 — 공식 4요소와 금지 패턴",
   "desc": "잘리는 지점을 고려한 제목 설계, 숫자·질문·호기심 갭을 쓰는 순서, 클릭베이트가 역효과인 이유, 100자 한도와 A/B 테스트 활용법.",
   "lead": "제목은 검색어가 아니라 약속입니다. 무엇을 얻을지 18자 안에 말하고, 끝까지 남겨 두는 것이 클릭을 만듭니다.",
   "body": """
<h2 id="cut">1. 유튜브는 잘림 지점을 알려 주지 않습니다</h2>
<p>“50자에서 잘린다”는 말이 널리 퍼져 있지만 유튜브는 공식 수치를 발표하지 않습니다. 기기·화면·글자 폭에 따라 다르고, 유튜브 도움말도 “가장 중요한 단어를 앞에 두라”고만 안내합니다. 그래서 실무 기준은 이렇게 잡습니다.</p>
<ul>
<li>제목 한도는 <strong>100자</strong> (특수문자 <code>&lt;</code> <code>&gt;</code> 사용 불가)</li>
<li>휴대폰에서 두 줄로 보이는 구간은 한국어 <strong>40~50자</strong>, 영어 <strong>55~60자</strong> 정도</li>
<li>가장 중요한 정보는 <strong>앞 18~25자</strong> 안에</li>
</ul>

<h2 id="formula">2. 공식: 누구 → 긴장 → 보상</h2>
<p>어떤 주제든 세 조각으로 나눠 보면 약한 부분이 보입니다.</p>
<table>
<thead><tr><th>조각</th><th>하는 일</th><th>예</th></tr></thead>
<tbody>
<tr><td>누구 / 상황</td><td>내 이야기라는 신호</td><td>휠체어로 처음 혼자 지하철 탄 날</td></tr>
<tr><td>긴장</td><td>손실·실수·의외성</td><td>아무도 알려 주지 않던 3가지</td></tr>
<tr><td>보상</td><td>얻어 갈 것</td><td>지하철 탈 때 꼭 알아야 할 것</td></tr>
</tbody>
</table>
<p>합치면 “휠체어로 처음 혼자 지하철 탄 날, 아무도 알려 주지 않던 3가지”. 세 조각이 다 들어 있고, 앞부분에 상황이 있어 잘려도 의미가 남습니다.</p>

<h2 id="elements">3. 실제로 점수를 올리는 요소</h2>
<ol>
<li><strong>숫자</strong>: “3가지”, “7일”, “1,000원”. 구체성은 신뢰를 만듭니다.</li>
<li><strong>질문</strong>: “~하면 왜 안 될까?”는 시선을 멈춥니다. 남발하면 피곤해집니다.</li>
<li><strong>호기심 갭</strong>: 결과는 말하되 이유는 남겨 두기. “결론부터 말하면 사면 안 됩니다 — 이유는 3번째에”.</li>
<li><strong>감정 단어 하나</strong>: 실수, 후회, 반전, 손해. 두 개 이상은 과장으로 읽힙니다.</li>
<li><strong>라벨</strong>: <code>[쇼츠]</code> <code>(실화)</code> 같은 앞머리 표시는 시리즈 인식을 만듭니다.</li>
</ol>

<h2 id="bait">4. 클릭베이트는 왜 손해인가</h2>
<p>제목이 약속한 것을 영상이 주지 않으면 시청자는 30초 안에 나갑니다. 유튜브는 클릭률과 시청 지속을 함께 보므로, 클릭만 올리고 지속을 떨어뜨리는 제목은 결국 노출이 줄어듭니다. 안전한 선은 <strong>“과장하지 않고, 다 말하지 않기”</strong>입니다.</p>
<div class="callout"><p>확인해 보세요. 그 제목을 그대로 읽었을 때 영상에서 실제로 그 이야기를 하나요? 아니라면 지금 고치세요.</p></div>

<h2 id="test">5. 한 번에 하나만 바꿔 테스트</h2>
<p>유튜브 스튜디오의 Test &amp; Compare로 제목을 최대 3개까지 비교할 수 있습니다(데스크톱, 고급 기능 필요, 쇼츠 제외). 숫자 유무 / 질문형 여부 / 라벨 유무처럼 <strong>한 가지 변수만</strong> 다르게 해야 결과를 읽을 수 있습니다.</p>
<p><a href="../index.html#tool-title">제목 CTR 체크기</a>에서 잘림 위치와 항목별 점수를 먼저 확인해 보세요.</p>
""",
   "faq": [
     ("유튜브 제목은 몇 자까지 쓸 수 있나요?",
      "100자까지 가능하고 < > 두 문자는 쓸 수 없습니다. 다만 100자를 다 쓰는 제목은 대개 모바일에서 잘리므로, 앞 18~25자에 핵심을 두는 것이 실용적입니다."),
     ("제목에 이모지를 넣어도 되나요?",
      "가능하지만 남용하면 저가형 광고처럼 보입니다. 0~1개, 의미가 있을 때만 쓰세요. 이모지가 잘림 지점을 앞당기기도 합니다."),
     ("제목을 나중에 바꾸면 손해인가요?",
      "아닙니다. 업로드 후 2~4주 뒤 클릭률이 낮다면 제목과 썸네일을 바꾸는 것이 정상적인 운영입니다. 오래된 영상부터 테스트하는 것이 안전합니다."),
   ],
 },
 "en": {
   "title": "Titles that earn the click — a four-part formula and the traps",
   "desc": "How to write a YouTube title that survives truncation: numbers, questions and curiosity gaps in the right order, why clickbait backfires, the 100-character limit and A/B testing.",
   "lead": "A title is not a keyword, it is a promise. Say what the viewer gets inside the first 18 characters, and leave something for the end.",
   "body": """
<h2 id="cut">1. YouTube does not publish a cut-off point</h2>
<p>“Titles get cut at 50 characters” is repeated everywhere, but YouTube has never published that number. It depends on the device, the surface and the width of the letters, and YouTube's own guidance is simply to put the most important words first. So work with these working numbers instead:</p>
<ul>
<li>The hard limit is <strong>100 characters</strong> (no <code>&lt;</code> or <code>&gt;</code>)</li>
<li>Two lines on a phone is roughly <strong>40–50 Korean characters</strong> or <strong>55–60 English characters</strong></li>
<li>The most important information belongs in the <strong>first 18–25 characters</strong></li>
</ul>

<h2 id="formula">2. The formula: who → tension → payoff</h2>
<p>Split any title into three pieces and the weak part becomes obvious.</p>
<table>
<thead><tr><th>Piece</th><th>What it does</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Who / situation</td><td>Signals "this is about me"</td><td>The day I took the subway alone in a wheelchair</td></tr>
<tr><td>Tension</td><td>Loss, mistake, surprise</td><td>three things nobody told me</td></tr>
<tr><td>Payoff</td><td>What you leave with</td><td>what to know before you try it</td></tr>
</tbody>
</table>
<p>Together: “The day I took the subway alone in a wheelchair — three things nobody told me.” All three pieces are there, and the situation comes first, so truncation does not kill the meaning.</p>

<h2 id="elements">3. What actually moves the number</h2>
<ol>
<li><strong>Numbers</strong>: “3 ways”, “7 days”, “$100”. Specificity reads as honesty.</li>
<li><strong>Questions</strong>: “Why does this keep failing?” stops the scroll. Two in a row is exhausting.</li>
<li><strong>Curiosity gap</strong>: give the result, withhold the reason. “The short answer is don't buy it — reason three is the one that matters.”</li>
<li><strong>One emotional word</strong>: mistake, regret, actually, wrong. Two reads as shouting.</li>
<li><strong>A label</strong>: <code>[Shorts]</code> or <code>(True story)</code> up front builds series recognition.</li>
</ol>

<h2 id="bait">4. Why clickbait costs you</h2>
<p>When the video does not deliver what the title promised, the viewer leaves inside thirty seconds. YouTube weighs click-through and watch time together, so a title that buys clicks and loses retention ends up with fewer impressions. The safe line is <strong>exaggerate nothing, reveal nothing completely</strong>.</p>
<div class="callout"><p>Read your title back. Does the video actually do that? If not, fix it now.</p></div>

<h2 id="test">5. Change one thing at a time</h2>
<p>Test &amp; Compare in YouTube Studio lets you try up to three titles or thumbnails (desktop, advanced features, not Shorts). Vary <strong>one element</strong> — a number, a question, a label — or you will not know what won.</p>
<p>Check truncation and the factor breakdown in the <a href="../index.html#tool-title">title CTR checker</a> first.</p>
""",
   "faq": [
     ("How many characters can a YouTube title have?",
      "Up to 100, and the characters < and > are not allowed. Most 100-character titles get cut on mobile, so put the point in the first 18–25 characters."),
     ("Should I use emoji in titles?",
      "It works, but overuse looks like cheap advertising. Zero or one, only when it carries meaning — and remember an emoji can push the cut-off earlier."),
     ("Does changing a title later hurt the video?",
      "No. If click-through is low two to four weeks after publishing, changing the title and thumbnail is normal operation. Start with older videos to limit the risk."),
   ],
 },
 "related": ["thumbnail-text-design", "youtube-seo-basics", "ab-testing-thumbnails"],
},

# ---------------------------------------------------------------------------
{
 "slug": "shorts-hook-first-3-seconds",
 "tag": {"ko": "쇼츠", "en": "Shorts"},
 "date": "2026-12-12",
 "ko": {
   "title": "쇼츠 첫 3초 후킹 5공식 — 넘기기 전에 붙잡는 법",
   "desc": "쇼츠에서 사람이 넘어가는 3초를 붙잡는 다섯 가지 오프닝 공식과 예시. 인트로를 버리고 결과부터 보여 주는 구성법.",
   "lead": "쇼츠에서 인사하는 순간 3초가 지나갑니다. 첫 문장이 결과이거나, 숫자이거나, 예고여야 합니다.",
   "body": """
<h2 id="why">1. 3초는 길지 않습니다</h2>
<p>쇼츠 피드에서 시청자는 손가락을 화면 위에 올려 둔 채 판단합니다. 첫 프레임과 첫 문장이 “이건 내 이야기다”라고 말하지 못하면 다음 영상으로 넘어갑니다. 그래서 오프닝은 <strong>정보가 아니라 판단 재료</strong>여야 합니다.</p>
<div class="callout"><p>“안녕하세요, 오늘은 ~에 대해 알아보겠습니다”로 시작하는 쇼츠는 거의 예외 없이 3초 안에 이탈합니다. 이 문장을 지우는 것만으로도 지표가 달라집니다.</p></div>

<h2 id="five">2. 다섯 가지 공식</h2>
<h3>① 결과 먼저</h3>
<p>과정을 설명하기 전에 완성된 모습을 1초 보여 줍니다. “이렇게 됩니다 → 어떻게 했는지 3단계”.</p>
<h3>② 숫자로 시작</h3>
<p>“3가지만 기억하세요”, “7일 만에”, “10명 중 9명이 틀립니다”. 숫자는 구체성과 약속을 동시에 만듭니다.</p>
<h3>③ 반전 예고</h3>
<p>“결론은 사면 안 됩니다”처럼 기대를 뒤집는 한 문장. 본론에서 이유를 줍니다.</p>
<h3>④ 금기 선언</h3>
<p>“이렇게 하면 조회수가 안 나옵니다” — 부정형은 위험을 알려 주므로 시선이 멈춥니다.</p>
<h3>⑤ 질문 던지기</h3>
<p>“왜 같은 영상인데 조회수가 10배 차이날까요?” 시청자도 궁금했던 것을 대신 물어봅니다.</p>

<h2 id="frame">3. 첫 프레임에 세 가지를 동시에</h2>
<table>
<thead><tr><th>요소</th><th>첫 1초에 할 일</th></tr></thead>
<tbody>
<tr><td>화면</td><td>얼굴 클로즈업 또는 결과 장면. 움직임이 있어야 합니다</td></tr>
<tr><td>소리</td><td>첫 단어를 0.3초 안에. 무음 구간으로 시작하지 않습니다</td></tr>
<tr><td>글자</td><td>핵심 단어 한 줄을 화면 중앙 위쪽에 크게</td></tr>
</tbody>
</table>
<p>세 가지가 동시에 들어오면 뇌는 “정보가 있다”고 판단하고 손가락을 멈춥니다. 하나라도 빠지면 그만큼 약해집니다.</p>

<h2 id="length">4. 첫 3초 다음, 첫 10초</h2>
<ol>
<li>0~3초: 후킹 한 문장 + 화면 변화</li>
<li>3~7초: 왜 그런지 한 줄 (근거·사례)</li>
<li>7~10초: “마지막 하나가 제일 중요합니다” 같은 예고</li>
</ol>
<p>3초만 잡고 늘어지면 시청자는 10초에서 나갑니다. 3초는 문을 여는 열쇠이고, 10초는 들어오게 하는 손짓입니다.</p>

<h2 id="test">5. 대본 길이까지 함께 보기</h2>
<p>후킹이 길면 그 자체로 실패합니다. 첫 문장은 한국어 25자, 영어 12단어를 넘기지 마세요. <a href="../index.html#tool-script">쇼츠 대본 계산기</a>에 대본을 넣으면 3초 지점이 어디인지 자막 컷으로 바로 확인할 수 있습니다.</p>
""",
   "faq": [
     ("쇼츠에서 인사말은 정말 안 되나요?",
      "첫 3초에 인사만 하면 그 3초를 아무 정보 없이 쓰는 셈입니다. 인사는 빼고, 채널 소개는 영상 끝이나 고정 댓글로 옮기세요."),
     ("첫 문장은 몇 자가 적당한가요?",
      "한국어 20~25자, 영어 10~14단어면 3초 안에 낭독됩니다. 그보다 길면 후킹이 아니라 설명이 됩니다."),
     ("쇼츠도 첫 3초가 지나면 끝인가요?",
      "아닙니다. 3초를 넘겼다면 7~10초 지점에서 한 번 더 붙잡아야 합니다. 짧은 예고(“마지막이 제일 중요합니다”)가 그 역할을 합니다."),
   ],
 },
 "en": {
   "title": "Five hooks for the first three seconds of a Short",
   "desc": "Five opening formulas that stop the swipe in a YouTube Short, with examples: result first, a number, a reversal, a prohibition, a question.",
   "lead": "Say hello in a Short and three seconds are gone. The first line has to be a result, a number, or a promise.",
   "body": """
<h2 id="why">1. Three seconds is not long</h2>
<p>In the Shorts feed the viewer decides with a thumb already resting on the screen. If the first frame and the first sentence do not say “this is about me”, the next video starts. The opening is <strong>evidence, not introduction</strong>.</p>
<div class="callout"><p>“Hi everyone, today we're going to talk about…” loses almost every time. Deleting that sentence alone changes your numbers.</p></div>

<h2 id="five">2. Five formulas</h2>
<h3>1. Result first</h3>
<p>Show the finished thing for a second, then explain. “This is what it looks like — here is how, in three steps.”</p>
<h3>2. Open with a number</h3>
<p>“Three things”, “seven days”, “nine out of ten get this wrong”. A number is both specific and a promise.</p>
<h3>3. Reversal</h3>
<p>“The short answer is don't buy it.” Flip the expectation, then earn it in the body.</p>
<h3>4. Prohibition</h3>
<p>“Do this and your views die.” Negative framing signals risk, and risk stops the thumb.</p>
<h3>5. Ask the question they already had</h3>
<p>“Why does the same video get ten times the views?” Ask it for them.</p>

<h2 id="frame">3. Three signals in the first frame</h2>
<table>
<thead><tr><th>Element</th><th>What it does in second one</th></tr></thead>
<tbody>
<tr><td>Picture</td><td>A face close-up or the result. It has to move</td></tr>
<tr><td>Sound</td><td>First word within 0.3s. Never open on silence</td></tr>
<tr><td>Text</td><td>One key word, large, upper centre</td></tr>
</tbody>
</table>
<p>All three at once tell the brain there is information here. Miss one and the hook weakens by that much.</p>

<h2 id="length">4. After three seconds, the first ten</h2>
<ol>
<li>0–3s: one hook line, plus a change on screen</li>
<li>3–7s: one line of evidence — a reason, an example</li>
<li>7–10s: a promise, “the last one is the one that matters”</li>
</ol>
<p>A hook that opens the door and then stalls loses people at ten seconds. Three seconds opens the door; ten seconds invites them in.</p>

<h2 id="test">5. Watch the script length while you do it</h2>
<p>A hook that runs long has already failed. Keep the first sentence under 25 Korean characters or 12 English words. Paste the script into the <a href="../index.html#tool-script">Shorts script timer</a> and the caption chunks show exactly where second three lands.</p>
""",
   "faq": [
     ("Is a greeting really that bad in a Short?",
      "A greeting in the first three seconds spends them on nothing. Drop it and move the channel introduction to the end card or a pinned comment."),
     ("How long should the first sentence be?",
      "20–25 Korean characters or 10–14 English words reads in about three seconds. Longer than that is an explanation, not a hook."),
     ("Is a Short finished after three seconds?",
      "No. Once past three seconds, you need a second catch around the seven-to-ten second mark. A short promise does that job."),
   ],
 },
 "related": ["shorts-caption-timing", "youtube-title-ctr", "retention-editing"],
},

# ---------------------------------------------------------------------------
{
 "slug": "shorts-caption-timing",
 "tag": {"ko": "쇼츠", "en": "Shorts"},
 "date": "2026-12-12",
 "ko": {
   "title": "쇼츠 자막 길이와 타이밍 — 한 줄 15~20자, 초당 글자수 계산",
   "desc": "쇼츠 자막이 읽히는 길이와 노출 시간 계산법. 한 줄 15~20자 규칙, 끊는 위치, 하단 UI를 피하는 배치, SRT로 내보내는 방법.",
   "lead": "자막은 읽는 속도로 설계해야 합니다. 예쁘게 나눈 자막도 사람이 읽을 시간이 없으면 아무 일도 하지 않습니다.",
   "body": """
<h2 id="length">1. 한 줄 15~20자</h2>
<p>휴대폰 세로 화면에서 한글 자막은 <strong>한 줄 15~20자</strong>가 읽기 좋습니다. 영어는 <strong>32~42자(6~8단어)</strong>가 비슷한 체감입니다. 이 범위를 넘으면 눈이 다음 줄을 찾느라 화면의 내용을 놓칩니다.</p>
<table>
<thead><tr><th>언어</th><th>한 줄 권장</th><th>최대</th></tr></thead>
<tbody>
<tr><td>한국어</td><td>15~18자</td><td>20자</td></tr>
<tr><td>영어</td><td>32~38자</td><td>42자</td></tr>
</tbody>
</table>

<h2 id="time">2. 노출 시간은 글자 수로 계산합니다</h2>
<p>성인은 1초에 한글 기준 12~18자를 읽습니다. 자막이 화면에 머무는 시간은 <strong>글자 수 ÷ 14</strong>초를 기준으로 잡고, 최소 0.6초는 보장하세요.</p>
<ul>
<li>15자 자막 → 약 1.1초</li>
<li>20자 자막 → 약 1.4초</li>
<li>5자 자막 → 0.6초 (최소값)</li>
</ul>
<p>낭독이 빠른 쇼츠라면 화면에 두 줄을 동시에 띄우기보다, 한 줄씩 빠르게 교체하는 편이 읽힙니다.</p>

<h2 id="break">3. 끊는 위치가 절반입니다</h2>
<p>의미 단위로 끊어야 합니다. 조사·어미 앞에서 끊으면 눈이 걸립니다.</p>
<ul>
<li>좋음: “첫 3초에 / 사람을 붙잡아야 / 합니다”</li>
<li>나쁨: “첫 3초에 사람을 붙 / 잡아야 합니다”</li>
<li>좋음: “Show the result / before the reason”</li>
<li>나쁨: “Show the result before / the reason”</li>
</ul>
<p>쉼표·마침표·접속어에서 먼저 끊고, 그래도 길면 어절 단위로 자릅니다.</p>

<h2 id="place">4. 위치: 하단 20%는 비워 두세요</h2>
<p>쇼츠 플레이어는 아래쪽에 채널명·설명·진행 바, 오른쪽에 버튼 줄을 얹습니다. 자막을 화면 맨 아래에 붙이면 UI와 겹칩니다.</p>
<ul>
<li>세로 화면 기준 <strong>아래에서 25~45%</strong> 지점에 자막 중심을 둡니다</li>
<li>오른쪽 20%는 버튼 자리이므로 자막을 오른쪽 정렬하지 않습니다</li>
<li>얼굴이 있을 때는 턱 아래, 눈높이를 피합니다</li>
</ul>

<h2 id="style">5. 스타일은 세 가지만</h2>
<ol>
<li>굵은 고딕, 흰색 글자 + 검은 외곽선(또는 반투명 박스)</li>
<li>한 줄에 강조 색은 하나. 숫자나 핵심 단어에만</li>
<li>등장 애니메이션은 0.1~0.2초 이내. 길면 읽기를 방해합니다</li>
</ol>
<p><a href="../index.html#tool-script">쇼츠 대본 계산기</a>는 대본을 15~20자 단위로 끊고 타임코드를 붙여 SRT로 내려받게 해 줍니다.</p>
""",
   "faq": [
     ("쇼츠 자막은 한 줄에 몇 자가 좋나요?",
      "한국어 15~18자, 영어 32~38자가 읽기 좋습니다. 20자(영어 42자)를 넘으면 화면을 보지 못하고 자막만 읽게 됩니다."),
     ("자막 노출 시간은 어떻게 정하나요?",
      "글자 수를 14로 나눈 값을 기준으로 하고 최소 0.6초를 보장하세요. 15자면 약 1.1초, 20자면 약 1.4초입니다."),
     ("자막을 화면 맨 아래에 두면 안 되나요?",
      "쇼츠는 아래쪽 20%를 채널명·설명·진행 바로 가립니다. 화면 아래에서 25~45% 지점에 두는 것이 안전합니다."),
   ],
 },
 "en": {
   "title": "Caption length and timing for Shorts — 15–20 characters a line",
   "desc": "How long a Shorts caption should be and how long it stays on screen: the 15–20 character rule, where to break lines, avoiding the bottom UI, and exporting an SRT.",
   "lead": "Captions have to be designed around reading speed. Beautifully split lines nobody has time to read do nothing at all.",
   "body": """
<h2 id="length">1. Fifteen to twenty characters a line</h2>
<p>On a vertical phone screen, Korean captions read best at <strong>15–20 characters per line</strong>. English lands in the same place at <strong>32–42 characters (six to eight words)</strong>. Past that, the eye is busy finding the next line and misses what is on screen.</p>
<table>
<thead><tr><th>Language</th><th>Comfortable</th><th>Maximum</th></tr></thead>
<tbody>
<tr><td>Korean</td><td>15–18 characters</td><td>20</td></tr>
<tr><td>English</td><td>32–38 characters</td><td>42</td></tr>
</tbody>
</table>

<h2 id="time">2. Screen time comes from character count</h2>
<p>Adults read roughly 12–18 Korean characters per second. Set the on-screen time at <strong>characters ÷ 14</strong>, with a floor of 0.6 seconds.</p>
<ul>
<li>15 characters → about 1.1s</li>
<li>20 characters → about 1.4s</li>
<li>5 characters → 0.6s, the floor</li>
</ul>
<p>In a fast Short, swapping one line quickly reads better than stacking two at once.</p>

<h2 id="break">3. Where you break is half the job</h2>
<p>Break at meaning boundaries. Cutting in the middle of a word or a phrase makes the eye stumble.</p>
<ul>
<li>Good: “Show the result / before the reason”</li>
<li>Bad: “Show the result before / the reason”</li>
<li>Korean: break before particles and verb endings, not inside them</li>
</ul>
<p>Break at commas, full stops and conjunctions first; only then split at phrase level.</p>

<h2 id="place">4. Placement: leave the bottom 20% alone</h2>
<p>The Shorts player draws the channel name, caption and progress bar along the bottom, and the action buttons down the right. Captions pinned to the very bottom collide with all of it.</p>
<ul>
<li>Put the caption centre <strong>25–45% up from the bottom</strong></li>
<li>The right 20% belongs to the buttons — do not right-align captions</li>
<li>With a face on screen, sit below the chin and away from eye level</li>
</ul>

<h2 id="style">5. Three style rules, no more</h2>
<ol>
<li>Bold sans, white letters with a black outline or a translucent box</li>
<li>One accent colour per line, only on the number or the key word</li>
<li>Entrance animation under 0.1–0.2s. Longer fights the reading</li>
</ol>
<p>The <a href="../index.html#tool-script">Shorts script timer</a> splits a script at 15–20 characters, timecodes it and exports an SRT.</p>
""",
   "faq": [
     ("How many characters per caption line in a Short?",
      "15–18 Korean characters or 32–38 English characters. Past 20 (42 in English) viewers read the caption instead of watching the video."),
     ("How long should each caption stay on screen?",
      "Character count divided by 14, with a 0.6 second floor. Fifteen characters is roughly 1.1 seconds; twenty is roughly 1.4."),
     ("Can captions sit at the very bottom?",
      "The bottom 20% of a Short is covered by the channel name, description and progress bar. Place captions 25–45% up from the bottom instead."),
   ],
 },
 "related": ["shorts-hook-first-3-seconds", "retention-editing", "video-formats-length"],
},

]
