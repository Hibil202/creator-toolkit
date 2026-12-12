/* Logic tests for HookCraft. Run with tools/run_logic_tests.py */
(function () {
  var R = [];
  function ok(name, cond, detail) {
    R.push({ name: name, pass: !!cond, detail: cond ? '' : String(detail === undefined ? '' : detail) });
  }
  var HC = window.HookCraft;
  if (!HC) { R.push({ name: 'module loaded', pass: false, detail: 'window.HookCraft missing' }); return finish(); }

  /* ---- language detection ---- */
  ok('detect: korean', HC.detectLangOf('쇼츠 첫 3초에 사람을 붙잡는 방법') === 'ko');
  ok('detect: english', HC.detectLangOf('Three ways to win the first three seconds') === 'en');
  ok('detect: numbers only', HC.detectLangOf('12345') === 'ko');

  /* ---- title scoring ---- */
  var strong = HC.scoreTitle('[쇼츠] 첫 3초에 사람을 붙잡는 3가지 방법, 왜 대부분 실패할까?', 'auto');
  ok('score: strong korean >= 70', strong.score >= 70, strong.score);
  ok('score: seven factors', strong.factors.length === 7, strong.factors.length);
  ok('score: factor maxima sum to 100', strong.factors.reduce(function (a, f) { return a + f.max; }, 0) === 100);
  ok('score: lang ko', strong.lang === 'ko', strong.lang);
  ok('score: len counted', strong.len === Array.from('[쇼츠] 첫 3초에 사람을 붙잡는 3가지 방법, 왜 대부분 실패할까?').length, strong.len);
  ok('score: capped at 100', strong.score <= 100);

  var weak = HC.scoreTitle('영상', 'ko');
  ok('score: weak title low', weak.score < 40, weak.score);
  var empty = HC.scoreTitle('', 'auto');
  ok('score: empty is 0', empty.score === 0, empty.score);

  var longEn = HC.scoreTitle('This is a very long English title that keeps going well past the point where YouTube would cut it off on a phone screen today', 'en');
  var lenFactorLong = longEn.factors.filter(function (f) { return f.key === 'length'; })[0];
  ok('score: over-length penalised', lenFactorLong.pts < 20, lenFactorLong.pts);

  var enTitle = HC.scoreTitle('How I edit Shorts in 3 minutes (nobody tells you this)', 'en');
  ok('score: english detected', enTitle.lang === 'en', enTitle.lang);
  ok('score: english number factor pass', enTitle.factors.filter(function (f) { return f.key === 'number'; })[0].pts === 15);

  /* ---- truncation ---- */
  var t = HC.truncateSplit('가나다라마바사아자차카타파하가나다라마바사아자차카타파하', 10);
  ok('truncate: shown 10', Array.from(t.shown).length === 10, t.shown);
  ok('truncate: hidden 18', Array.from(t.hidden).length === 18, t.hidden);
  var short = HC.truncateSplit('짧은 제목', 42);
  ok('truncate: short untouched', short.hidden === '' && short.shown === '짧은 제목');

  /* ---- script timing ---- */
  var koScript = '쇼츠에서 사람이 넘어가는 데 걸리는 시간은 3초입니다. 첫 문장이 궁금하지 않으면 끝입니다. ' +
    '그래서 오늘은 첫 3초를 붙잡는 세 가지 방법을 알려 드립니다.';
  var chars = koScript.replace(/\s/g, '').length;
  var secs = HC.estimateSeconds(koScript, 'ko', 1);
  ok('time: korean 330 chars ~ 60s', Math.abs(secs - chars / 330 * 60) < 0.001, secs);
  ok('time: speed 1.1 is faster', HC.estimateSeconds(koScript, 'ko', 1.1) < secs);

  var chunks = HC.splitCaptions(koScript, 'ko', 18);
  ok('captions: produced', chunks.length > 0, chunks.length);
  var tooLong = chunks.filter(function (c) { return c.len > 18; });
  ok('captions: none over 18 chars', tooLong.length === 0, JSON.stringify(tooLong));
  var joined = chunks.map(function (c) { return c.text; }).join(' ').replace(/\s+/g, '');
  ok('captions: no text lost', joined === koScript.replace(/\s+/g, ''), joined.slice(0, 40));

  var enScript = 'You have about three seconds before someone swipes away. If the first line is not interesting, the video is over.';
  var enChunks = HC.splitCaptions(enScript, 'en', 42);
  ok('captions: english split', enChunks.length >= 2, enChunks.length);
  ok('captions: english within limit', enChunks.every(function (c) { return c.len <= 42; }));

  var timed = HC.timeCaptions(chunks, 'ko', 1);
  ok('time: monotonic', timed.rows.every(function (r, i) {
    if (i === 0) return r.start === 0;
    return r.start >= timed.rows[i - 1].start && r.end > r.start;
  }));
  ok('time: total matches estimate', Math.abs(timed.total - secs) < 0.001, timed.total);
  ok('time: last end == total', Math.abs(timed.rows[timed.rows.length - 1].end - timed.total) < 1e-9);

  /* ---- srt ---- */
  var srt = HC.captionsToSrt(timed.rows);
  var srtOk = /^1\n\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}\n.+/.test(srt);
  ok('srt: format', srtOk, srt.slice(0, 80));
  ok('srt: entry count', (srt.match(/-->/g) || []).length === timed.rows.length);
  ok('clock: 75 -> 1:15', HC.fmtClock(75) === '1:15', HC.fmtClock(75));
  ok('clock: 5 -> 0:05', HC.fmtClock(5) === '0:05', HC.fmtClock(5));

  /* ---- edges ---- */
  ok('empty script: no chunks', HC.splitCaptions('', 'ko', 18).length === 0);
  ok('empty script: 0 seconds', HC.estimateSeconds('', 'ko', 1) === 0);
  ok('whitespace script: 0 seconds', HC.estimateSeconds('   \n  ', 'en', 1) === 0);
  var decimal = HC.splitCaptions('3.5초 만에 끝납니다. 다음 단계로 갑니다.', 'ko', 18);
  ok('captions: decimal not split', decimal[0].text.indexOf('3.5초') === 0, JSON.stringify(decimal.map(function (c) { return c.text; })));
  var twoSentences = HC.splitCaptions('첫 문장입니다. 둘째 문장입니다.', 'ko', 18);
  ok('captions: sentence boundary kept', twoSentences.length === 2 && twoSentences[1].text.indexOf('둘째') === 0,
     JSON.stringify(twoSentences.map(function (c) { return c.text; })));
  var hard = HC.splitCaptions('aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa', 'en', 10);
  ok('long word: hard split', hard.length === 5, JSON.stringify(hard.map(function (c) { return c.len; })));

  function finish() {
    var fails = R.filter(function (r) { return !r.pass; });
    globalThis.__RESULT__ = JSON.stringify({ total: R.length, failed: fails.length, rows: R });
  }
  finish();
})();
