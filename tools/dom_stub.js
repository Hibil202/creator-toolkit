/* Minimal DOM stub so app.js can be loaded in a JS engine without a browser.
   Only what the module touches at load time is implemented. */
var __noop = function () {};
function __classList() {
  return { add: __noop, remove: __noop, toggle: __noop, contains: function () { return false; } };
}
function makeEl(tag) {
  return {
    tagName: tag || 'div',
    textContent: '', innerHTML: '', value: '', checked: false, disabled: false, hidden: false,
    style: { setProperty: __noop, removeProperty: __noop, cssText: '' },
    classList: __classList(),
    children: [],
    appendChild: function (c) { this.children.push(c); return c; },
    removeChild: function (c) { return c; },
    remove: __noop,
    setAttribute: __noop,
    getAttribute: function () { return null; },
    addEventListener: __noop,
    removeEventListener: __noop,
    querySelector: function () { return null; },
    querySelectorAll: function () { return []; },
    getContext: function () { return null; },
    getBoundingClientRect: function () { return { width: 100, height: 100 }; },
    closest: function () { return null; },
    focus: __noop,
    setPointerCapture: __noop,
    click: __noop
  };
}
var document = {
  documentElement: {
    _attrs: { 'data-lang': 'ko', 'data-theme': 'dark' },
    getAttribute: function (n) { return this._attrs[n] || null; },
    setAttribute: function (n, v) { this._attrs[n] = v; },
    style: {}
  },
  readyState: 'complete',
  body: makeEl('body'),
  head: makeEl('head'),
  createElement: function (t) { return makeEl(t); },
  createTextNode: function (t) { var e = makeEl('#text'); e.textContent = t; return e; },
  querySelector: function (s) {
    if (s === '#langToggle' || s === '#themeToggle') return makeEl('button');
    return null;
  },
  querySelectorAll: function () { return []; },
  getElementById: function () { return null; },
  addEventListener: __noop
};
var localStorage = {
  _v: {},
  getItem: function (k) { return this._v[k] || null; },
  setItem: function (k, v) { this._v[k] = v; }
};
var navigator = { language: 'ko-KR', clipboard: null };
var location = { href: 'http://localhost/' };
var window = {
  matchMedia: function () { return { matches: false }; },
  addEventListener: __noop,
  isSecureContext: false,
  HC_CONFIG: { ads: { enabled: false }, affiliates: { enabled: false } }
};
window.window = window;
window.document = document;
window.navigator = navigator;
window.localStorage = localStorage;
window.location = location;
var URL = { createObjectURL: function () { return 'blob:x'; }, revokeObjectURL: __noop };
var Blob = function () {};
var FileReader = function () {};
var Image = function () {};
var setTimeout = function () { return 0; };
var clearTimeout = __noop;
