/* Integration test: boots app.js against the fuller DOM stub and drives the real handlers. */
(function () {
  var R = [];
  function ok(name, cond, detail) { R.push({ name: name, pass: !!cond, detail: cond ? '' : String(detail === undefined ? '' : detail) }); }
  function $id(id) { return document.getElementById(id); }
  function txt(id) { return $id(id).textContent; }

  try {
    ok('boot: app loaded', !!window.HookCraft);

    /* ---- tool 2: typing a title updates the score, previews and factors ---- */
    var input = $id('titleInput');
    input.value = '[쇼츠] 첫 3초에 사람을 붙잡는 3가지 방법, 왜 대부분 실패할까?';
    input.fire('input');
    var score = parseInt(txt('scoreNum'), 10);
    ok('title: score rendered', score > 50, txt('scoreNum'));
    ok('title: counter updated', txt('titleCount') === String(Array.from(input.value).length), txt('titleCount'));
    ok('title: factors rendered', $id('factors').children.length === 7, $id('factors').children.length);
    ok('title: mobile preview filled', txt('tpMobile').indexOf('첫 3초') >= 0, txt('tpMobile'));
    ok('title: label set', txt('scoreLabel').length > 0, txt('scoreLabel'));

    /* ---- templates ---- */
    ok('templates: title rows', $id('tplTitles').children.length === 4, $id('tplTitles').children.length);
    ok('templates: intro rows', $id('tplIntros').children.length === 2, $id('tplIntros').children.length);
    $id('topicInput').value = '쇼츠 첫 3초';
    $id('topicInput').fire('input');
    var firstTpl = $id('tplTitles').children[0];
    var tplText = firstTpl.children[0].textContent;
    ok('templates: topic substituted', tplText.indexOf('쇼츠 첫 3초') >= 0, tplText);
    // copy button
    var copyBtn = firstTpl.children[1];
    copyBtn.fire('click');
    ok('templates: copy wrote clipboard', __clipboard.text.indexOf('쇼츠 첫 3초') >= 0, __clipboard.text);
    ok('templates: toast shown', txt('toast').length > 0, txt('toast'));

    /* ---- tool 3: sample script ---- */
    $id('scriptSample').fire('click');
    var scriptVal = $id('scriptInput').value;
    ok('script: sample loaded', scriptVal.length > 40, scriptVal.length);
    ok('script: time rendered', /^\d+:\d{2}$/.test(txt('statTime')) && txt('statTime') !== '0:00', txt('statTime'));
    ok('script: chars counted', parseInt(txt('statChars'), 10) > 40, txt('statChars'));
    ok('script: caption rows', $id('captionList').children.length > 3, $id('captionList').children.length);
    ok('script: badge language', txt('scriptLangBadge').indexOf('KO') === 0, txt('scriptLangBadge'));

    $id('copyCaps').fire('click');
    ok('script: captions copied', __clipboard.text.indexOf('[0:') === 0, __clipboard.text.slice(0, 30));
    var srtClicked = false;
    try { $id('downloadSrt').fire('click'); srtClicked = true; } catch (e) { srtClicked = 'error: ' + e.message; }
    ok('script: srt download ran', srtClicked === true, srtClicked);

    /* ---- tool 1: sample image paints and diagnoses ---- */
    var clicked = true;
    try { $id('sampleBtn').fire('click'); } catch (e) { clicked = 'error: ' + e.message; }
    ok('thumb: sample painted', clicked === true, clicked);
    ok('thumb: diag rows', $id('diag').children.length >= 8, $id('diag').children.length);
    ok('thumb: diag summary', txt('diagCount').length > 0, txt('diagCount'));
    ok('thumb: export enabled', $id('exportBtn').disabled === false, $id('exportBtn').disabled);

    /* ---- export path ---- */
    var exported = true;
    try { $id('exportBtn').fire('click'); } catch (e) { exported = 'error: ' + e.message; }
    ok('thumb: export ran', exported === true, exported);

    /* ---- language switch re-renders in English ---- */
    var langOk = true;
    try {
      $id('langToggle').fire('click');
    } catch (e) { langOk = 'error: ' + e.message; }
    ok('lang: switch ran', langOk === true, langOk);
    ok('lang: html lang changed', document.documentElement.getAttribute('data-lang') === 'en',
       document.documentElement.getAttribute('data-lang'));
    ok('lang: score still rendered', parseInt(txt('scoreNum'), 10) > 0, txt('scoreNum'));
    ok('lang: factors in english', $id('factors').children[0].children[1].textContent.indexOf('Length') >= 0,
       $id('factors').children[0].children[1].textContent);

    /* ---- theme toggle ---- */
    $id('themeToggle').fire('click');
    ok('theme: toggled to light', document.documentElement.getAttribute('data-theme') === 'light',
       document.documentElement.getAttribute('data-theme'));

    /* ---- zoom control ---- */
    var zoom = $id('zoom');
    zoom.value = '150';
    var zoomOk = true;
    try { zoom.fire('input'); } catch (e) { zoomOk = 'error: ' + e.message; }
    ok('zoom: input ran', zoomOk === true, zoomOk);
    ok('zoom: label updated', txt('zoomVal') === '150%', txt('zoomVal'));

    /* ---- reset ---- */
    var resetOk = true;
    try { $id('resetBtn').fire('click'); } catch (e) { resetOk = 'error: ' + e.message; }
    ok('reset: ran', resetOk === true, resetOk);
    ok('reset: export disabled again', $id('exportBtn').disabled === true, $id('exportBtn').disabled);
  } catch (e) {
    R.push({ name: 'unexpected exception', pass: false, detail: e && (e.stack || e.message) });
  }

  var fails = R.filter(function (r) { return !r.pass; });
  globalThis.__RESULT__ = JSON.stringify({ total: R.length, failed: fails.length, rows: R });
})();
