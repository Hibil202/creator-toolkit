/* Fuller DOM stub: enough for app.js to boot and run its real handlers in QuickJS.
   Not a browser — it records structure so the integration test can assert on it. */

function Style() { this._p = {}; }
Style.prototype.setProperty = function (k, v) { this._p[k] = v; };
Style.prototype.removeProperty = function (k) { delete this._p[k]; };

function ClassList(el) { this.el = el; this._s = {}; }
ClassList.prototype.add = function (c) { this._s[c] = 1; };
ClassList.prototype.remove = function (c) { delete this._s[c]; };
ClassList.prototype.toggle = function (c, on) {
  if (on === undefined) { this._s[c] ? delete this._s[c] : this._s[c] = 1; return; }
  on ? this._s[c] = 1 : delete this._s[c];
};
ClassList.prototype.contains = function (c) { return !!this._s[c]; };

function El(tag) {
  this.tagName = String(tag || 'div').toUpperCase();
  this.children = [];
  this.style = new Style();
  this.classList = new ClassList(this);
  this._attrs = {};
  this._on = {};
  this.textContent = '';
  this.value = '';
  this.checked = false;
  this.disabled = false;
  this.hidden = false;
  this.className = '';
  this.files = [];
  if (this.tagName === 'CANVAS') {
    this.width = 300;
    this.height = 150;
  }
}
Object.defineProperty(El.prototype, 'textContent', {
  get: function () {
    var own = this._text || '';
    if (this.children && this.children.length) {
      return own + this.children.map(function (c) { return c.textContent || ''; }).join('');
    }
    return own;
  },
  set: function (v) { this._text = v === null || v === undefined ? '' : String(v); this.children = []; }
});

El.prototype.appendChild = function (c) { this.children.push(c); c && (c.parentNode = this); return c; };
El.prototype.removeChild = function (c) {
  var i = this.children.indexOf(c);
  if (i >= 0) this.children.splice(i, 1);
  return c;
};
El.prototype.remove = function () { if (this.parentNode) this.parentNode.removeChild(this); };
El.prototype.setAttribute = function (k, v) { this._attrs[k] = v; };
El.prototype.getAttribute = function (k) { return k in this._attrs ? this._attrs[k] : null; };
El.prototype.hasAttribute = function (k) { return k in this._attrs; };
El.prototype.addEventListener = function (t, f) { (this._on[t] = this._on[t] || []).push(f); };
El.prototype.removeEventListener = function () {};
El.prototype.fire = function (t, ev) {
  var e = ev || {};
  e.target = e.target || this;
  e.preventDefault = e.preventDefault || function () {};
  (this._on[t] || []).forEach(function (f) { f(e); });
  return e;
};
El.prototype.querySelector = function () { return null; };
El.prototype.querySelectorAll = function () { return []; };
El.prototype.closest = function () { return this; };
El.prototype.getBoundingClientRect = function () { return { width: 320, height: 180, left: 0, top: 0 }; };
El.prototype.focus = function () {};
El.prototype.setPointerCapture = function () {};
El.prototype.click = function () { this.fire('click'); };
El.prototype.toBlob = function (cb) { cb({ size: 850000, type: 'image/jpeg' }); };
El.prototype.getContext = function () {
  if (!this._ctx) this._ctx = makeCtx(this);
  return this._ctx;
};

function makeCtx(cv) {
  var noop = function () {};
  return {
    canvas: cv,
    fillStyle: '#000', strokeStyle: '#000', lineWidth: 1, font: '10px sans-serif',
    textAlign: 'left', textBaseline: 'alphabetic', shadowColor: '', shadowBlur: 0,
    globalAlpha: 1,
    save: noop, restore: noop, clearRect: noop, fillRect: noop, strokeRect: noop,
    beginPath: noop, arc: noop, fill: noop, stroke: noop, moveTo: noop, lineTo: noop,
    closePath: noop, translate: noop, scale: noop, rotate: noop, clip: noop,
    setLineDash: noop, putImageData: noop, drawImage: noop, fillText: noop, strokeText: noop,
    measureText: function () { return { width: 12 }; },
    createLinearGradient: function () { return { addColorStop: noop }; },
    createRadialGradient: function () { return { addColorStop: noop }; },
    getImageData: function (x, y, w, h) {
      return { width: w, height: h, data: new Uint8ClampedArray(Math.max(4, w * h * 4)) };
    }
  };
}

var __els = {};
function el(id) {
  if (!__els[id]) __els[id] = new El(id.indexOf('cv-') === 0 ? 'canvas' : 'div');
  return __els[id];
}

var document = {
  documentElement: (function () {
    var e = new El('html');
    e._attrs = { 'data-lang': 'ko', 'data-theme': 'dark' };
    return e;
  })(),
  readyState: 'complete',
  body: new El('body'),
  head: new El('head'),
  createElement: function (t) { return new El(t); },
  createTextNode: function (t) { var e = new El('#text'); e.textContent = t; return e; },
  querySelector: function (sel) {
    if (sel.charAt(0) === '#') return el(sel.slice(1).split(' ')[0]);
    return null;
  },
  querySelectorAll: function () { return []; },
  getElementById: function (id) { return el(id); },
  addEventListener: function () {}
};

var __clipboard = { text: '' };
var navigator = {
  language: 'ko-KR',
  clipboard: { writeText: function (s) { __clipboard.text = s; return { then: function (a) { a(); } }; } }
};
var localStorage = { _v: {}, getItem: function (k) { return this._v[k] || null; }, setItem: function (k, v) { this._v[k] = v; } };
var location = { href: 'https://hookcraft.pages.dev/' };
var window = {
  matchMedia: function () { return { matches: false }; },
  addEventListener: function () {},
  isSecureContext: true,
  HC_CONFIG: {
    ads: { enabled: true, provider: 'adsense', adsense: { client: 'ca-pub-1', slots: { top: '11', mid: '22', bottom: '33' } } },
    affiliates: {
      enabled: true,
      items: [{ id: 'mic', title: { ko: '마이크', en: 'Mic' }, desc: { ko: '설명', en: 'desc' }, cta: { ko: '보기', en: 'See' }, url: 'https://example.com/' }]
    }
  }
};
window.window = window;
window.document = document;
window.navigator = navigator;
window.localStorage = localStorage;
window.location = location;

var URL = { createObjectURL: function () { return 'blob:x'; }, revokeObjectURL: function () {} };
var Blob = function (parts, opts) { this.size = 100; this.parts = parts; this.type = (opts || {}).type; };
var FileReader = function () {};
var Image = function () {};
var setTimeout = function () { return 0; };
var clearTimeout = function () {};
