# -*- coding: utf-8 -*-
"""Guide content, part 2 (guides 6-10). Rendered by build.py."""

GUIDES_B = [

# ---------------------------------------------------------------------------
{
 "slug": "retention-editing",
 "tag": {"ko": "편집", "en": "Editing"},
 "date": "2026-12-12",
 "ko": {
   "title": "시청 지속시간 올리는 편집 — 3~5초 컷 리듬과 패턴 인터럽트",
   "desc": "유튜브 시청 지속시간을 끌어올리는 편집 원칙. 컷 길이, 줌 펀치, 컷어웨이, 10초 단위 예고, 루프 엔딩을 실제 순서로 정리합니다.",
   "lead": "사람이 나가는 지점은 대개 내용이 아니라 리듬입니다. 같은 대본도 컷과 소리를 어떻게 배치하느냐에 따라 30초와 3분이 갈립니다.",
   "body": """
<h2 id="rhythm">1. 컷은 3~5초, 정지는 8초를 넘기지 않기</h2>
<p>화면이 8초 이상 완전히 멈춰 있으면 시청자는 “새 정보가 없다”고 판단합니다. 반대로 너무 잦은 컷은 피로를 만듭니다.</p>
<ul>
<li>정보·설명 구간: 컷 3~5초</li>
<li>감정·사연 구간: 컷 6~8초 (음악과 표정을 보여 줄 시간)</li>
<li>한 장면이 8초를 넘으면 줌·패닝으로 최소한의 움직임을 넣습니다</li>
</ul>

<h2 id="pattern">2. 패턴 인터럽트 다섯 가지</h2>
<p>같은 리듬이 반복되면 뇌가 “예측 가능하다”고 느끼고 이탈합니다. 30~60초마다 한 번씩 리듬을 깨 주세요.</p>
<table>
<thead><tr><th>장치</th><th>방법</th><th>적합한 곳</th></tr></thead>
<tbody>
<tr><td>컷어웨이</td><td>말과 관련된 다른 화면 1~2초</td><td>설명 중간</td></tr>
<tr><td>줌 펀치</td><td>같은 화면을 5~10% 확대</td><td>강조 문장</td></tr>
<tr><td>자막 이동</td><td>위치·색을 한 번 바꿈</td><td>숫자·결론</td></tr>
<tr><td>효과음</td><td>짧은 전환음(0.2초)</td><td>챕터 전환</td></tr>
<tr><td>무음 한 박자</td><td>0.3초 정적</td><td>반전 직전</td></tr>
</tbody>
</table>
<p>다섯 개를 다 쓸 필요는 없습니다. 두세 개를 규칙적으로 쓰는 편이 산만한 것보다 낫습니다.</p>

<h2 id="first30">3. 첫 30초 구성</h2>
<ol>
<li><strong>0~3초</strong>: 결론 또는 가장 센 장면 (썸네일이 약속한 것)</li>
<li><strong>3~10초</strong>: 왜 이 이야기가 필요한지 한 줄</li>
<li><strong>10~20초</strong>: 목차 — “세 가지를 말합니다”</li>
<li><strong>20~30초</strong>: 첫 번째 근거로 바로 진입</li>
</ol>
<div class="callout"><p>인트로 영상, 채널 소개, 긴 자기소개는 지속시간을 가장 많이 깎는 구간입니다. 필요하면 영상 끝으로 옮기세요.</p></div>

<h2 id="middle">4. 중간 이탈을 막는 예고</h2>
<p>긴 영상에서 시청자가 나가는 지점은 대개 “다음에 뭐가 나오는지 모를 때”입니다. 다음 챕터를 짧게 예고하면 한 번 더 머뭅니다.</p>
<ul>
<li>“두 번째보다 세 번째가 더 중요합니다”</li>
<li>“이 부분은 30초만 참으면 됩니다”</li>
<li>“마지막에 실제 사례 하나 남겨 뒀습니다”</li>
</ul>

<h2 id="loop">5. 쇼츠는 루프로 끝내기</h2>
<p>쇼츠는 끝까지 본 뒤 다시 처음으로 돌아가면 재시청으로 집계됩니다. 마지막 문장을 첫 문장과 이어지게 만들면 자연스러운 루프가 생깁니다.</p>
<p>대본의 길이와 자막 타이밍은 <a href="../index.html#tool-script">쇼츠 대본 계산기</a>로 확인하세요. 컷 리듬을 설계할 때 초 단위가 보이면 훨씬 정확해집니다.</p>
""",
   "faq": [
     ("컷은 몇 초가 적당한가요?",
      "정보 구간은 3~5초, 감정 구간은 6~8초가 무난합니다. 8초 이상 정지 화면이 이어지면 이탈이 늘어납니다."),
     ("자주 자르면 산만하지 않나요?",
      "컷 자체보다 리듬의 변화가 중요합니다. 같은 길이로 계속 자르면 오히려 기계적으로 느껴지므로, 30~60초마다 길이를 한 번씩 바꿔 주세요."),
     ("쇼츠에서 루프는 정말 효과가 있나요?",
      "끝과 시작이 자연스럽게 이어지면 다시 보는 시청자가 생기고, 그만큼 평균 시청 시간이 올라갑니다. 억지로 붙이면 어색해지므로 문장을 미리 설계하세요."),
   ],
 },
 "en": {
   "title": "Editing for watch time — three-second cuts and pattern interrupts",
   "desc": "Editing rules that lift YouTube watch time: cut length, zoom punches, cutaways, ten-second promises and loop endings, in the order you actually edit.",
   "lead": "People leave because of rhythm, not subject matter. The same script runs thirty seconds or three minutes depending on where the cuts and sounds land.",
   "body": """
<h2 id="rhythm">1. Cut every three to five seconds; never freeze for eight</h2>
<p>When the picture is completely still for more than eight seconds, the viewer concludes there is no new information. Too many cuts, though, is its own kind of fatigue.</p>
<ul>
<li>Explaining: a cut every 3–5 seconds</li>
<li>Emotion or story: 6–8 seconds, time to see a face and hear the music</li>
<li>Any shot past eight seconds gets a slow zoom or pan</li>
</ul>

<h2 id="pattern">2. Five pattern interrupts</h2>
<p>Repeated rhythm becomes predictable, and predictable means exit. Break it once every thirty to sixty seconds.</p>
<table>
<thead><tr><th>Device</th><th>How</th><th>Where</th></tr></thead>
<tbody>
<tr><td>Cutaway</td><td>One or two seconds of related picture</td><td>Mid-explanation</td></tr>
<tr><td>Zoom punch</td><td>Scale the same shot 5–10%</td><td>An emphasised line</td></tr>
<tr><td>Caption move</td><td>Change position or colour once</td><td>Numbers, conclusions</td></tr>
<tr><td>Sound effect</td><td>A 0.2s transition</td><td>Chapter changes</td></tr>
<tr><td>Half-beat of silence</td><td>0.3s of nothing</td><td>Just before a reveal</td></tr>
</tbody>
</table>
<p>You do not need all five. Two or three used consistently beat five used randomly.</p>

<h2 id="first30">3. The first thirty seconds</h2>
<ol>
<li><strong>0–3s</strong>: the conclusion, or the strongest shot — what the thumbnail promised</li>
<li><strong>3–10s</strong>: one line on why this matters</li>
<li><strong>10–20s</strong>: the map — “here are the three things”</li>
<li><strong>20–30s</strong>: straight into the first piece of evidence</li>
</ol>
<div class="callout"><p>A title sequence, channel intro and long self-introduction are the most expensive seconds you own. Move them to the end if you need them at all.</p></div>

<h2 id="middle">4. Promises that hold people through the middle</h2>
<p>Viewers leave long videos when they cannot tell what comes next. A one-line promise buys you the next chapter.</p>
<ul>
<li>“The third one matters more than the second”</li>
<li>“Give this part thirty seconds”</li>
<li>“There is a real case at the end”</li>
</ul>

<h2 id="loop">5. End a Short on a loop</h2>
<p>A Short watched to the end and restarted counts as a rewatch. Write the last line so it feeds the first and the loop feels natural rather than forced.</p>
<p>Check script length and caption timing with the <a href="../index.html#tool-script">Shorts script timer</a> — designing rhythm is far more precise when you can see the seconds.</p>
""",
   "faq": [
     ("How long should each cut be?",
      "Three to five seconds for explanation, six to eight for emotion. A completely static shot for more than eight seconds increases drop-off."),
     ("Does cutting often not feel frantic?",
      "Rhythm variation matters more than cut count. Cutting at exactly the same length feels mechanical — change the length once every thirty to sixty seconds."),
     ("Do loop endings really work on Shorts?",
      "When the end genuinely feeds the start, some viewers rewatch, and average view duration rises. Forced loops feel awkward, so design the lines in advance."),
   ],
 },
 "related": ["shorts-hook-first-3-seconds", "shorts-caption-timing", "youtube-seo-basics"],
},

# ---------------------------------------------------------------------------
{
 "slug": "youtube-seo-basics",
 "tag": {"ko": "SEO", "en": "SEO"},
 "date": "2026-12-12",
 "ko": {
   "title": "유튜브 SEO 기초 — 제목·설명·태그·챕터를 쓰는 순서",
   "desc": "유튜브 검색과 추천에 실제로 영향을 주는 순서대로 정리한 SEO 실무. 설명란 첫 2줄, 챕터 조건, 해시태그 규칙, 자막 파일 활용.",
   "lead": "유튜브 SEO의 대부분은 검색어가 아니라 클릭률과 시청 지속에서 결정됩니다. 그 위에 얹는 최소한의 텍스트 작업을 정리했습니다.",
   "body": """
<h2 id="order">1. 우선순위를 먼저 정합니다</h2>
<ol>
<li><strong>썸네일과 제목</strong> — 노출 대비 클릭을 결정합니다. 여기에 시간의 70%를 쓰세요.</li>
<li><strong>첫 30초</strong> — 클릭 이후의 지속시간을 결정합니다.</li>
<li><strong>설명란·챕터·자막</strong> — 검색과 재시청을 돕습니다.</li>
<li><strong>태그</strong> — 마지막. 오타 대응과 오분류 방지 정도의 역할입니다.</li>
</ol>

<h2 id="desc">2. 설명란: 첫 두 줄이 전부입니다</h2>
<p>설명은 5,000자까지 쓸 수 있지만, 접혀 있기 전에 보이는 것은 첫 두 줄입니다. 여기에 영상이 무엇이고 누구에게 필요한지를 키워드와 함께 적으세요.</p>
<ul>
<li>1줄: 영상이 주는 결론 한 문장</li>
<li>2줄: 대상과 상황 (“쇼츠를 처음 시작하는 분께”)</li>
<li>그 아래: 목차, 관련 링크, 출처, 면책 문구</li>
</ul>
<div class="callout"><p>설명란에 키워드를 30번 반복하는 방식은 지금 효과가 거의 없습니다. 문장 안에 자연스럽게 한두 번 들어가는 것으로 충분합니다.</p></div>

<h2 id="chapter">3. 챕터는 조건을 지켜야 보입니다</h2>
<ul>
<li>챕터가 <strong>3개 이상</strong>이어야 합니다</li>
<li>각 챕터는 <strong>10초 이상</strong>이어야 합니다</li>
<li>첫 챕터는 <strong>0:00</strong>에서 시작해야 합니다</li>
<li>형식: <code>0:00 시작</code> 처럼 시각 + 제목, 한 줄에 하나</li>
</ul>
<p>조건을 하나라도 어기면 챕터 전체가 표시되지 않습니다. 8분 이상 영상이라면 챕터를 넣는 편이 재시청에 유리합니다.</p>

<h2 id="tag">4. 태그와 해시태그</h2>
<ul>
<li>태그는 500자 한도. 채널 오타·동의어·오분류 방지용으로 5~10개면 충분합니다.</li>
<li>해시태그는 제목 위에 <strong>최대 3개</strong>까지 표시됩니다.</li>
<li><strong>15개를 넘기면 모든 해시태그가 무시</strong>됩니다. 3~5개로 유지하세요.</li>
</ul>

<h2 id="subs">5. 자막 파일을 올리면 검색이 넓어집니다</h2>
<p>음성 인식 자막도 좋지만, 직접 만든 자막(.srt)을 올리면 고유명사와 전문용어가 정확해집니다. 검색 색인과 무음 시청 모두에 도움이 됩니다.</p>
<p><a href="../index.html#tool-script">쇼츠 대본 계산기</a>에서 만든 SRT를 그대로 올릴 수 있습니다. 자막 컷이 15~20자로 나뉘어 있어 쇼츠 화면에서도 읽힙니다.</p>
""",
   "faq": [
     ("유튜브 SEO에서 가장 중요한 것은 무엇인가요?",
      "썸네일과 제목입니다. 노출이 생겨도 클릭이 안 되면 검색 순위와 추천은 함께 내려갑니다. 설명란과 태그는 그다음입니다."),
     ("태그는 몇 개가 적당한가요?",
      "5~10개면 충분합니다. 태그는 검색 순위를 크게 올리지 않지만, 오타 검색이나 오분류를 막는 데 도움이 됩니다."),
     ("챕터가 안 보이는 이유는 뭐죠?",
      "챕터가 3개 미만이거나, 10초 미만 챕터가 있거나, 첫 챕터가 0:00에서 시작하지 않으면 표시되지 않습니다. 형식도 ‘0:00 제목’이어야 합니다."),
   ],
 },
 "en": {
   "title": "YouTube SEO basics — the order to write title, description, tags and chapters",
   "desc": "YouTube SEO in the order it actually matters: the first two lines of the description, chapter requirements, hashtag rules and uploading your own captions.",
   "lead": "Most YouTube SEO is decided by click-through and watch time rather than keywords. Here is the minimum text work that sits on top of that.",
   "body": """
<h2 id="order">1. Decide the priority first</h2>
<ol>
<li><strong>Thumbnail and title</strong> — they decide clicks per impression. Spend seventy percent of your time here.</li>
<li><strong>The first thirty seconds</strong> — decides what happens after the click.</li>
<li><strong>Description, chapters, captions</strong> — they help search and rewatches.</li>
<li><strong>Tags</strong> — last. They mainly catch typos and prevent misclassification.</li>
</ol>

<h2 id="desc">2. Description: the first two lines are the whole thing</h2>
<p>A description holds 5,000 characters, but only the first two lines show before "more". Put what the video is and who it is for there, with the keyword worked in naturally.</p>
<ul>
<li>Line 1: the conclusion the video delivers</li>
<li>Line 2: who it is for — “if you are just starting on Shorts”</li>
<li>Below: chapters, links, sources, disclaimers</li>
</ul>
<div class="callout"><p>Repeating a keyword thirty times in the description does almost nothing now. Once or twice inside a real sentence is enough.</p></div>

<h2 id="chapter">3. Chapters only appear when every condition is met</h2>
<ul>
<li><strong>At least three</strong> chapters</li>
<li><strong>Ten seconds or longer</strong> each</li>
<li>The first chapter must start at <strong>0:00</strong></li>
<li>Format: <code>0:00 Title</code>, one per line</li>
</ul>
<p>Break one rule and none of them show. On anything over eight minutes, chapters are worth the two minutes it takes.</p>

<h2 id="tag">4. Tags and hashtags</h2>
<ul>
<li>Tags have a 500-character budget. Five to ten is plenty for typos, synonyms and misclassification.</li>
<li>Up to <strong>three hashtags</strong> show above the title.</li>
<li>More than <strong>fifteen hashtags and all of them are ignored</strong>. Stay at three to five.</li>
</ul>

<h2 id="subs">5. Upload your own captions and search gets wider</h2>
<p>Automatic captions are fine, but a hand-made .srt gets proper nouns and jargon right. It helps both search indexing and silent viewing.</p>
<p>The <a href="../index.html#tool-script">Shorts script timer</a> exports an SRT you can upload directly, split at 15–20 characters so it also reads on a phone.</p>
""",
   "faq": [
     ("What matters most in YouTube SEO?",
      "Thumbnail and title. Impressions without clicks drag search position and recommendations down with them. Description and tags come after."),
     ("How many tags should I use?",
      "Five to ten. Tags do not lift ranking much, but they catch misspellings and prevent misclassification."),
     ("Why are my chapters not showing?",
      "Fewer than three chapters, any chapter under ten seconds, or a first chapter that does not start at 0:00. The format must also be “0:00 Title”."),
   ],
 },
 "related": ["youtube-title-ctr", "video-formats-length", "ab-testing-thumbnails"],
},

# ---------------------------------------------------------------------------
{
 "slug": "ab-testing-thumbnails",
 "tag": {"ko": "썸네일", "en": "Thumbnail"},
 "date": "2026-12-12",
 "ko": {
   "title": "썸네일 A/B 테스트 — Test &amp; Compare 조건과 읽는 법",
   "desc": "유튜브 스튜디오 Test & Compare로 썸네일·제목을 최대 3개까지 테스트하는 방법, 참여 조건, 해상도 주의점, 결과를 해석하는 기준.",
   "lead": "감으로 고르던 썸네일을 데이터로 고르는 기능이 이미 있습니다. 조건만 맞으면 무료이고, 결과는 시청 시간으로 나옵니다.",
   "body": """
<h2 id="what">1. 무엇을 테스트하나</h2>
<p>유튜브 스튜디오의 <strong>Test &amp; Compare</strong>는 영상 하나에 제목·썸네일을 <strong>최대 3개</strong>까지 걸어 두고, 시청자에게 골고루 보여 준 뒤 <strong>시청 시간 점유율</strong>이 가장 높은 조합을 자동으로 적용합니다. 클릭률만이 아니라 시청 시간으로 판정한다는 점이 중요합니다 — 낚시성 썸네일이 이기지 못하도록 설계된 것입니다.</p>

<h2 id="req">2. 참여 조건</h2>
<table>
<thead><tr><th>조건</th><th>내용</th></tr></thead>
<tbody>
<tr><td>기기</td><td>데스크톱 유튜브 스튜디오에서만</td></tr>
<tr><td>채널</td><td>고급 기능(Advanced features) 활성화 필요</td></tr>
<tr><td>영상</td><td>공개 롱폼·라이브 아카이브·팟캐스트. <strong>쇼츠 불가</strong></td></tr>
<tr><td>제외</td><td>아동용, 성인 제한, 비공개 영상</td></tr>
<tr><td>기간</td><td>보통 며칠에서 최대 2주</td></tr>
</tbody>
</table>

<h2 id="res">3. 해상도 함정</h2>
<p>테스트에 올린 썸네일 중 <strong>하나라도 720p(1280×720) 미만</strong>이면 실험에 쓰이는 모든 썸네일이 480p로 축소됩니다. 비교 실험이 해상도 때문에 망가지는 셈이니, 테스트용은 전부 1280×720 이상으로 통일하세요.</p>

<h2 id="design">4. 변수는 하나만</h2>
<p>세 장을 완전히 다르게 만들면 결과는 나와도 이유를 모릅니다. 다음 중 하나만 바꾸는 것이 원칙입니다.</p>
<ul>
<li>얼굴 유무</li>
<li>글자 유무 (또는 글자 수)</li>
<li>배경색·색온도</li>
<li>표정 또는 시선</li>
</ul>
<div class="callout"><p>너무 비슷한 썸네일끼리는 차이가 통계적으로 잡히지 않아 “동일함”으로 끝납니다. 어느 정도 다르게, 그러나 한 축만 다르게 만드세요.</p></div>

<h2 id="read">5. 결과 읽기</h2>
<ul>
<li><strong>Winner</strong>: 시청 시간 점유율이 유의하게 높음 → 그 조합이 자동 적용됩니다</li>
<li><strong>Preferred</strong>: 우세할 가능성이 높지만 확신은 낮음</li>
<li><strong>Performed same / Inconclusive</strong>: 차이 없음 또는 판단 불가 → 처음 올린 것이 기본값</li>
</ul>
<p>노출이 적은 영상은 2주가 지나도 결론이 나지 않습니다. 그럴 때는 테스트를 반복하기보다, 조회가 많은 기존 영상부터 돌리는 편이 학습이 빠릅니다.</p>
<p>테스트 전에 <a href="../index.html#tool-thumb">세이프존 체커</a>로 배지에 가리는 영역이 없는지 먼저 확인하세요. 후보 셋이 모두 같은 실수를 하고 있으면 실험의 의미가 없습니다.</p>
""",
   "faq": [
     ("쇼츠도 A/B 테스트할 수 있나요?",
      "현재 Test & Compare는 쇼츠를 지원하지 않습니다. 공개 롱폼 영상, 라이브 아카이브, 팟캐스트만 가능합니다."),
     ("테스트는 얼마나 걸리나요?",
      "보통 며칠에서 최대 2주입니다. 노출이 적으면 2주가 지나도 결론이 나지 않을 수 있고, 그때는 처음 올린 썸네일이 유지됩니다."),
     ("결과가 ‘동일함’으로 나오면 어떻게 하나요?",
      "두 썸네일의 차이가 판단하기에 충분하지 않았다는 뜻입니다. 다음 테스트에서는 얼굴·글자·색 중 한 축을 더 크게 바꿔 보세요."),
   ],
 },
 "en": {
   "title": "Thumbnail A/B testing — how Test &amp; Compare works",
   "desc": "Testing up to three thumbnails and titles in YouTube Studio: eligibility, the resolution trap, varying one element at a time, and how to read the result.",
   "lead": "The feature that replaces guessing already exists. It costs nothing if you qualify, and it judges by watch time, not by clicks.",
   "body": """
<h2 id="what">1. What it actually does</h2>
<p><strong>Test &amp; Compare</strong> in YouTube Studio puts up to <strong>three</strong> titles or thumbnails on one video, shows them evenly to viewers, and then applies the combination with the highest <strong>watch time share</strong>. Judging by watch time rather than clicks is the point: a bait thumbnail does not win.</p>

<h2 id="req">2. Who can run it</h2>
<table>
<thead><tr><th>Requirement</th><th>Detail</th></tr></thead>
<tbody>
<tr><td>Device</td><td>YouTube Studio on a computer only</td></tr>
<tr><td>Channel</td><td>Advanced features enabled</td></tr>
<tr><td>Video</td><td>Public long-form, live archive or podcast. <strong>Not Shorts</strong></td></tr>
<tr><td>Excluded</td><td>Made for kids, age-restricted, private</td></tr>
<tr><td>Duration</td><td>A few days up to two weeks</td></tr>
</tbody>
</table>

<h2 id="res">3. The resolution trap</h2>
<p>If <strong>any one</strong> of the test thumbnails is below 720p (1280×720), every thumbnail in the experiment is downscaled to 480p. A comparison ruined by resolution tells you nothing, so keep every variant at 1280×720 or higher.</p>

<h2 id="design">4. Change one variable</h2>
<p>Three completely different images will produce a winner and no explanation. Change one axis:</p>
<ul>
<li>Face or no face</li>
<li>Text or no text (or how much)</li>
<li>Background colour or temperature</li>
<li>Expression or eyeline</li>
</ul>
<div class="callout"><p>Thumbnails that are too similar end as “performed same” because the difference never becomes measurable. Different enough to notice, one axis only.</p></div>

<h2 id="read">5. Reading the result</h2>
<ul>
<li><strong>Winner</strong>: clearly higher watch time share; that version is applied automatically</li>
<li><strong>Preferred</strong>: likely better, less certain</li>
<li><strong>Performed same / Inconclusive</strong>: no call; the first upload stays</li>
</ul>
<p>Videos with few impressions often end without a verdict even after two weeks. Rather than repeating the test, run it on an older video with real traffic — you learn faster.</p>
<p>Before testing, check the <a href="../index.html#tool-thumb">safe-zone checker</a>: if all three candidates bury text under the badge, the experiment has nothing to measure.</p>
""",
   "faq": [
     ("Can I A/B test Shorts?",
      "Not currently. Test & Compare supports public long-form videos, live archives and podcasts only."),
     ("How long does a test take?",
      "From a few days up to two weeks. With low impressions it may end without a verdict, and the first thumbnail stays."),
     ("What if the result says performed the same?",
      "It means the difference was not decisive. In the next test, change one axis much more — face, text or colour."),
   ],
 },
 "related": ["thumbnail-safe-zones", "thumbnail-text-design", "youtube-title-ctr"],
},

# ---------------------------------------------------------------------------
{
 "slug": "video-formats-length",
 "tag": {"ko": "규격", "en": "Specs"},
 "date": "2026-12-12",
 "ko": {
   "title": "유튜브 영상 규격 총정리 — 롱폼·쇼츠 길이, 화면비, 썸네일",
   "desc": "롱폼과 쇼츠의 길이·화면비·해상도, 썸네일 규격, 제목 100자, 설명 5,000자까지 한 표로 정리한 유튜브 규격표.",
   "lead": "3분 쇼츠가 나온 뒤로 “60초” 기준은 옛말이 됐습니다. 지금 업로드 화면이 실제로 판단하는 기준만 모았습니다.",
   "body": """
<h2 id="table">1. 한 표로 보는 규격</h2>
<table>
<thead><tr><th>항목</th><th>기준</th><th>메모</th></tr></thead>
<tbody>
<tr><td>롱폼 화면비</td><td>16:9</td><td>가로 영상이 기본</td></tr>
<tr><td>쇼츠 판정</td><td>3분 이하 + 정사각·세로</td><td>2024년 10월 15일부터 적용</td></tr>
<tr><td>쇼츠 최대 해상도</td><td>1080p</td><td>세로 1080×1920</td></tr>
<tr><td>16:9로 올리면</td><td>쇼츠로 분류되지 않음</td><td>3분 이하라도 마찬가지</td></tr>
<tr><td>영상 썸네일</td><td>16:9 · 3840×2160 권장 · 최소 가로 640</td><td>JPG·PNG</td></tr>
<tr><td>쇼츠 썸네일</td><td>9:16 · 2160×3840 권장 · 최소 세로 640</td><td>스튜디오 데스크톱에서만 설정</td></tr>
<tr><td>썸네일 용량</td><td>PC 50MB · 모바일 2MB</td><td>2MB 이하가 가장 안전</td></tr>
<tr><td>제목</td><td>100자</td><td><code>&lt;</code> <code>&gt;</code> 사용 불가</td></tr>
<tr><td>설명</td><td>5,000자</td><td>첫 두 줄이 접히기 전 노출</td></tr>
<tr><td>태그</td><td>500자</td><td>5~10개면 충분</td></tr>
</tbody>
</table>

<h2 id="shorts">2. 쇼츠 3분 규칙</h2>
<p>2024년 10월 15일부터 <strong>3분 이하이면서 정사각 또는 세로</strong>인 영상은 쇼츠로 분류됩니다. 그 이전에 올린 영상은 당시 분류를 유지합니다. 같은 영상을 16:9로 올리면 쇼츠가 아니라 일반 영상이 되므로, “쇼츠로 안 가게” 하고 싶을 때는 가로 비율을 쓰면 됩니다.</p>
<div class="callout"><p><strong>주의:</strong> 1분을 넘는 쇼츠에 Content ID 청구가 걸리면 전 세계에서 차단되고 수익화도 되지 않습니다. 배경음악을 쓰는 쇼츠는 1분 이내로 두는 편이 안전합니다.</p></div>

<h2 id="pick">3. 길이를 고르는 기준</h2>
<table>
<thead><tr><th>목적</th><th>권장 길이</th><th>이유</th></tr></thead>
<tbody>
<tr><td>새 시청자 유입</td><td>쇼츠 20~45초</td><td>반복 재생과 빠른 확산</td></tr>
<tr><td>정보·노하우</td><td>롱폼 6~12분</td><td>중간 광고와 검색 유입</td></tr>
<tr><td>깊은 사연·다큐</td><td>롱폼 12~20분</td><td>시청 시간 누적</td></tr>
<tr><td>제품 리뷰</td><td>5~10분</td><td>비교·실사용 근거</td></tr>
</tbody>
</table>

<h2 id="crop">4. 같은 소재를 두 번 쓰는 법</h2>
<ol>
<li>롱폼에서 가장 센 30초를 잘라 세로로 재구성</li>
<li>세로 프레임에는 여백을 활용해 자막을 크게</li>
<li>쇼츠 설명에 롱폼 링크, 롱폼 고정 댓글에 쇼츠 링크</li>
</ol>
<p>이때 롱폼의 16:9 썸네일을 세로에 그대로 쓰면 홈·탐색에서 유튜브가 임의로 만든 4:5 썸네일로 대체됩니다. 세로용 썸네일은 9:16으로 따로 만드세요.</p>
<p><a href="../index.html#tool-thumb">세이프존 체커</a>는 16:9와 9:16을 동시에 보여 주므로, 한 소재로 두 규격을 확인할 때 편합니다.</p>
""",
   "faq": [
     ("쇼츠는 60초까지만 가능한가요?",
      "아닙니다. 2024년 10월 15일부터 3분까지 쇼츠로 분류됩니다. 다만 1분을 넘는 쇼츠에 Content ID 청구가 걸리면 전 세계 차단되므로 음악을 쓰는 경우 주의하세요."),
     ("썸네일 용량 제한은 2MB인가요, 50MB인가요?",
      "둘 다 맞습니다. PC에서는 50MB까지, 휴대폰 앱에서는 2MB까지입니다. 어디서든 올리려면 2MB 이하로 맞추세요."),
     ("3분 이하인데 쇼츠로 안 올라가게 하려면?",
      "16:9처럼 가로로 넓은 비율로 올리면 쇼츠로 분류되지 않습니다. 쇼츠는 정사각 또는 세로 영상만 해당됩니다."),
   ],
 },
 "en": {
   "title": "YouTube specs in one place — length, aspect ratio and thumbnails",
   "desc": "Long-form and Shorts length, aspect ratio and resolution, thumbnail specs, 100-character titles and 5,000-character descriptions in one table.",
   "lead": "Since three-minute Shorts arrived, the old sixty-second figure is history. Here are only the rules the upload screen actually applies.",
   "body": """
<h2 id="table">1. The specs at a glance</h2>
<table>
<thead><tr><th>Item</th><th>Rule</th><th>Note</th></tr></thead>
<tbody>
<tr><td>Long-form ratio</td><td>16:9</td><td>Horizontal is the default</td></tr>
<tr><td>Counts as a Short</td><td>Three minutes or less, square or vertical</td><td>Since 15 October 2024</td></tr>
<tr><td>Shorts max resolution</td><td>1080p</td><td>1080 × 1920 vertical</td></tr>
<tr><td>Uploaded at 16:9</td><td>Not classified as a Short</td><td>Even under three minutes</td></tr>
<tr><td>Video thumbnail</td><td>16:9, 3840×2160 recommended, 640 px min width</td><td>JPG or PNG</td></tr>
<tr><td>Shorts thumbnail</td><td>9:16, 2160×3840 recommended, 640 px min height</td><td>Studio on desktop only</td></tr>
<tr><td>Thumbnail size</td><td>50 MB desktop, 2 MB mobile</td><td>Under 2 MB is always safe</td></tr>
<tr><td>Title</td><td>100 characters</td><td>No <code>&lt;</code> or <code>&gt;</code></td></tr>
<tr><td>Description</td><td>5,000 characters</td><td>First two lines show before "more"</td></tr>
<tr><td>Tags</td><td>500 characters</td><td>Five to ten is plenty</td></tr>
</tbody>
</table>

<h2 id="shorts">2. The three-minute rule</h2>
<p>Since 15 October 2024, videos of <strong>three minutes or less with a square or vertical frame</strong> are Shorts. Videos uploaded before that keep their old classification. Upload the same file at 16:9 and it becomes an ordinary video — which is exactly how you keep something out of Shorts.</p>
<div class="callout"><p><strong>Watch out:</strong> a Short longer than one minute with an active Content ID claim is blocked worldwide and cannot be monetised. If you use music, keep it under a minute.</p></div>

<h2 id="pick">3. Choosing a length</h2>
<table>
<thead><tr><th>Goal</th><th>Length</th><th>Why</th></tr></thead>
<tbody>
<tr><td>New audience</td><td>20–45 second Shorts</td><td>Rewatches and fast spread</td></tr>
<tr><td>How-to and information</td><td>6–12 minute long-form</td><td>Mid-rolls and search traffic</td></tr>
<tr><td>Story and documentary</td><td>12–20 minutes</td><td>Accumulated watch time</td></tr>
<tr><td>Reviews</td><td>5–10 minutes</td><td>Evidence and comparison</td></tr>
</tbody>
</table>

<h2 id="crop">4. Using one shoot twice</h2>
<ol>
<li>Cut the strongest thirty seconds from the long-form and rebuild it vertically</li>
<li>Use the extra vertical space for large captions</li>
<li>Link the long-form in the Shorts description and the Short in the pinned comment</li>
</ol>
<p>Do not reuse the 16:9 thumbnail in a vertical frame: on home and explore, YouTube replaces it with an auto-generated 4:5 image. Make a separate 9:16 thumbnail.</p>
<p>The <a href="../index.html#tool-thumb">safe-zone checker</a> shows 16:9 and 9:16 side by side, which is the fastest way to check both from one source image.</p>
""",
   "faq": [
     ("Are Shorts still limited to 60 seconds?",
      "No. Since 15 October 2024, Shorts can run three minutes. But a Short over one minute with an active Content ID claim is blocked worldwide, so be careful with music."),
     ("Is the thumbnail limit 2 MB or 50 MB?",
      "Both. 50 MB on a computer, 2 MB in the phone app. Stay under 2 MB and it uploads anywhere."),
     ("How do I keep a sub-three-minute video out of Shorts?",
      "Upload it at a wider ratio such as 16:9. Only square or vertical videos are classified as Shorts."),
   ],
 },
 "related": ["thumbnail-safe-zones", "youtube-seo-basics", "shorts-caption-timing"],
},

# ---------------------------------------------------------------------------
{
 "slug": "creator-gear-budget",
 "tag": {"ko": "장비", "en": "Gear"},
 "date": "2026-12-12",
 "ko": {
   "title": "저예산 크리에이터 장비 — 소리·빛·화면 순서로 사는 법",
   "desc": "쇼츠와 유튜브를 시작할 때 장비를 사는 순서. 마이크, 조명, 삼각대, 편집 도구를 예산 단계별로 정리했습니다.",
   "lead": "장비는 비싼 순서가 아니라 효과가 큰 순서로 사야 합니다. 순서는 소리 → 빛 → 화면입니다.",
   "body": """
<h2 id="order">1. 왜 소리가 먼저인가</h2>
<p>시청자는 화면이 조금 어두워도 참습니다. 소리가 울리거나 지직거리면 3초 만에 나갑니다. 쇼츠는 특히 그렇습니다. 스마트폰 마이크는 방 울림을 그대로 담기 때문에, 같은 방에서 1~2만원짜리 핀 마이크만 써도 체감 품질이 크게 달라집니다.</p>
<div class="callout"><p>예산이 10만원뿐이라면 마이크에 7만원, 나머지는 삼각대에 쓰세요. 조명은 창문으로 대신할 수 있습니다.</p></div>

<h2 id="tiers">2. 단계별 구성</h2>
<table>
<thead><tr><th>단계</th><th>구성</th><th>해결되는 문제</th></tr></thead>
<tbody>
<tr><td>0원</td><td>스마트폰 + 낮 창가 자연광 + 책상 위 고정</td><td>시작은 충분히 가능</td></tr>
<tr><td>5만원 이하</td><td>핀 마이크(유선) + 미니 삼각대</td><td>울림·손떨림</td></tr>
<tr><td>20만원 이하</td><td>USB 콘덴서 마이크 + LED 링라이트 45cm + 삼각대</td><td>목소리 톤, 얼굴 조명</td></tr>
<tr><td>50만원 이하</td><td>무선 라발리에 + 소프트박스 조명 2개 + 암(boom) 스탠드</td><td>이동 촬영, 그림자 제거</td></tr>
</tbody>
</table>

<h2 id="light">3. 조명은 ‘면’으로</h2>
<p>얼굴에 정면으로 하나, 반대편에 반사판(흰 종이도 됩니다) 하나면 충분합니다. 위에서만 내리쬐면 눈 밑 그림자가 생겨 썸네일에서 인상이 나빠집니다. 창문 앞에서 찍을 때는 창을 정면에 두고, 벽 색이 누렇다면 흰 종이로 반사광을 보정하세요.</p>

<h2 id="edit">4. 편집 도구는 무료로 시작</h2>
<ul>
<li>컷·자막·오디오 분리가 되는 무료 편집 앱이면 충분합니다.</li>
<li>썸네일은 무거운 그래픽 툴보다 브라우저 도구가 빠릅니다. <a href="../index.html#tool-thumb">세이프존 체커</a>로 배지 가림만 먼저 확인하세요.</li>
<li>자막은 <a href="../index.html#tool-script">대본 계산기</a>에서 SRT로 뽑아 편집기에 그대로 넣습니다.</li>
</ul>

<h2 id="dont">5. 사지 않아도 되는 것</h2>
<ul>
<li>첫 달의 고급 카메라 — 스마트폰 센서로 충분합니다</li>
<li>값비싼 그린 스크린 — 배경 정리가 더 중요합니다</li>
<li>유료 폰트 묶음 — 무료 굵은 고딕으로 시작하세요</li>
<li>과한 방음재 — 담요 한 장과 마이크 위치가 더 효과적입니다</li>
</ul>
""",
   "faq": [
     ("쇼츠 시작할 때 꼭 사야 하는 장비는?",
      "핀 마이크 하나입니다. 스마트폰 마이크의 방 울림을 없애는 것만으로 체감 품질이 크게 올라갑니다."),
     ("조명 없이도 되나요?",
      "낮 시간 창가 자연광이면 충분합니다. 다만 해가 진 뒤에는 색이 누렇게 변하므로, 그때는 작은 LED라도 정면에 두세요."),
     ("비싼 카메라가 필요한가요?",
      "초기에는 아닙니다. 조회수는 화질보다 소리·구도·편집 리듬에서 갈립니다. 카메라는 시청 지속이 한계에 부딪혔을 때 사도 늦지 않습니다."),
   ],
 },
 "en": {
   "title": "Creator gear on a budget — buy sound, then light, then picture",
   "desc": "The order to buy gear when starting Shorts and YouTube: microphone, lighting, tripod and editing tools by budget tier.",
   "lead": "Buy gear in order of effect, not price. The order is sound, then light, then picture.",
   "body": """
<h2 id="order">1. Why sound comes first</h2>
<p>Viewers forgive a slightly dark frame. A hollow, buzzing voice loses them in three seconds, especially on Shorts. A phone microphone records the room as faithfully as it records you, so a cheap clip-on mic in the same room changes the perceived quality more than anything else you can buy.</p>
<div class="callout"><p>With a 100,000 won budget, put most of it into the microphone and the rest into a tripod. A window can be your light.</p></div>

<h2 id="tiers">2. Tiers</h2>
<table>
<thead><tr><th>Tier</th><th>Setup</th><th>Problem solved</th></tr></thead>
<tbody>
<tr><td>Free</td><td>Phone, daylight by a window, something to prop it on</td><td>Enough to start</td></tr>
<tr><td>Under ~$40</td><td>Wired lavalier mic, mini tripod</td><td>Room echo, shake</td></tr>
<tr><td>Under ~$150</td><td>USB condenser mic, 45 cm ring light, tripod</td><td>Vocal tone, face lighting</td></tr>
<tr><td>Under ~$400</td><td>Wireless lavalier, two softbox lights, boom stand</td><td>Movement, shadows</td></tr>
</tbody>
</table>

<h2 id="light">3. Light as a surface, not a spotlight</h2>
<p>One source straight on the face and one bounce on the other side — a sheet of white paper counts. Light only from above and you get shadows under the eyes, which reads badly in a thumbnail. Shooting by a window: put the window in front of you, and if the wall is warm-toned, bounce off white paper to correct it.</p>

<h2 id="edit">4. Start editing with free tools</h2>
<ul>
<li>A free editor that does cuts, captions and audio separation is enough.</li>
<li>Thumbnails are faster in a browser tool than a heavy graphics suite. Check badge coverage first with the <a href="../index.html#tool-thumb">safe-zone checker</a>.</li>
<li>Pull captions as an SRT from the <a href="../index.html#tool-script">script timer</a> and drop them into the editor.</li>
</ul>

<h2 id="dont">5. What not to buy</h2>
<ul>
<li>A serious camera in month one — a phone sensor is enough</li>
<li>An expensive green screen — a tidy background matters more</li>
<li>A paid font bundle — start with a free bold sans</li>
<li>Heavy acoustic foam — a blanket and better mic placement do more</li>
</ul>
""",
   "faq": [
     ("What gear do I actually need to start Shorts?",
      "One clip-on microphone. Removing the room echo from a phone recording lifts perceived quality immediately."),
     ("Can I skip lighting?",
      "Daylight by a window is enough. After sunset the colour shifts yellow, so put even a small LED in front of you then."),
     ("Do I need an expensive camera?",
      "Not at the start. Views are decided by sound, framing and editing rhythm before image quality. Buy the camera when watch time hits a ceiling."),
   ],
 },
 "related": ["thumbnail-text-design", "retention-editing", "video-formats-length"],
},

# ---------------------------------------------------------------------------
{
 "slug": "youtube-monetization-requirements",
 "tag": {"ko": "수익화", "en": "Monetisation"},
 "date": "2026-12-13",
 "ko": {
   "title": "유튜브 수익 창출 조건 — 1,000명·4,000시간 계산",
   "desc": "유튜브 파트너 프로그램(YPP) 가입 조건인 구독자 1,000명, 4,000시간·Shorts 1,000만 회, 먼저 열리는 500명 기준과 유효 시청시간에서 빠지는 영상을 정리했습니다.",
   "lead": "수익 창출은 조회수가 아니라 '요건 충족 + 심사'입니다. 기준선을 숫자로 알고, 집계에서 빠지는 항목을 먼저 지우면 몇 개월이 줄어듭니다.",
   "body": """
<h2 id="threshold">1. 광고 수익의 기준선</h2>
<p>광고와 YouTube Premium 수익을 받으려면 YouTube 파트너 프로그램(YPP)에 가입해야 하고, 그 문턱은 아래 두 가지 중 하나입니다. 구독자 1,000명은 공통입니다.</p>
<table>
<thead><tr><th>경로</th><th>기준</th><th>집계 기간</th></tr></thead>
<tbody>
<tr><td>롱폼 중심</td><td>유효 시청 시간 4,000시간</td><td>지난 365일</td></tr>
<tr><td>Shorts 중심</td><td>유효 Shorts 조회수 1,000만 회</td><td>지난 90일</td></tr>
</tbody>
</table>
<div class="callout"><p><strong>가장 많이 하는 오해:</strong> Shorts에서 쌓인 시청 시간은 4,000시간에 포함되지 않습니다. Shorts로 채우려면 조회수 1,000만 회 기준을 봐야 합니다.</p></div>

<h2 id="math">2. 4,000시간은 몇 회 재생인가</h2>
<p>4,000시간은 24만 분입니다. 평균 시청 시간으로 나누면 필요한 재생 수가 나옵니다.</p>
<table>
<thead><tr><th>평균 시청 시간</th><th>필요한 재생 수</th><th>하루 평균(1년 기준)</th></tr></thead>
<tbody>
<tr><td>1분</td><td>24만 회</td><td>약 660회</td></tr>
<tr><td>3분</td><td>8만 회</td><td>약 220회</td></tr>
<tr><td>5분(10분 영상의 절반)</td><td>4만 8,000회</td><td>약 130회</td></tr>
</tbody>
</table>
<p>하루 130회면 하루 한 편씩 꾸준히 올리는 채널이 1년 안에 닿을 수 있는 숫자입니다. 반대로 평균 시청이 1분이면 같은 기간에 24만 회가 필요합니다. 그래서 수익화 전에 손봐야 할 것은 업로드 수보다 <a href="./retention-editing.html">시청 지속</a>입니다.</p>
<p>Shorts 기준은 90일입니다. 1,000만 회는 하루 약 11만 1,000회, 먼저 열리는 300만 회 기준은 하루 약 3만 3,000회입니다.</p>

<h2 id="early">3. 광고보다 먼저 열리는 문 — 구독자 500명</h2>
<p>팬 후원과 쇼핑은 광고보다 낮은 기준에서 열립니다. 구독자 500명, 지난 90일 공개 업로드 3회, 그리고 아래 둘 중 하나입니다.</p>
<ul>
<li>지난 365일 롱폼 유효 시청 시간 3,000시간</li>
<li>지난 90일 유효 Shorts 조회수 300만 회</li>
</ul>
<p>이 단계에서 쓸 수 있는 것은 채널 멤버십·Super Chat·Super Thanks·YouTube Shopping이고, <strong>보기 페이지 광고와 Shorts 피드 광고는 아직입니다</strong>. 광고 수익이 목표라면 1,000명 기준을 봐야 합니다.</p>

<h2 id="excluded">4. 집계에서 빠지는 것</h2>
<p>숫자가 안 오르는데 영상은 올리고 있다면, 아래에 해당하는 시청이 섞여 있을 수 있습니다.</p>
<ul>
<li>비공개·일부 공개·삭제한 영상의 시청 시간과 조회수</li>
<li>광고 캠페인으로 들어온 시청</li>
<li>Shorts 피드 조회에서 생긴 시청 시간(4,000시간 기준에서 제외)</li>
<li>일부 공개이거나 삭제됐거나, 다시 롱폼으로 전환하지 않은 라이브 스트림</li>
</ul>
<p>지운 영상은 시간이 지나도 되살아나지 않습니다. 수익화를 앞두고 정리할 때는 <strong>비공개로 돌리는 편</strong>이 낫습니다.</p>

<h2 id="apply">5. 신청 전 체크리스트</h2>
<ol>
<li>채널 수익 창출 정책을 지키고 있고, 활성 커뮤니티 가이드 경고가 없음</li>
<li>YPP를 운영하는 국가에 거주(대한민국 포함)</li>
<li>Google 계정 2단계 인증 켜기</li>
<li>고급 기능 사용 가능 상태</li>
<li>채널에 연결된 YouTube용 애드센스 계정 1개</li>
</ol>
<p>신청은 YouTube 스튜디오 앱의 <strong>수익 창출 → 지금 신청하기</strong>에서 합니다. 요건을 채워도 자동으로 가입되지 않으며, 정책 준수 여부를 사람이 검토합니다. 보통 1개월쯤 걸리고, 검토 대기 중에 구독자나 시청 시간이 기준 아래로 내려가도 신청은 취소되지 않습니다.</p>
<div class="callout"><p><strong>2027년 2월 1일 변경:</strong> YPP 약관이 업데이트됩니다. 계속 수익을 창출하려면 2027년 1월 31일까지 YouTube 스튜디오에서 새 약관을 확인하고 동의해야 합니다.</p></div>
<p>반대로 6개월 넘게 업로드도 게시도 없으면 YouTube가 수익 창출 자격을 뺏을 수 있습니다.</p>

<h2 id="next">6. 요건을 채운 다음</h2>
<p>광고가 붙으면 같은 조회수라도 롱폼과 Shorts의 단가가 다릅니다. Shorts는 조회당 단가가 낮은 대신 확산이 빠르고, 롱폼은 단가가 높은 대신 시청 지속이 필요합니다. 두 형식을 함께 쓰려면 <a href="./video-formats-length.html">규격</a>과 <a href="./shorts-hook-first-3-seconds.html">첫 3초</a>를 같이 손보세요.</p>
<p>편집 리듬은 시청 시간에 가장 직접적으로 영향을 줍니다. 컷과 자막 타이밍을 한 번에 잡는 입문서를 <a href="https://link.coupang.com/a/jpYCCubk6u?subId=webapp01" rel="nofollow sponsored">쿠팡에서 살펴보기</a>.</p>
<p class="small">이 포스팅은 쿠팡 파트너스 활동의 일환으로, 이에 따른 일정액의 수수료를 제공받습니다.</p>
""",
   "faq": [
     ("구독자 1,000명만 넘으면 광고가 붙나요?",
      "아닙니다. 구독자 1,000명과 함께 지난 365일 시청 시간 4,000시간 또는 지난 90일 Shorts 조회수 1,000만 회가 필요하고, 국가·2단계 인증·커뮤니티 가이드 경고 없음 같은 가입 요건도 충족해야 합니다."),
     ("Shorts 조회수로 4,000시간을 채울 수 있나요?",
      "안 됩니다. Shorts 피드에서 생긴 시청 시간은 4,000시간 기준에 포함되지 않습니다. Shorts는 조회수 1,000만 회 기준을 따로 봐야 합니다."),
     ("요건을 채웠는데 신청이 안 됩니다.",
      "기준 충족은 자동 가입이 아닙니다. 정책 검토에 보통 1개월이 걸리고, 활성 커뮤니티 가이드 경고가 있으면 신청할 수 없습니다. 신청 상태는 스튜디오 수익 창출 화면에서 확인하세요."),
     ("영상을 지우면 시청 시간도 사라지나요?",
      "네. 삭제한 영상의 시청 시간과 조회수는 기준 집계에서 빠집니다. 정리하려면 삭제보다 비공개로 돌리는 편이 안전합니다."),
   ],
 },
 "en": {
   "title": "YouTube monetisation requirements — 1,000 subs, 4,000 hours",
   "desc": "What it takes to join the YouTube Partner Program: 1,000 subscribers with 4,000 watch hours or 10M Shorts views, the earlier 500-subscriber tier, and what does not count toward the thresholds.",
   "lead": "Monetisation is not a view count, it is a threshold plus a review. Know the numbers first, then remove the views that never count.",
   "body": """
<h2 id="threshold">1. The threshold for ad revenue</h2>
<p>Ad and YouTube Premium revenue requires joining the YouTube Partner Program (YPP). You need 1,000 subscribers plus one of these two.</p>
<table>
<thead><tr><th>Route</th><th>Requirement</th><th>Window</th></tr></thead>
<tbody>
<tr><td>Long-form</td><td>4,000 qualified watch hours</td><td>Past 365 days</td></tr>
<tr><td>Shorts</td><td>10 million qualified Shorts views</td><td>Past 90 days</td></tr>
</tbody>
</table>
<div class="callout"><p><strong>The common mistake:</strong> watch time earned in the Shorts feed does not count toward the 4,000 hours. If you are building through Shorts, the 10 million view route is the one that applies.</p></div>

<h2 id="math">2. How many plays is 4,000 hours?</h2>
<p>4,000 hours is 240,000 minutes. Divide by average view duration and you get the plays you need.</p>
<table>
<thead><tr><th>Average view duration</th><th>Plays needed</th><th>Per day over a year</th></tr></thead>
<tbody>
<tr><td>1 minute</td><td>240,000</td><td>about 660</td></tr>
<tr><td>3 minutes</td><td>80,000</td><td>about 220</td></tr>
<tr><td>5 minutes (half of a 10-minute video)</td><td>48,000</td><td>about 130</td></tr>
</tbody>
</table>
<p>130 plays a day is reachable in a year for a channel that publishes steadily. At one minute of average view duration the same year needs 240,000 plays, which is why <a href="./retention-editing.html">retention</a> matters more than upload count. The Shorts route runs on 90 days: 10 million views is about 111,000 plays a day, and the earlier 3 million tier about 33,000.</p>

<h2 id="early">3. The earlier door — 500 subscribers</h2>
<p>Fan funding and shopping open at a lower bar: 500 subscribers, three public uploads in the past 90 days, and either 3,000 long-form watch hours in the past 365 days or 3 million Shorts views in the past 90 days. That tier covers memberships, Super Chat, Super Thanks and YouTube Shopping, but <strong>not watch-page or Shorts feed ads</strong>.</p>

<h2 id="excluded">4. What does not count</h2>
<ul>
<li>Watch time and views from private, unlisted or deleted videos</li>
<li>Views from ad campaigns</li>
<li>Watch time from the Shorts feed (excluded from the 4,000-hour threshold)</li>
<li>Unlisted, deleted or unconverted live streams</li>
</ul>
<p>Deleting a video removes its watch time for good. When tidying a channel before applying, set videos to private instead.</p>

<h2 id="apply">5. Checklist before applying</h2>
<ol>
<li>You follow the channel monetisation policies and have no active Community Guidelines strike</li>
<li>You live in a country where YPP runs (Korea included)</li>
<li>Two-step verification is on for the Google account</li>
<li>The channel has access to advanced features</li>
<li>One AdSense for YouTube account is linked, or ready to be created in Studio</li>
</ol>
<p>Apply in the YouTube Studio app under <strong>Monetisation → Apply now</strong>. Meeting the numbers does not enrol you automatically: a reviewer checks policy compliance, which usually takes about a month. Dropping below the threshold while under review does not cancel the application.</p>
<div class="callout"><p><strong>Change on 1 February 2027:</strong> the YPP terms are being updated. To keep earning, review and accept them in YouTube Studio by 31 January 2027.</p></div>
<p>Six months without uploading or posting can also cost a channel its monetisation eligibility.</p>

<h2 id="next">6. After you qualify</h2>
<p>Once ads run, long-form and Shorts pay differently: Shorts spreads fast at a lower rate per view, long-form pays more but needs watch time. If you use both, fix the <a href="./video-formats-length.html">specs</a> and the <a href="./shorts-hook-first-3-seconds.html">first three seconds</a> together.</p>
<p>Editing rhythm moves watch time more than anything else. <a href="https://link.coupang.com/a/jpYCCubk6u?subId=webapp01" rel="nofollow sponsored">See the beginner editing book on Coupang</a>.</p>
<p class="small">Affiliate links (Coupang Partners). We may earn a small commission when you buy through them.</p>
""",
   "faq": [
     ("Do I get ads at 1,000 subscribers?",
      "Not by subscribers alone. You also need 4,000 watch hours in the past 365 days or 10 million Shorts views in the past 90 days, plus the entry requirements such as country, two-step verification and no active Community Guidelines strike."),
     ("Can Shorts views fill the 4,000 hours?",
      "No. Watch time from the Shorts feed is excluded from the 4,000-hour threshold; Shorts runs on the 10 million view route instead."),
     ("I meet the numbers but my application is stuck.",
      "Meeting the threshold is not automatic enrolment. Policy review usually takes about a month, and an active Community Guidelines strike blocks applying. Check the status in Studio under Monetisation."),
     ("Does deleting a video delete its watch time?",
      "Yes. Views and watch time from deleted videos drop out of the threshold. Set videos to private rather than deleting them."),
   ],
 },
 "related": ["retention-editing", "shorts-hook-first-3-seconds", "video-formats-length"],
},

]
