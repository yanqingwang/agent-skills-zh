/* app.js — 目录浏览：读取 manifest.json，按角色筛选、搜索、分页；中/英界面切换。 */
(function () {
  'use strict';

  var PAGE = 48;
  var state = { lang: 'zh', role: 'all', q: '', page: 0, skills: [], i18n: { names: {}, descriptions: {} } };
  var el = function (id) { return document.getElementById(id); };
  var repoBase = 'https://github.com/yanqingwang/agent-skills-zh/blob/main/';

  var UI = {
    zh: {
      subtitle: '浏览英文界面时按需翻译', search: '搜索技能名 / 描述 / 上游仓库…',
      allRoles: '全部', count: function (n, total) { return '显示 ' + n + ' / ' + total + ' 个技能'; },
      prev: '上一页', next: '下一页', page: function (p, t) { return '第 ' + p + ' / ' + t + ' 页'; },
      open: '打开 SKILL.md', translating: '翻译中…', failed: '翻译失败，先显示原文',
      empty: '没有匹配的技能。'
    },
    en: {
      subtitle: 'Translates the catalogue on demand', search: 'Search name, description, upstream repo…',
      allRoles: 'All', count: function (n, total) { return 'Showing ' + n + ' of ' + total + ' skills'; },
      prev: 'Prev', next: 'Next', page: function (p, t) { return 'Page ' + p + ' / ' + t; },
      open: 'Open SKILL.md', translating: 'Translating…', failed: 'Translation failed — showing the original',
      empty: 'No matching skills.'
    }
  };
  var t = function (key) { return UI[state.lang][key]; };

  function toast(msg) {
    var box = el('toast');
    box.textContent = msg;
    box.classList.add('show');
    clearTimeout(toast._t);
    toast._t = setTimeout(function () { box.classList.remove('show'); }, 2200);
  }

  /** 把一个条目显示成当前语言；英文没缓存时调用 translate.text() 并记住结果。 */
  function textOf(skill, field) {
    if (state.lang === 'zh') return field === 'name' ? skill.name : skill.description;
    if (field === 'name') {
      return state.i18n.names[skill.dir] || state.i18n.names[skill.category] || skill.name;
    }
    return state.i18n.descriptions[skill.path] || skill.description;
  }

  function translateMissing(skills) {
    var pending = skills.filter(function (s) {
      return state.lang === 'en' && s.description && !state.i18n.descriptions[s.path];
    });
    if (!pending.length) return Promise.resolve();
    toast(t('translating') + ' (' + pending.length + ')');
    var chain = Promise.resolve();
    pending.forEach(function (s) {
      chain = chain.then(function () {
        return new Promise(function (resolve) {
          window.translate.text({ input: 'zh-CN', output: 'en' }, s.description, function (err, out) {
            if (!err && out) {
              state.i18n.descriptions[s.path] = out;
              var p = document.querySelector('[data-path="' + CSS.escape(s.path) + '"] p.desc');
              if (p) p.textContent = out;
            }
            resolve();
          });
        });
      });
    });
    return chain;
  }

  function filtered() {
    var q = state.q.trim().toLowerCase();
    return state.skills.filter(function (s) {
      if (state.role !== 'all' && s.role !== state.role) return false;
      if (!q) return true;
      return (s.name + ' ' + s.description + ' ' + s.upstream + ' ' + textOf(s, 'name') + ' ' + textOf(s, 'description'))
        .toLowerCase().indexOf(q) >= 0;
    });
  }

  function renderRoles() {
    var box = el('roles');
    box.innerHTML = '';
    var roles = [['all', t('allRoles')]];
    var seen = {};
    state.skills.forEach(function (s) {
      if (!seen[s.role]) { seen[s.role] = (s.roleLabel && state.lang === 'zh') ? s.roleLabel : (state.i18n.names[s.roleLabel] || s.roleLabel); roles.push([s.role, seen[s.role]]); }
    });
    roles.forEach(function (pair) {
      var b = document.createElement('button');
      b.textContent = pair[1];
      b.setAttribute('aria-pressed', String(state.role === pair[0]));
      b.onclick = function () { state.role = pair[0]; state.page = 0; render(); };
      box.appendChild(b);
    });
  }

  function render() {
    renderRoles();
    var list = filtered();
    var pages = Math.max(1, Math.ceil(list.length / PAGE));
    if (state.page >= pages) state.page = pages - 1;
    var slice = list.slice(state.page * PAGE, state.page * PAGE + PAGE);

    el('count').textContent = t('count')(list.length, state.skills.length);
    var grid = el('grid');
    grid.innerHTML = '';
    if (!slice.length) {
      var empty = document.createElement('p');
      empty.textContent = t('empty');
      grid.appendChild(empty);
    }
    slice.forEach(function (s) {
      var card = document.createElement('article');
      card.dataset.path = s.path;
      var h = document.createElement('h2');
      h.textContent = textOf(s, 'name');
      var p = document.createElement('p');
      p.className = 'desc';
      p.textContent = textOf(s, 'description');
      var meta = document.createElement('div');
      meta.className = 'meta';
      var role = document.createElement('span');
      role.className = 'badge';
      role.textContent = state.lang === 'zh' ? s.roleLabel : (state.i18n.names[s.roleLabel] || s.roleLabel);
      var cat = document.createElement('span');
      cat.textContent = state.lang === 'zh' ? s.category : (state.i18n.names[s.category] || s.category);
      meta.appendChild(role);
      meta.appendChild(cat);
      if (s.upstream) {
        var up = document.createElement('a');
        up.href = 'https://github.com/' + s.upstream;
        up.textContent = s.upstream;
        up.rel = 'noopener';
        meta.appendChild(up);
      }
      var open = document.createElement('a');
      open.href = repoBase + s.path;
      open.textContent = t('open') + ' →';
      open.rel = 'noopener';
      card.appendChild(h);
      card.appendChild(p);
      card.appendChild(meta);
      card.appendChild(open);
      grid.appendChild(card);
    });

    el('pageinfo').textContent = t('page')(state.page + 1, pages);
    el('prev').textContent = t('prev');
    el('next').textContent = t('next');
    el('prev').disabled = state.page === 0;
    el('next').disabled = state.page >= pages - 1;
    el('subtitle').textContent = t('subtitle');
    el('q').placeholder = t('search');
    translateMissing(slice);
  }

  function setLang(lang) {
    state.lang = lang;
    state.page = 0;
    document.documentElement.setAttribute('data-lang', lang);
    el('lang-zh').setAttribute('aria-pressed', String(lang === 'zh'));
    el('lang-en').setAttribute('aria-pressed', String(lang === 'en'));
    try { localStorage.setItem('aszh-lang', lang); } catch (e) {}
    render();
  }

  function boot() {
    el('prev').onclick = function () { state.page = Math.max(0, state.page - 1); render(); };
    el('next').onclick = function () { state.page += 1; render(); };
    el('q').addEventListener('input', function (e) { state.q = e.target.value; state.page = 0; render(); });
    el('lang-zh').onclick = function () { setLang('zh'); };
    el('lang-en').onclick = function () { setLang('en'); };
    var saved = null;
    try { saved = localStorage.getItem('aszh-lang'); } catch (e) {}
    var initial = saved || ((navigator.language || '').toLowerCase().indexOf('zh') === 0 ? 'zh' : 'en');

    Promise.all([
      fetch('manifest.json').then(function (r) { return r.json(); }),
      fetch('i18n.json').then(function (r) { return r.ok ? r.json() : { names: {}, descriptions: {} }; }).catch(function () { return { names: {}, descriptions: {} }; })
    ]).then(function (res) {
      state.skills = (res[0] && res[0].skills) || [];
      state.i18n = res[1] || { names: {}, descriptions: {} };
      setLang(initial);
    }).catch(function (err) {
      document.getElementById('count').textContent = '加载 manifest.json 失败：' + err;
    });
  }

  boot();
})();
