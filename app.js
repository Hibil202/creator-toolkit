/* =============================================================================
 * HookCraft — YouTube & Shorts Creator Toolkit
 * Vanilla JS, no dependencies. Every thumbnail stays inside the browser:
 * images are read with FileReader and drawn on canvas, never uploaded.
 * ========================================================================== */
(function () {
  'use strict';

  /* ------------------------------------------------------------------ utils */
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var clamp = function (v, a, b) { return v < a ? a : v > b ? b : v; };
  var docEl = document.documentElement;

  function lang() { return docEl.getAttribute('data-lang') === 'en' ? 'en' : 'ko'; }

  var T = {
    ko: {
      copied: '복사했습니다',
      copyFail: '복사가 막혔습니다. 직접 선택해 복사해 주세요.',
      noImg: '먼저 이미지를 올려 주세요.',
      badImg: '이 파일은 이미지로 열 수 없습니다.',
      exported: '저장했습니다',
      bigFile: '모바일 앱 업로드는 2MB 제한이 있습니다. PC에서 올리면 50MB까지 가능합니다.',
      placeholder: '이미지를 올려 주세요',
      zoneHit: '가려짐 위험',
      zoneWarn: '주의',
      zoneClear: '여유',
      diagNone: '가려지는 영역이 없습니다. 이대로 올려도 좋습니다.',
      diagSome: '{n}곳에 중요한 요소가 걸립니다',
      diagPct: '영역 안 대비 {p}%',
      ok: '좋음',
      warn: '보통',
      fail: '약함',
      scoreStrong: '강한 제목',
      scoreMid: '무난한 제목',
      scoreWeak: '약한 제목',
      chars: '자',
      detected: '감지',
      limit60: '60초 한도',
      limit180: '3분 한도',
      over: '한도 초과',
      within: '한도 안',
      capsEmpty: '대본을 붙여 넣으면 자막 컷이 만들어집니다.',
      copyCaps: '자막을 복사했습니다',
      srtDone: 'SRT 파일을 저장했습니다',
      emptyTitle: '제목을 입력하면 항목별 점수가 나옵니다.',
      smallSrc: '원본이 {w}px이라 확대 저장됩니다. 원본 크기에 가까운 쪽이 더 선명합니다.'
    },
    en: {
      copied: 'Copied',
      copyFail: 'Copy was blocked — please select and copy manually.',
      noImg: 'Add an image first.',
      badImg: 'That file could not be opened as an image.',
      exported: 'Saved',
      bigFile: 'Mobile uploads are capped at 2 MB. Uploading from a computer allows 50 MB.',
      placeholder: 'Add an image',
      zoneHit: 'Covered',
      zoneWarn: 'Watch',
      zoneClear: 'Clear',
      diagNone: 'Nothing important is covered. Good to upload.',
      diagSome: 'Important detail sits under the UI in {n} place(s)',
      diagPct: 'Contrast inside zone: {p}%',
      ok: 'Good',
      warn: 'Fair',
      fail: 'Weak',
      scoreStrong: 'Strong title',
      scoreMid: 'Decent title',
      scoreWeak: 'Weak title',
      chars: ' chars',
      detected: 'detected',
      limit60: '60-second mark',
      limit180: '3-minute mark',
      over: 'over the mark',
      within: 'inside the mark',
      capsEmpty: 'Paste a script to build caption chunks.',
      copyCaps: 'Captions copied',
      srtDone: 'SRT file saved',
      emptyTitle: 'Type a title to see the breakdown.',
      smallSrc: 'The source is {w}px wide, so this is upscaled. Exporting near the source size stays sharper.'
    }
  };
  function t(k) { return (T[lang()] || T.ko)[k] || k; }

  function toast(msg) {
    var el = $('#toast');
    if (!el) return;
    el.textContent = msg;
    el.classList.add('show');
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { el.classList.remove('show'); }, 2200);
  }

  function copyText(str) {
    var done = function () { toast(t('copied')); };
    var fail = function () { toast(t('copyFail')); };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(str).then(done, function () { legacyCopy(str) ? done() : fail(); });
    } else {
      legacyCopy(str) ? done() : fail();
    }
  }
  function legacyCopy(str) {
    try {
      var ta = document.createElement('textarea');
      ta.value = str;
      ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;left:-9999px;top:0';
      document.body.appendChild(ta);
      ta.select();
      var ok = document.execCommand('copy');
      document.body.removeChild(ta);
      return ok;
    } catch (e) { return false; }
  }

  function downloadBlob(blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }

  /* ------------------------------------------------------- language & theme */
  function setLang(next, persist) {
    docEl.setAttribute('data-lang', next);
    docEl.setAttribute('lang', next);
    var ko = $('#langKo'), en = $('#langEn');
    if (ko) ko.className = next === 'ko' ? 'on' : '';
    if (en) en.className = next === 'en' ? 'on' : '';
    $$('[data-sample-title]').forEach(function (el) {
      el.textContent = next === 'ko'
        ? '휠체어로 처음 혼자 지하철 탄 날, 내가 몰랐던 3가지'
        : 'The day I took the subway alone in a wheelchair — 3 things nobody told me';
    });
    if (persist) { try { localStorage.setItem('hc-lang', next); } catch (e) {} }
    renderAll();
  }

  function setTheme(next, persist) {
    docEl.setAttribute('data-theme', next);
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', next === 'dark' ? '#0a0d13' : '#f4f6fb');
    if (persist) { try { localStorage.setItem('hc-theme', next); } catch (e) {} }
  }

  $('#langToggle').addEventListener('click', function () {
    setLang(lang() === 'ko' ? 'en' : 'ko', true);
  });
  $('#themeToggle').addEventListener('click', function () {
    setTheme(docEl.getAttribute('data-theme') === 'light' ? 'dark' : 'light', true);
  });

  /* ---------------------------------------------------------------- ad slots */
  function mountAds() {
    var cfg = (window.HC_CONFIG || {}).ads || {};
    var slots = $$('.ad-slot');
    if (!cfg.enabled) { slots.forEach(function (s) { s.remove(); }); return; }
    slots.forEach(function (host) {
      var key = host.getAttribute('data-ad-slot');
      if (cfg.provider === 'adsense') {
        var ins = document.createElement('ins');
        ins.className = 'adsbygoogle';
        ins.style.display = 'block';
        ins.setAttribute('data-ad-client', (cfg.adsense || {}).client || '');
        ins.setAttribute('data-ad-slot', ((cfg.adsense || {}).slots || {})[key] || '');
        ins.setAttribute('data-ad-format', 'auto');
        ins.setAttribute('data-full-width-responsive', 'true');
        host.appendChild(ins);
        if (!window.__hcAdsBooted) {
          window.__hcAdsBooted = true;
          var s = document.createElement('script');
          s.async = true;
          s.src = 'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' +
            encodeURIComponent((cfg.adsense || {}).client || '');
          s.crossOrigin = 'anonymous';
          document.head.appendChild(s);
        }
        try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
      } else if (cfg.provider === 'adfit') {
        var unit = document.createElement('ins');
        unit.className = 'kakao_ad_area';
        unit.style.display = 'none';
        unit.setAttribute('data-ad-unit', (cfg.adfit || {}).unit || '');
        unit.setAttribute('data-ad-width', '320');
        unit.setAttribute('data-ad-height', '100');
        host.appendChild(unit);
        if (!window.__hcAdfitBooted) {
          window.__hcAdfitBooted = true;
          var a = document.createElement('script');
          a.async = true;
          a.src = (cfg.adfit || {}).script || '';
          document.head.appendChild(a);
        }
      }
    });
  }

  /* -------------------------------------------------------------- gear banner */
  function mountGear() {
    var host = $('#gearGrid');
    if (!host) return;
    var cfg = (window.HC_CONFIG || {}).affiliates || {};
    var gear = $('#gear');
    if (!cfg.enabled) { if (gear) gear.remove(); return; }
    host.textContent = '';
    var L = lang();
    (cfg.items || []).forEach(function (it) {
      var a = document.createElement('a');
      a.className = 'gear-item';
      a.href = it.url || '#';
      a.target = '_blank';
      a.rel = 'sponsored noopener noreferrer';
      var tt = document.createElement('span');
      tt.className = 'gt';
      tt.textContent = (it.title || {})[L] || (it.title || {}).ko || '';
      var dd = document.createElement('span');
      dd.className = 'gd';
      dd.textContent = (it.desc || {})[L] || (it.desc || {}).ko || '';
      var go = document.createElement('span');
      go.className = 'go';
      go.textContent = ((it.cta || {})[L] || (it.cta || {}).ko || '→') + ' →';
      a.appendChild(tt); a.appendChild(dd); a.appendChild(go);
      host.appendChild(a);
    });
  }

  /* =========================================================================
   * TOOL 1 — thumbnail preview & safe zones
   * ======================================================================= */
  var ZONES = {
    desktop: [
      { id: 'dur', rect: [0.78, 0.78, 0.22, 0.22], label: { ko: '재생시간 배지', en: 'Duration badge' } },
      { id: 'progress', rect: [0, 0.95, 1, 0.05], label: { ko: '진행 바', en: 'Progress bar' } },
      { id: 'hover', rect: [0.80, 0, 0.20, 0.20], label: { ko: '저장·대기열 아이콘', en: 'Save / queue icons' } }
    ],
    mobile: [
      { id: 'dur', rect: [0.76, 0.76, 0.24, 0.24], label: { ko: '재생시간 배지', en: 'Duration badge' } },
      { id: 'progress', rect: [0, 0.95, 1, 0.05], label: { ko: '진행 바', en: 'Progress bar' } }
    ],
    shorts: [
      { id: 'rail', rect: [0.79, 0.36, 0.21, 0.50], label: { ko: '좋아요·댓글 버튼', en: 'Action rail' } },
      { id: 'bottom', rect: [0, 0.74, 1, 0.26], label: { ko: '채널명·설명', en: 'Channel & caption' } },
      { id: 'top', rect: [0, 0, 1, 0.09], label: { ko: '상단 표시줄', en: 'Top bar' } }
    ],
    watch: [
      { id: 'controls', rect: [0, 0.78, 1, 0.22], label: { ko: '플레이어 컨트롤', en: 'Player controls' } },
      { id: 'top', rect: [0, 0, 1, 0.16], label: { ko: '상단 오버레이', en: 'Top overlay' } }
    ]
  };

  var IMG = {
    src: null, w: 0, h: 0, name: '', bytes: 0,
    zoom: 1, ox: 0, oy: 0, showZones: true, theme: 'dark', diag: {}
  };

  var CANVASES = [
    { id: 'cv-desktop', ar: 16 / 9, mode: 'desktop' },
    { id: 'cv-mobile', ar: 16 / 9, mode: 'mobile' },
    { id: 'cv-watch', ar: 16 / 9, mode: 'watch' },
    { id: 'cv-shorts', ar: 9 / 16, mode: 'shorts' }
  ];

  function srcRect(ar) {
    var iw = IMG.w, ih = IMG.h;
    if (!iw || !ih) return null;
    var sw, sh;
    if (iw / ih > ar) { sh = ih; sw = ih * ar; } else { sw = iw; sh = iw / ar; }
    sw = sw / IMG.zoom; sh = sh / IMG.zoom;
    if (sw > iw) sw = iw;
    if (sh > ih) sh = ih;
    var maxX = iw - sw, maxY = ih - sh;
    return [maxX * (0.5 + IMG.ox / 2), maxY * (0.5 + IMG.oy / 2), sw, sh];
  }

  function paint(cv, ar, mode) {
    var ctx = cv.getContext('2d');
    var w = cv.width, h = cv.height;
    ctx.save();
    ctx.clearRect(0, 0, w, h);
    if (!IMG.src) {
      var g = ctx.createLinearGradient(0, 0, w, h);
      g.addColorStop(0, '#1b2333');
      g.addColorStop(1, '#2a1b2e');
      ctx.fillStyle = g;
      ctx.fillRect(0, 0, w, h);
      ctx.strokeStyle = 'rgba(255,255,255,0.10)';
      ctx.lineWidth = 2;
      ctx.setLineDash([9, 9]);
      ctx.strokeRect(8, 8, w - 16, h - 16);
      ctx.setLineDash([]);
      ctx.fillStyle = 'rgba(255,255,255,0.45)';
      ctx.font = '600 ' + Math.round(w / 18) + 'px system-ui, sans-serif';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(t('placeholder'), w / 2, h / 2 - w / 26);
      ctx.font = '700 ' + Math.round(w / 26) + 'px ui-monospace, monospace';
      ctx.fillStyle = 'rgba(255,255,255,0.3)';
      ctx.fillText(mode === 'shorts' ? '9:16' : '16:9', w / 2, h / 2 + w / 16);
      ctx.restore();
      return;
    }
    var r = srcRect(ar);
    try {
      ctx.drawImage(IMG.src, r[0], r[1], r[2], r[3], 0, 0, w, h);
    } catch (e) { /* ignore broken decode */ }
    ctx.restore();
  }

  function buildZones(mode) {
    var layer = $('#zones-' + mode);
    if (!layer) return;
    layer.textContent = '';
    var L = lang();
    ZONES[mode].forEach(function (z) {
      var d = document.createElement('div');
      d.className = 'zone';
      d.setAttribute('data-zone', z.id);
      d.style.left = (z.rect[0] * 100) + '%';
      d.style.top = (z.rect[1] * 100) + '%';
      d.style.width = (z.rect[2] * 100) + '%';
      d.style.height = (z.rect[3] * 100) + '%';
      var b = document.createElement('b');
      b.textContent = z.label[L] || z.label.ko;
      d.appendChild(b);
      layer.appendChild(d);
    });
    layer.hidden = !IMG.showZones;
  }

  /* gradient / edge map used by the zone report */
  var _mask = document.createElement('canvas');
  function edgeMap(cv) {
    var w = 128, h = Math.max(8, Math.round(128 * cv.height / cv.width));
    _mask.width = w; _mask.height = h;
    var c = _mask.getContext('2d', { willReadFrequently: true });
    c.clearRect(0, 0, w, h);
    c.drawImage(cv, 0, 0, w, h);
    var d;
    try { d = c.getImageData(0, 0, w, h).data; } catch (e) { return null; }
    var L = new Float32Array(w * h);
    for (var i = 0; i < w * h; i++) {
      L[i] = 0.299 * d[i * 4] + 0.587 * d[i * 4 + 1] + 0.114 * d[i * 4 + 2];
    }
    var g = new Float32Array(w * h);
    for (var y = 1; y < h - 1; y++) {
      for (var x = 1; x < w - 1; x++) {
        var idx = y * w + x;
        var gx = L[idx + 1] - L[idx - 1];
        var gy = L[idx + w] - L[idx - w];
        g[idx] = Math.sqrt(gx * gx + gy * gy);
      }
    }
    return { g: g, w: w, h: h };
  }

  function zoneInk(map, rect) {
    if (!map) return 0;
    var x0 = Math.floor(rect[0] * map.w), x1 = Math.ceil((rect[0] + rect[2]) * map.w);
    var y0 = Math.floor(rect[1] * map.h), y1 = Math.ceil((rect[1] + rect[3]) * map.h);
    var n = 0, hit = 0;
    for (var y = y0; y < y1; y++) {
      for (var x = x0; x < x1; x++) {
        n++;
        if (map.g[y * map.w + x] > 26) hit++;
      }
    }
    return n ? hit / n : 0;
  }

  function analyse() {
    var out = { modes: {}, hits: 0 };
    CANVASES.forEach(function (c) {
      var cv = document.getElementById(c.id);
      if (!cv) return;
      var map = edgeMap(cv);
      var rows = [];
      ZONES[c.mode].forEach(function (z) {
        var ratio = IMG.src ? zoneInk(map, z.rect) : 0;
        var level = ratio > 0.11 ? 'err' : ratio > 0.045 ? 'warn' : 'ok';
        if (level === 'err') out.hits++;
        rows.push({ id: z.id, label: z.label, ratio: ratio, level: level });
      });
      out.modes[c.mode] = rows;
    });
    return out;
  }

  function drawDiag() {
    var host = $('#diag');
    var count = $('#diagCount');
    if (!host) return;
    host.textContent = '';
    var L = lang();
    if (!IMG.src) {
      var e = document.createElement('div');
      e.className = 'empty';
      e.textContent = L === 'ko' ? '이미지를 올리면 영역별 진단이 표시됩니다.' : 'Upload an image to see the per-zone result.';
      host.appendChild(e);
      if (count) { count.className = 'pill neutral'; count.textContent = '—'; }
      return;
    }
    var res = analyse();
    IMG.diag = res;
    var modeNames = {
      desktop: { ko: 'PC 홈', en: 'Desktop' },
      mobile: { ko: '모바일', en: 'Mobile' },
      shorts: { ko: '쇼츠', en: 'Shorts' },
      watch: { ko: '시청 페이지', en: 'Watch' }
    };
    Object.keys(res.modes).forEach(function (mode) {
      res.modes[mode].forEach(function (r) {
        var z = $('#zones-' + mode + ' [data-zone="' + r.id + '"]');
        if (z) {
          z.classList.toggle('is-hit', r.level === 'err');
          z.classList.toggle('is-clear', r.level === 'ok');
        }
        var row = document.createElement('div');
        row.className = 'diag-row';
        var m = document.createElement('span');
        m.className = 'mode';
        m.textContent = modeNames[mode][L] || modeNames[mode].ko;
        var area = document.createElement('span');
        area.className = 'area';
        area.textContent = r.label[L] || r.label.ko;
        var small = document.createElement('small');
        small.textContent = t('diagPct').replace('{p}', Math.round(r.ratio * 100));
        area.appendChild(small);
        var pill = document.createElement('span');
        pill.className = 'pill ' + (r.level === 'err' ? 'err' : r.level === 'warn' ? 'warn' : 'ok');
        pill.textContent = r.level === 'err' ? t('zoneHit') : r.level === 'warn' ? t('zoneWarn') : t('zoneClear');
        row.appendChild(m); row.appendChild(area); row.appendChild(pill);
        host.appendChild(row);
      });
    });
    if (count) {
      if (res.hits > 0) {
        count.className = 'pill err';
        count.textContent = t('diagSome').replace('{n}', res.hits);
      } else {
        count.className = 'pill ok';
        count.textContent = t('diagNone');
      }
    }
  }

  function renderPreviews(full) {
    CANVASES.forEach(function (c) {
      var cv = document.getElementById(c.id);
      if (cv) paint(cv, c.ar, c.mode);
      if (full !== false) buildZones(c.mode);
    });
    // feed theme per preview
    $$('[data-pv]').forEach(function (pv) {
      var yt = pv.classList.contains('yt') ? pv : pv.querySelector('.yt, .watch, .phone-screen');
      if (!yt) return;
      var surface = pv.classList.contains('yt') ? pv : pv.querySelector('.yt') || pv.querySelector('.watch');
      if (!surface) return;
      if (IMG.theme === 'light') {
        surface.style.setProperty('--yt-bg', '#ffffff');
        surface.style.setProperty('--yt-text', '#0f0f0f');
        surface.style.setProperty('--yt-soft', '#606060');
      } else {
        surface.style.removeProperty('--yt-bg');
        surface.style.removeProperty('--yt-text');
        surface.style.removeProperty('--yt-soft');
      }
    });
    var info = $('#fileInfo');
    if (full === false) return;
    if (info) {
      info.textContent = '';
      if (IMG.src) {
        var parts = [IMG.name, IMG.w + '×' + IMG.h, IMG.bytes ? (IMG.bytes / 1048576).toFixed(2) + ' MB' : ''];
        parts.filter(Boolean).forEach(function (p) {
          var b = document.createElement('b');
          b.textContent = p;
          info.appendChild(b);
        });
      }
    }
    var exp = $('#exportBtn');
    if (exp) exp.disabled = !IMG.src;
    drawDiag();
  }

  function renderAll() {
    renderPreviews();
    renderTemplates();
    updateTitle();
    updateScript();
  }

  function loadFile(file) {
    if (!file) return;
    if (!/^image\//.test(file.type) && !/\.(png|jpe?g|webp|gif|svg)$/i.test(file.name)) {
      toast(t('badImg'));
      return;
    }
    var reader = new FileReader();
    reader.onload = function (ev) {
      var img = new Image();
      img.onload = function () {
        IMG.src = img;
        IMG.w = img.naturalWidth || img.width;
        IMG.h = img.naturalHeight || img.height;
        IMG.name = file.name;
        IMG.bytes = file.size;
        IMG.zoom = 1; IMG.ox = 0; IMG.oy = 0;
        var z = $('#zoom'); if (z) z.value = 100;
        var zv = $('#zoomVal'); if (zv) zv.textContent = '100%';
        renderPreviews();
      };
      img.onerror = function () { toast(t('badImg')); };
      img.src = ev.target.result;
    };
    reader.readAsDataURL(file);
  }

  function sampleImage() {
    var c = document.createElement('canvas');
    c.width = 1280; c.height = 720;
    var x = c.getContext('2d');
    var g = x.createLinearGradient(0, 0, 1280, 720);
    g.addColorStop(0, '#0d1a33');
    g.addColorStop(0.5, '#3a1450');
    g.addColorStop(1, '#5b1327');
    x.fillStyle = g; x.fillRect(0, 0, 1280, 720);
    var rg = x.createRadialGradient(930, 250, 20, 930, 250, 300);
    rg.addColorStop(0, 'rgba(255,90,130,0.65)');
    rg.addColorStop(1, 'rgba(255,90,130,0)');
    x.fillStyle = rg; x.fillRect(560, 0, 720, 560);
    x.fillStyle = 'rgba(255,255,255,0.9)';
    x.beginPath(); x.arc(185, 190, 78, 0, Math.PI * 2); x.fill();
    x.fillStyle = '#111';
    x.beginPath(); x.arc(162, 176, 10, 0, Math.PI * 2); x.fill();
    x.beginPath(); x.arc(210, 176, 10, 0, Math.PI * 2); x.fill();
    x.lineWidth = 9; x.strokeStyle = '#111';
    x.beginPath(); x.arc(185, 205, 34, 0.15 * Math.PI, 0.85 * Math.PI); x.stroke();
    x.textAlign = 'left'; x.textBaseline = 'alphabetic';
    x.fillStyle = '#ffffff';
    x.shadowColor = 'rgba(0,0,0,0.55)'; x.shadowBlur = 26;
    x.font = '900 132px system-ui, "Segoe UI", Arial, sans-serif';
    x.fillText('3 SECONDS', 300, 300);
    x.fillStyle = '#ffd166';
    x.fillText('OR GONE', 300, 440);
    x.shadowBlur = 0;
    x.fillStyle = 'rgba(255,255,255,0.86)';
    x.font = '700 44px system-ui, Arial, sans-serif';
    x.fillText('the only hook that matters', 300, 530);
    x.font = '700 36px ui-monospace, monospace';
    x.fillStyle = 'rgba(255,255,255,0.75)';
    x.fillText('hook #1', 1040, 640);   // sits in the duration-badge corner on purpose
    IMG.src = c; IMG.w = 1280; IMG.h = 720;
    IMG.name = 'sample-thumbnail.png';
    IMG.bytes = 0;
    IMG.zoom = 1; IMG.ox = 0; IMG.oy = 0;
    var z2 = $('#zoom'); if (z2) z2.value = 100;
    var zv2 = $('#zoomVal'); if (zv2) zv2.textContent = '100%';
    renderPreviews();
  }

  /* -------- tool 1 wiring -------- */
  (function wireThumb() {
    var dz = $('#dropzone'), input = $('#fileInput');
    if (!dz || !input) return;
    input.addEventListener('change', function () { loadFile(input.files && input.files[0]); });
    ['dragenter', 'dragover'].forEach(function (ev) {
      dz.addEventListener(ev, function (e) { e.preventDefault(); dz.classList.add('is-drag'); });
    });
    ['dragleave', 'drop'].forEach(function (ev) {
      dz.addEventListener(ev, function (e) { e.preventDefault(); dz.classList.remove('is-drag'); });
    });
    dz.addEventListener('drop', function (e) {
      var f = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
      loadFile(f);
    });
    window.addEventListener('paste', function (e) {
      var items = e.clipboardData && e.clipboardData.items;
      if (!items) return;
      for (var i = 0; i < items.length; i++) {
        if (items[i].type.indexOf('image') === 0) {
          loadFile(items[i].getAsFile());
          break;
        }
      }
    });

    var sample = $('#sampleBtn');
    if (sample) sample.addEventListener('click', sampleImage);
    var reset = $('#resetBtn');
    if (reset) reset.addEventListener('click', function () {
      IMG.src = null; IMG.w = 0; IMG.h = 0; IMG.name = ''; IMG.bytes = 0;
      IMG.zoom = 1; IMG.ox = 0; IMG.oy = 0;
      if (input) input.value = '';
      var z = $('#zoom'); if (z) z.value = 100;
      var zv = $('#zoomVal'); if (zv) zv.textContent = '100%';
      renderPreviews();
    });

    var zoom = $('#zoom');
    if (zoom) zoom.addEventListener('input', function () {
      IMG.zoom = clamp(parseInt(zoom.value, 10) / 100, 1, 2.2);
      var zv = $('#zoomVal'); if (zv) zv.textContent = Math.round(IMG.zoom * 100) + '%';
      renderPreviews();
    });

    var seg = $('#pvThemeSeg');
    if (seg) seg.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-theme-val]');
      if (!b) return;
      IMG.theme = b.getAttribute('data-theme-val');
      $$('button[data-theme-val]', seg).forEach(function (x) {
        x.setAttribute('aria-pressed', x === b ? 'true' : 'false');
      });
      renderPreviews();
    });

    var zt = $('#zoneToggle');
    if (zt) zt.addEventListener('change', function () {
      IMG.showZones = zt.checked;
      $$('.zone-layer').forEach(function (l) { l.hidden = !IMG.showZones; });
    });

    // drag to reposition inside any preview
    var dragging = null;
    $$('[data-drag]').forEach(function (el) {
      el.addEventListener('pointerdown', function (e) {
        if (!IMG.src) return;
        dragging = { el: el, x: e.clientX, y: e.clientY, ox: IMG.ox, oy: IMG.oy };
        el.setPointerCapture && el.setPointerCapture(e.pointerId);
        el.style.cursor = 'grabbing';
      });
    });
    window.addEventListener('pointermove', function (e) {
      if (!dragging) return;
      var r = dragging.el.getBoundingClientRect();
      IMG.ox = clamp(dragging.ox - (e.clientX - dragging.x) / r.width * 2, -1, 1);
      IMG.oy = clamp(dragging.oy - (e.clientY - dragging.y) / r.height * 2, -1, 1);
      renderPreviews(false);
    });
    window.addEventListener('pointerup', function () {
      if (dragging && dragging.el) dragging.el.style.cursor = '';
      if (dragging) renderPreviews();
      dragging = null;
    });

    var exp = $('#exportBtn');
    if (exp) exp.addEventListener('click', function () {
      if (!IMG.src) { toast(t('noImg')); return; }
      var size = parseInt(($('#exportSize') || {}).value || '1280', 10);
      var w = size, h = Math.round(size * 9 / 16);
      var cv = document.createElement('canvas');
      cv.width = w; cv.height = h;
      var ctx = cv.getContext('2d');
      var r = srcRect(16 / 9);
      if (r) ctx.drawImage(IMG.src, r[0], r[1], r[2], r[3], 0, 0, w, h);
      cv.toBlob(function (blob) {
        if (!blob) return;
        var base = (IMG.name || 'thumbnail').replace(/\.[^.]+$/, '');
        downloadBlob(blob, base + '-' + w + 'x' + h + '.jpg');
        var mb = blob.size / 1048576;
        toast(t('exported') + ' · ' + mb.toFixed(2) + ' MB');
        if (IMG.w < w) setTimeout(function () { toast(t('smallSrc').replace('{w}', IMG.w)); }, 2400);
        else if (mb > 2) setTimeout(function () { toast(t('bigFile')); }, 2400);
      }, 'image/jpeg', 0.92);
    });
  })();

  /* =========================================================================
   * TOOL 2 — title length & CTR
   * ======================================================================= */
  var POWER_KO = ['비밀', '충격', '진짜', '결국', '아무도', '모르는', '솔직히', '실수', '후회', '최악', '최고',
    '돈', '월급', '만원', '무료', '공짜', '지금', '당장', '절대', '위험', '손해', '이유', '방법', '비교', '반전'];
  var POWER_EN = ['secret', 'nobody', 'actually', 'truth', 'stop', 'never', 'always', 'mistake', 'wrong',
    'free', 'cheap', 'fast', 'worst', 'best', 'why', 'how', 'before', 'after', 'proof', 'test', 'real', 'hate'];

  var QUESTION_RE = /(\?|？|인가요|일까|까요|나요|을까|why|how|what|when|which|who|should|can i|do you|does)/i;
  var CURIOSITY_RE = /(이유|방법|비밀|진짜|아무도|모르는|대부분|실수|반전|정체|알고|비교|후회|몰랐|알려|왜|어떻게|nobody|secret|why|how|mistake|truth|wrong|nobody|apparently|actually|reason)/i;

  function detectLangOf(text) {
    var ko = (text.match(/[\u1100-\u11FF\u3131-\u318E\uAC00-\uD7A3]/g) || []).length;
    var en = (text.match(/[A-Za-z]/g) || []).length;
    if (!ko && !en) return 'ko';
    return ko * 2 >= en ? 'ko' : 'en';
  }

  function linearScore(v, lo, hi) { // 0 below lo, 1 above hi
    if (v <= lo) return 0;
    if (v >= hi) return 1;
    return (v - lo) / (hi - lo);
  }

  function scoreTitle(title, basis) {
    // L is the language of the title: it picks the thresholds, the units and the word bank.
    // U is the language of the interface: it decides how the labels and notes read.
    var L = basis === 'auto' || !basis ? detectLangOf(title) : basis;
    var U = lang();
    var X = function (ko, en) { return U === 'ko' ? ko : en; };
    var len = Array.from(title.trim()).length;
    var soft = L === 'ko' ? 45 : 55;
    var hard = L === 'ko' ? 50 : 60;
    var factors = [];

    // 1. length (20)
    var lenPts;
    if (len === 0) lenPts = 0;
    else if (len <= soft) lenPts = len < 12 ? 11 : 20;
    else if (len <= hard) lenPts = 16;
    else lenPts = Math.max(0, 20 - (len - hard) * 0.6);
    factors.push({
      key: 'length', max: 20, pts: Math.round(lenPts),
      status: lenPts >= 16 ? 'pass' : lenPts >= 10 ? 'warn' : 'fail',
      label: X('길이', 'Length'),
      note: X(soft + '~' + hard + '자 권장 · 지금 ' + len + '자',
              soft + '–' + hard + ' characters · now ' + len)
    });

    // 2. number (15)
    var hasNum = /\d/.test(title) || /(하나|둘|셋|세 가지|두 가지|한 가지|one|two|three|five)/i.test(title);
    factors.push({
      key: 'number', max: 15, pts: hasNum ? 15 : 0, status: hasNum ? 'pass' : 'fail',
      label: X('숫자', 'Number'),
      note: hasNum ? X('구체적인 수치가 신뢰를 만듭니다', 'A concrete number builds trust')
        : X('3가지·7일·1,000원처럼 숫자를 넣어 보세요', 'Add a figure: 3 ways, 7 days, $100')
    });

    // 3. question (12)
    var isQ = QUESTION_RE.test(title);
    factors.push({
      key: 'question', max: 12, pts: isQ ? 12 : 0, status: isQ ? 'pass' : 'warn',
      label: X('질문', 'Question'),
      note: isQ ? X('질문형은 시선을 멈춥니다', 'A question stops the scroll')
        : X('물음표나 “~까요?”를 시도해 보세요', 'Try a “?” or “should you…?”')
    });

    // 4. curiosity gap (15)
    var curios = (title.match(new RegExp(CURIOSITY_RE.source, 'gi')) || []).length;
    factors.push({
      key: 'curiosity', max: 15, pts: Math.min(15, curios * 7),
      status: curios >= 2 ? 'pass' : curios === 1 ? 'warn' : 'fail',
      label: X('호기심 갭', 'Curiosity gap'),
      note: curios >= 2 ? X('결과를 궁금하게 만드는 장치가 있습니다', 'You leave a gap worth closing')
        : X('“이유·방법·아무도 모르는” 같은 열린 정보를 남기세요',
            'Promise something left unsaid: why, how, nobody tells you')
    });

    // 5. power words (13)
    var bank = L === 'ko' ? POWER_KO : POWER_EN;
    var hits = bank.filter(function (w) { return title.toLowerCase().indexOf(w.toLowerCase()) >= 0; });
    factors.push({
      key: 'power', max: 13, pts: Math.min(13, hits.length * 6),
      status: hits.length >= 2 ? 'pass' : hits.length === 1 ? 'warn' : 'fail',
      label: X('감정·강조어', 'Power words'),
      note: hits.length ? hits.slice(0, 3).join(', ')
        : X('손해·실수·반전 같은 감정 단어를 하나 넣어 보세요',
            'Add one emotional word: mistake, never, actually')
    });

    // 6. label / brackets (10)
    var hasBracket = /[\[\(【「『]/.test(title);
    factors.push({
      key: 'bracket', max: 10, pts: hasBracket ? 10 : 0, status: hasBracket ? 'pass' : 'warn',
      label: X('구분 라벨', 'Label'),
      note: hasBracket ? X('앞머리 라벨이 시리즈를 알려 줍니다', 'A front label signals the series')
        : X('[쇼츠] · (실화) 같은 라벨을 앞에 두세요', 'Try [Shorts] or (True story) up front')
    });

    // 7. front-loading (15)
    var head = Array.from(title).slice(0, 18).join('');
    var headStrong = /\d/.test(head) || bank.some(function (w) { return head.toLowerCase().indexOf(w.toLowerCase()) >= 0; });
    factors.push({
      key: 'front', max: 15, pts: headStrong ? 15 : 0, status: headStrong ? 'pass' : 'warn',
      label: X('앞머리 배치', 'Front-loading'),
      note: headStrong ? X('모바일에서 잘리기 전에 핵심이 보입니다', 'The point survives mobile truncation')
        : X('가장 센 단어를 앞 18자 안으로 옮기세요', 'Move the strongest words into the first 18 characters')
    });

    var score = factors.reduce(function (a, f) { return a + f.pts; }, 0);
    return { score: Math.round(clamp(score, 0, 100)), lang: L, len: len, factors: factors };
  }

  function truncateSplit(title, limit) {
    var chars = Array.from(title);
    if (chars.length <= limit) return { shown: title, hidden: '' };
    return { shown: chars.slice(0, limit).join(''), hidden: chars.slice(limit).join('') };
  }

  function paintTitlePreview(el, title, limit) {
    if (!el) return;
    el.textContent = '';
    if (!title.trim()) { el.textContent = '—'; return; }
    var parts = truncateSplit(title, limit);
    el.appendChild(document.createTextNode(parts.shown));
    if (parts.hidden) {
      var s = document.createElement('span');
      s.className = 'cut';
      s.textContent = parts.hidden;
      el.appendChild(s);
    }
  }

  function statusIcon(st) { return st === 'pass' ? '✓' : st === 'warn' ? '!' : '✕'; }

  function updateTitle() {
    var input = $('#titleInput');
    if (!input) return;
    var val = input.value || '';
    var basis = ($('#titleLang') || {}).value || 'auto';
    var res = scoreTitle(val, basis);

    var count = $('#titleCount');
    if (count) count.textContent = res.len;
    var hint = $('#titleHint');
    if (hint) hint.textContent = res.len + ' / 100';
    var meter = $('#titleMeter');
    if (meter) meter.style.width = clamp(res.len, 0, 100) + '%';
    var safe = $('#titleSafe');
    if (safe) {
      var lo = res.lang === 'ko' ? 45 : 55;
      safe.style.left = lo + '%';
      safe.style.width = '5%';
    }

    var L = res.lang;
    paintTitlePreview($('#tpMobile'), val, L === 'ko' ? 42 : 55);
    paintTitlePreview($('#tpDesktop'), val, L === 'ko' ? 56 : 70);
    paintTitlePreview($('#tpSearch'), val, L === 'ko' ? 60 : 70);

    var arc = $('#scoreArc');
    var num = $('#scoreNum');
    if (num) num.textContent = res.score;
    if (arc) {
      var c = 2 * Math.PI * 58;
      arc.setAttribute('stroke-dasharray', c.toFixed(1));
      arc.setAttribute('stroke-dashoffset', (c * (1 - res.score / 100)).toFixed(1));
    }
    var label = $('#scoreLabel');
    if (label) {
      label.className = 'pill ' + (res.score >= 80 ? 'ok' : res.score >= 55 ? 'warn' : 'err');
      label.textContent = res.score >= 80 ? t('scoreStrong') : res.score >= 55 ? t('scoreMid') : t('scoreWeak');
    }

    var host = $('#factors');
    if (!host) return;
    host.textContent = '';
    if (!val.trim()) {
      var e = document.createElement('div');
      e.className = 'empty';
      e.textContent = t('emptyTitle');
      host.appendChild(e);
      return;
    }
    res.factors.forEach(function (f) {
      var row = document.createElement('div');
      row.className = 'factor ' + f.status;
      var ic = document.createElement('span'); ic.className = 'fi'; ic.textContent = statusIcon(f.status);
      var fl = document.createElement('span'); fl.className = 'fl';
      fl.textContent = f.label;
      var small = document.createElement('small'); small.textContent = f.note;
      fl.appendChild(small);
      var fp = document.createElement('span'); fp.className = 'fp';
      fp.textContent = f.pts + '/' + f.max;
      row.appendChild(ic); row.appendChild(fl); row.appendChild(fp);
      host.appendChild(row);
    });
  }

  /* -------- templates -------- */
  var TEMPLATES = {
    info: {
      title: {
        ko: ['[{t}] 이걸 모르면 시간만 버립니다', '{t} 하는 방법, 딱 3단계면 끝납니다',
          '{t} — 90%가 첫 단계에서 포기합니다', '{t} 3년 해보고 남은 것만 정리했습니다'],
        en: ['{t}: the 3 steps that actually work', 'Stop wasting time on {t} — do this instead',
          'I did {t} for 3 years. Here is what is left', 'The {t} mistake 90% of people make first']
      },
      intro: {
        ko: ['이 영상 3분만 보시면 {t}에서 시간을 아끼는 방법을 아시게 됩니다. 지금 바로 첫 번째부터 갑니다.',
          '{t}를 할 때 대부분 이 순서로 시작합니다. 그리고 대부분 첫 단계에서 멈춥니다. 왜 그런지 보시죠.'],
        en: ['Three minutes from now you will know how to do {t} without wasting a weekend. First step, right away.',
          'Almost everyone starts {t} the same way — and stops at the same point. Here is why.']
      }
    },
    shorts: {
      title: {
        ko: ['{t} 3초 만에 끝내는 법', '아무도 안 알려준 {t}', '{t} 이렇게 하면 바로 됩니다',
          '{t} 때문에 손해 봤다면 보세요'],
        en: ['{t} in 3 seconds', 'Nobody tells you this about {t}', 'Do {t} like this and it just works',
          'If {t} cost you money, watch this']
      },
      intro: {
        ko: ['잠깐, {t} 이렇게 하고 있으면 3초 안에 넘어갑니다. 지금부터 바꾸는 법.',
          '{t} 때문에 조회수가 안 나온다면, 첫 3초가 문제입니다.'],
        en: ['If you do {t} like this, people swipe in three seconds. Fix it now.',
          'If {t} is not getting views, the problem is the first three seconds.']
      }
    },
    story: {
      title: {
        ko: ['{t}, 그날 이후로 달라졌습니다', '{t} — 아직도 그 말이 생각납니다',
          '{t} 하고 나서 알게 된 것', '{t} 때문에 3년을 잃었습니다'],
        en: ['{t} — and nothing was the same after', 'The day {t} happened',
          'What {t} taught me after three years', 'I lost three years to {t}']
      },
      intro: {
        ko: ['{t} 일이 있던 날, 저는 그게 마지막인 줄 알았습니다. 3분만 들어보세요.',
          '그날 아침까지는 평범했습니다. {t} 이후로 모든 게 달라졌죠.'],
        en: ['The day {t} happened, I thought it was the end of it. Three minutes, that is all.',
          'That morning was ordinary. Then {t} happened and everything changed.']
      }
    },
    review: {
      title: {
        ko: ['{t} 2주 써보고 남은 솔직한 결론', '{t} vs 대안 — 결론부터 말합니다',
          '{t} 살까 말까, 이 3가지만 보세요', '{t} 6개월 후기, 지금은 후회합니다'],
        en: ['{t}: honest verdict after two weeks', '{t} vs the alternative — the answer first',
          'Buying {t}? Check these three things', '{t} after six months — I regret it']
      },
      intro: {
        ko: ['{t}를 2주 써봤습니다. 결론부터 말하면, 사야 하는 사람과 사면 안 되는 사람이 확실히 갈립니다.',
          '{t} 광고만 보고 사면 후회합니다. 실사용 기준으로 정리했습니다.'],
        en: ['Two weeks with {t}. The short version: there is a clear group that should buy it and a group that should not.',
          'Buy {t} from the ad alone and you will regret it. Here is the real-use verdict.']
      }
    }
  };

  var tplState = { cat: 'info' };

  function fillTemplate(str, topic) {
    return str.replace(/\{t\}/g, topic || (lang() === 'ko' ? '주제' : 'your topic'));
  }

  function renderTemplates() {
    var list = $('#tplTitles');
    var intros = $('#tplIntros');
    if (!list || !intros) return;
    var L = lang();
    var topic = (($('#topicInput') || {}).value || '').trim();
    var cat = TEMPLATES[tplState.cat] || TEMPLATES.info;
    list.textContent = '';
    intros.textContent = '';
    (cat.title[L] || cat.title.ko).forEach(function (s) {
      list.appendChild(tplRow(fillTemplate(s, topic), L === 'ko' ? '제목 템플릿' : 'Title template'));
    });
    (cat.intro[L] || cat.intro.ko).forEach(function (s) {
      intros.appendChild(tplRow(fillTemplate(s, topic), L === 'ko' ? '인트로 대본' : 'Intro script'));
    });
  }

  function tplRow(text, kind) {
    var row = document.createElement('div');
    row.className = 'tpl';
    var tx = document.createElement('span');
    tx.className = 'tx';
    tx.textContent = text;
    var sm = document.createElement('small');
    sm.textContent = kind + ' · ' + Array.from(text).length + t('chars');
    tx.appendChild(sm);
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'copy';
    btn.textContent = lang() === 'ko' ? '복사' : 'Copy';
    btn.addEventListener('click', function () { copyText(text); });
    row.appendChild(tx); row.appendChild(btn);
    return row;
  }

  (function wireTitle() {
    var input = $('#titleInput');
    if (!input) return;
    input.addEventListener('input', updateTitle);
    var sel = $('#titleLang');
    if (sel) sel.addEventListener('change', updateTitle);
    var tabs = $('#tplTabs');
    if (tabs) tabs.addEventListener('click', function (e) {
      var b = e.target.closest('button[data-cat]');
      if (!b) return;
      tplState.cat = b.getAttribute('data-cat');
      $$('button[data-cat]', tabs).forEach(function (x) {
        x.setAttribute('aria-selected', x === b ? 'true' : 'false');
      });
      renderTemplates();
    });
    var topic = $('#topicInput');
    if (topic) topic.addEventListener('input', renderTemplates);
  })();

  /* =========================================================================
   * TOOL 3 — Shorts script, read time, captions
   * ======================================================================= */
  var CPS_KO = 330;   // characters per minute
  var WPM_EN = 150;   // words per minute

  function countChars(text) { return Array.from(text.replace(/\s/g, '')).length; }
  function countWords(text) { var w = text.trim().split(/\s+/).filter(Boolean); return w.length; }

  function estimateSeconds(text, L, speed) {
    var sp = speed || 1;
    if (!text.trim()) return 0;
    if (L === 'ko') return (countChars(text) / CPS_KO) * 60 / sp;
    return (countWords(text) / WPM_EN) * 60 / sp;
  }

  function fmtClock(sec) {
    sec = Math.max(0, sec);
    var m = Math.floor(sec / 60);
    var s = Math.floor(sec % 60);
    return m + ':' + (s < 10 ? '0' + s : s);
  }
  function fmtSrtTime(sec) {
    sec = Math.max(0, sec);
    var h = Math.floor(sec / 3600);
    var m = Math.floor((sec % 3600) / 60);
    var s = Math.floor(sec % 60);
    var ms = Math.round((sec - Math.floor(sec)) * 1000);
    var p = function (n, l) { return String(n).padStart(l || 2, '0'); };
    return p(h) + ':' + p(m) + ':' + p(s) + ',' + p(ms, 3);
  }

  function splitCaptions(text, L, maxChars) {
    var max = maxChars || (L === 'ko' ? 18 : 42);
    var clean = text.replace(/\r/g, '').replace(/[ \t]+/g, ' ').trim();
    if (!clean) return [];
    // break after a sentence end only when whitespace or the end of the text follows,
    // so "3.5" or "Mr." do not become their own chunks
    var sentences = clean.split(/(?<=[.!?。？！…])(?=\s|$)\s*/).filter(function (s) { return s.trim(); });
    if (!sentences.length) sentences = [clean];
    var chunks = [];
    sentences.forEach(function (sent) {
      var words = sent.trim().split(/\s+/).filter(Boolean);
      var cur = '';
      words.forEach(function (w) {
        var next = cur ? cur + ' ' + w : w;
        if (Array.from(next).length <= max) { cur = next; return; }
        if (cur) chunks.push(cur);
        if (Array.from(w).length > max) {
          var chars = Array.from(w);
          for (var i = 0; i < chars.length; i += max) chunks.push(chars.slice(i, i + max).join(''));
          cur = '';
        } else {
          cur = w;
        }
      });
      if (cur) chunks.push(cur);
    });
    return chunks.map(function (c) {
      return { text: c, len: Array.from(c).length };
    });
  }

  function timeCaptions(chunks, L, speed) {
    var weights = chunks.map(function (c) {
      return L === 'ko' ? c.len : Math.max(1, countWords(c.text)) * 5.5;
    });
    var total = weights.reduce(function (a, b) { return a + b; }, 0);
    var dur = estimateSeconds(chunks.map(function (c) { return c.text; }).join(' '), L, speed);
    var acc = 0;
    var out = chunks.map(function (c, i) {
      var share = total ? weights[i] / total : 0;
      var start = acc * dur;
      acc += share;
      var end = i === chunks.length - 1 ? dur : acc * dur;
      return { text: c.text, len: c.len, start: start, end: end };
    });
    return { rows: out, total: dur };
  }

  function captionsToSrt(rows) {
    return rows.map(function (r, i) {
      return (i + 1) + '\n' + fmtSrtTime(r.start) + ' --> ' + fmtSrtTime(r.end) + '\n' + r.text + '\n';
    }).join('\n');
  }

  var scriptCache = { rows: [], total: 0 };

  function updateScript() {
    var ta = $('#scriptInput');
    if (!ta) return;
    var text = ta.value || '';
    var sel = ($('#scriptLang') || {}).value || 'auto';
    var L = sel === 'auto' ? detectLangOf(text) : sel;
    var speed = (parseInt((($('#speed') || {}).value) || '100', 10)) / 100;

    var chars = countChars(text);
    var words = countWords(text);
    var maxChars = L === 'ko' ? 18 : 42;
    var chunks = splitCaptions(text, L, maxChars);
    var timed = timeCaptions(chunks, L, speed);
    var secs = timed.total;

    var badge = $('#scriptLangBadge');
    if (badge) {
      badge.textContent = (L === 'ko' ? 'KO' : 'EN') + ' · ' + t('detected');
    }
    var st = $('#statTime'); if (st) st.textContent = fmtClock(secs);
    var sc = $('#statChars'); if (sc) sc.textContent = chars;
    var sw = $('#statWords'); if (sw) sw.textContent = words;
    var sct = $('#statCuts'); if (sct) sct.textContent = chunks.length;

    var box = $('#statTimeBox');
    if (box) box.classList.toggle('is-over', secs > 180);

    var pct = clamp(secs / 60 * 100, 0, 100);
    var bar = $('#limitBar');
    if (bar) {
      bar.style.width = pct + '%';
      bar.style.background = secs > 180
        ? 'linear-gradient(90deg,#f5a524,#f2536d)'
        : secs > 60 ? 'linear-gradient(90deg,#2dd4a0,#f5a524)' : '#2dd4a0';
    }
    var pctEl = $('#limitPct');
    if (pctEl) pctEl.textContent = Math.round(secs / 60 * 100) + '%';
    var lim = $('#limitLabel');
    if (lim) {
      lim.textContent = secs > 180
        ? t('limit180') + ' · ' + t('over')
        : secs > 60 ? t('limit180') + ' · ' + t('within') : t('limit60') + ' · ' + t('within');
    }

    scriptCache = { rows: timed.rows, total: secs };

    var host = $('#captionList');
    if (!host) return;
    host.textContent = '';
    if (!timed.rows.length) {
      var e = document.createElement('div');
      e.className = 'empty';
      e.textContent = t('capsEmpty');
      host.appendChild(e);
      return;
    }
    timed.rows.forEach(function (r) {
      var row = document.createElement('div');
      row.className = 'cap-row' + (r.len > maxChars ? ' long' : '');
      var ct = document.createElement('span'); ct.className = 'ct';
      ct.textContent = fmtClock(r.start) + '–' + fmtClock(r.end);
      var cc = document.createElement('span'); cc.className = 'cc'; cc.textContent = r.text;
      var cn = document.createElement('span'); cn.className = 'cn'; cn.textContent = r.len;
      row.appendChild(ct); row.appendChild(cc); row.appendChild(cn);
      host.appendChild(row);
    });
  }

  (function wireScript() {
    var ta = $('#scriptInput');
    if (!ta) return;
    ta.addEventListener('input', updateScript);
    var sel = $('#scriptLang');
    if (sel) sel.addEventListener('change', updateScript);
    var speed = $('#speed');
    if (speed) speed.addEventListener('input', function () {
      var v = $('#speedVal');
      if (v) v.textContent = (parseInt(speed.value, 10) / 100).toFixed(2) + '×';
      updateScript();
    });
    var sample = $('#scriptSample');
    if (sample) sample.addEventListener('click', function () {
      ta.value = lang() === 'ko'
        ? '쇼츠에서 사람이 넘어가는 데 걸리는 시간은 3초입니다. 첫 문장이 궁금하지 않으면 끝입니다. 그래서 오늘은 첫 3초를 붙잡는 세 가지 방법을 알려 드립니다. 첫째, 결과를 먼저 보여 주세요. 둘째, 숫자를 말하세요. 셋째, 다음에 무슨 일이 생길지 예고하세요. 이 세 가지면 시청자는 손가락을 멈춥니다.'
        : 'You have about three seconds before someone swipes away. If the first line is not interesting, the video is over. So here are three ways to win those three seconds. First, show the result before the explanation. Second, say a number out loud. Third, promise what happens next. That is enough to stop the thumb.';
      updateScript();
    });
    var copy = $('#copyCaps');
    if (copy) copy.addEventListener('click', function () {
      if (!scriptCache.rows.length) { toast(t('capsEmpty')); return; }
      var lines = scriptCache.rows.map(function (r) {
        return '[' + fmtClock(r.start) + '] ' + r.text;
      }).join('\n');
      copyText(lines);
      toast(t('copyCaps'));
    });
    var srt = $('#downloadSrt');
    if (srt) srt.addEventListener('click', function () {
      if (!scriptCache.rows.length) { toast(t('capsEmpty')); return; }
      var blob = new Blob([captionsToSrt(scriptCache.rows)], { type: 'text/plain;charset=utf-8' });
      downloadBlob(blob, 'captions.srt');
      toast(t('srtDone'));
    });
  })();

  /* --------------------------------------------------------------- boot */
  function boot() {
    mountAds();
    mountGear();
    var y = $('#year'); if (y) y.textContent = new Date().getFullYear();
    var ko = $('#langKo'), en = $('#langEn');
    if (ko) ko.className = lang() === 'ko' ? 'on' : '';
    if (en) en.className = lang() === 'en' ? 'on' : '';
    setLang(lang(), false);
    updateTitle();
    updateScript();
    renderPreviews();
  }

  /* expose the pure logic for the local test harness */
  window.HookCraft = {
    scoreTitle: scoreTitle,
    detectLangOf: detectLangOf,
    splitCaptions: splitCaptions,
    timeCaptions: timeCaptions,
    estimateSeconds: estimateSeconds,
    captionsToSrt: captionsToSrt,
    fmtClock: fmtClock,
    truncateSplit: truncateSplit
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
  } else {
    boot();
  }
})();
