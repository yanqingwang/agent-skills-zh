/*
 * translate-adapter.js — Marak/translate.js 契约（translate.text）在静态站点里的移植。
 *
 * 为什么是「移植」而不是直接引入上游：lib/translate.js 的浏览器实现依赖
 * `http://ajax.googleapis.com/ajax/services/language/translate`，该端点 Google 已于 2011 年下线，
 * 上游最后一次提交在 2018 年，且仓库没有 LICENSE（不能整份复制分发）。所以这里保留它的两个
 * 可用资产——`getLangs()` 语言表 与 `translate.text(lang, text, callback)` 调用形态——
 * 只把传输层换成本机可用的翻译服务（MyMemory），并通过 `window.translateService` 可替换。
 *
 * 页面使用时：
 *   translate.text({input: 'zh-CN', output: 'en'}, '你好', (err, out) => { ... });
 */
(function (global) {
  'use strict';

  // —— 来自 Marak/translate.js lib/languages.js 的语言表（原样保留，便于选项一致） ——
  var LANGS = {
    'Afrikaans': 'af', 'Albanian': 'sq', 'Arabic': 'ar', 'Armenian': 'hy', 'Azerbaijani': 'az',
    'Basque': 'eu', 'Belarusian': 'be', 'Bulgarian': 'bg', 'Catalan': 'ca',
    'Chinese (Simplified)': 'zh-CN', 'Chinese (Traditional)': 'zh-TW', 'Croatian': 'hr',
    'Czech': 'cs', 'Danish': 'da', 'Dutch': 'nl', 'English': 'en', 'Estonian': 'et',
    'Filipino': 'tl', 'Finnish': 'fi', 'French': 'fr', 'Galician': 'gl', 'Georgian': 'ka',
    'German': 'de', 'Greek': 'el', 'Haitian Creole': 'ht', 'Hebrew': 'iw', 'Hindi': 'hi',
    'Hungarian': 'hu', 'Icelandic': 'is', 'Indonesian': 'id', 'Irish': 'ga', 'Italian': 'it',
    'Japanese': 'ja', 'Korean': 'ko', 'Latvian': 'lv', 'Lithuanian': 'lt', 'Macedonian': 'mk',
    'Malay': 'ms', 'Maltese': 'mt', 'Norwegian': 'no', 'Persian': 'fa', 'Polish': 'pl',
    'Portuguese': 'pt', 'Romanian': 'ro', 'Russian': 'ru', 'Serbian': 'sr', 'Slovak': 'sk',
    'Slovenian': 'sl', 'Spanish': 'es', 'Swahili': 'sw', 'Swedish': 'sv', 'Thai': 'th',
    'Turkish': 'tr', 'Ukrainian': 'uk', 'Urdu': 'ur', 'Vietnamese': 'vi', 'Welsh': 'cy',
    'Yiddish': 'yi'
  };

  /** 默认传输：MyMemory 免费接口（免密钥，单请求上限 500 字符）。 */
  function defaultService(cfg) {
    var url = 'https://api.mymemory.translated.net/get?q=' +
      encodeURIComponent(cfg.q) + '&langpair=' + encodeURIComponent(cfg.source + '|' + cfg.target);
    return fetch(url, { signal: cfg.signal })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        var out = j && j.responseData && j.responseData.translatedText;
        if (!out || /QUERY LENGTH LIMIT/i.test(out)) throw new Error('translate service returned no text');
        return out.replace(/&#39;/g, "'").replace(/&quot;/g, '"');
      });
  }

  function chunk(text, size) {
    var parts = [], buf = '';
    for (var i = 0; i < text.length; i++) {
      if (buf.length + 1 > size) { parts.push(buf); buf = ''; }
      buf += text.charAt(i);
    }
    if (buf) parts.push(buf);
    return parts;
  }

  var translate = {
    /** Marak 的调用形态：translate.text(langObj | text, text | callback, callback) */
    text: function (lang, text, callback) {
      if (typeof lang !== 'object') { callback = text; text = lang; lang = {}; }
      var source = LANGS[lang.input] || lang.input || 'en';
      var target = LANGS[lang.output] || lang.output || 'zh-CN';
      var service = global.translateService || defaultService;
      var pieces = chunk(String(text == null ? '' : text), 480);
      var results = [];
      var chain = Promise.resolve();
      pieces.forEach(function (piece, idx) {
        chain = chain.then(function () {
          return service({ q: piece, source: source, target: target }).then(function (out) {
            results[idx] = out;
          });
        });
      });
      chain.then(function () {
        callback && callback(null, results.join(''));
      }, function (err) {
        callback && callback(err || new Error('translate failed'));
      });
      return chain;
    },
    /** 与上游一致的 `translate._data` 占位（当前传输不走 JSONP，故为空）。 */
    _data: []
  };

  global.getLangs = function () { return LANGS; };
  global.translate = translate;
})(window);
