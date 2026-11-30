(function () {
  'use strict';

  var NAV = window.NAV;
  var $ = function (id) { return document.getElementById(id); };
  var content = $('content'), navEl = $('nav'), tocEl = $('toc'), docHead = $('docHead'), practiceEl = $('practice');
  var SITE = '电子技术笔记 · 模电与数电';
  var CAT_EN = { analog: 'ANALOG', digital: 'DIGITAL', mixed: 'MIXED' };
  var CAT_ICON = { analog: '~', digital: '0/1', mixed: '⇄' };

  var cache = {}, pages = [], byPath = {}, current = { path: null }, spy = null;
  var quizIndex = null, quizReady = null, quizById = null;
  var review = { v: 1, items: {} };
  try { review = Object.assign(review, JSON.parse(localStorage.getItem('ee-review') || '{}')); } catch (e) {}

  NAV.forEach(function (cat) {
    cat.pages = [];
    (function walk(items, trail) {
      items.forEach(function (n) {
        if (n.children) return walk(n.children, trail.concat(n.title));
        var p = { title: n.title, path: n.path, cat: cat, trail: trail };
        pages.push(p); cat.pages.push(p); byPath[n.path] = p;
      });
    })(cat.children, []);
  });

  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; });
  }

  var ICON = {
    chev: '<svg class="chev" viewBox="0 0 16 16" width="16" height="16"><path d="M6 4l4 4-4 4" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>',
    card: '<svg viewBox="0 0 16 16" width="14" height="14"><rect x="1.8" y="3" width="12.4" height="10" rx="2" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M4.5 6.5h7M4.5 9.5h4" stroke="currentColor" stroke-width="1.4" stroke-linecap="round"/></svg>',
    quiz: '<svg viewBox="0 0 16 16" width="14" height="14"><circle cx="8" cy="8" r="6.2" stroke="currentColor" stroke-width="1.4" fill="none"/><path d="M6.2 6.3a1.9 1.9 0 1 1 2.7 1.7c-.6.3-.9.7-.9 1.3M8 11.4v.1" stroke="currentColor" stroke-width="1.4" fill="none" stroke-linecap="round"/></svg>'
  };
  var CALLOUT = {
    NOTE: ['说明'], TIP: ['小技巧'], IMPORTANT: ['重要'], WARNING: ['注意'],
    CAUTION: ['常见错误'], ABSTRACT: ['本页要点']
  };

  /* ================= 目录 ================= */
  (function buildTabs() {
    $('tabs').innerHTML = NAV.map(function (c) {
      return '<a class="tab" data-cat="' + c.id + '" href="#/' + c.pages[0].path + '">' + esc(c.title) + '</a>';
    }).join('');
  })();

  function renderNavItems(items) {
    return items.map(function (n) {
      if (!n.children) return '<a class="nav-link" href="#/' + n.path + '" data-path="' + n.path + '">' + esc(n.title) + '</a>';
      return '<div class="nav-group"><button class="nav-head">' + ICON.chev + '<span>' + esc(n.title) + '</span></button>' +
        '<div class="nav-children">' + renderNavItems(n.children) + '</div></div>';
    }).join('');
  }

  var navCat;
  function renderSidebar(cat) {
    if (navCat === cat) return;
    navCat = cat;
    if (!cat) {
      $('sideHead').innerHTML = '<div class="kicker">Electronics Notes</div><h2>全部分类</h2><p>' + pages.length + ' 篇：模电、数电，以及把两科连起来的实作部分。</p>';
      navEl.innerHTML = NAV.map(function (c) {
        return '<a class="nav-cat" href="#/' + c.pages[0].path + '"><b>' + esc(CAT_ICON[c.id]) + ' ' + esc(c.title) + '</b><small>' + esc(c.desc) + ' · ' + c.pages.length + ' 篇</small></a>';
      }).join('');
      return;
    }
    $('sideHead').innerHTML = '<div class="side-cats">' + NAV.map(function (c) {
      return '<a class="' + (c === cat ? 'on' : '') + '" href="#/' + c.pages[0].path + '">' + esc(c.title) + '</a>';
    }).join('') + '</div><div class="kicker">' + esc(CAT_EN[cat.id] || '') + '</div><h2>' + esc(cat.title) + '</h2><p>' + esc(cat.desc) + '</p><span class="count">' + cat.pages.length + ' 篇</span>';
    navEl.innerHTML = renderNavItems(cat.children);
  }
  navEl.addEventListener('click', function (e) {
    var h = e.target.closest('.nav-head');
    if (h) h.parentElement.classList.toggle('open');
  });

  function markActive(path, cat) {
    document.querySelectorAll('.tab').forEach(function (t) { t.classList.toggle('active', !!cat && t.dataset.cat === cat.id); });
    var prev = navEl.querySelector('.nav-link.active');
    if (prev) prev.classList.remove('active');
    var a = navEl.querySelector('.nav-link[data-path="' + path + '"]');
    if (!a) return;
    a.classList.add('active');
    for (var el = a.parentElement; el && el !== navEl; el = el.parentElement) {
      if (el.classList.contains('nav-group')) el.classList.add('open');
    }
    var box = $('sidebar'), r = a.getBoundingClientRect(), br = box.getBoundingClientRect();
    if (r.top < br.top + 60 || r.bottom > br.bottom - 40) a.scrollIntoView({ block: 'center' });
  }

  /* ================= Markdown 块渲染 ================= */
  function parseFront(md) {
    var meta = {}, m = /^---\r?\n([\s\S]*?)\r?\n---\r?\n?/.exec(md);
    if (!m) return { meta: meta, body: md };
    m[1].split(/\r?\n/).forEach(function (line) {
      var kv = /^(\w+)\s*:\s*(.*)$/.exec(line);
      if (!kv) return;
      var v = kv[2].trim();
      if (/^\[.*\]$/.test(v)) v = v.slice(1, -1).split(',').map(function (s) { return s.trim().replace(/^['"]|['"]$/g, ''); }).filter(Boolean);
      else v = v.replace(/^['"]|['"]$/g, '');
      meta[kv[1]] = v;
    });
    return { meta: meta, body: md.slice(m[0].length) };
  }

  // 行内公式里的 < 会破坏 HTML 结构，统一替换成 \lt
  function guardMath(md) {
    return md.replace(/\$[^$\n]{1,200}\$/g, function (m) {
      return m.replace(/</g, '\\lt ');
    });
  }

  var BLOCK = {
    math: function (code) {
      var lines = code.split(/\r?\n/), label = '';
      if (/^label\s*:/.test(lines[0])) { label = lines.shift().replace(/^label\s*:\s*/, ''); }
      // 裸 < 会被浏览器当成标签开头，公式里的 < 一律写成 \lt
      var body = lines.join('\n').trim().replace(/</g, '\\lt ');
      if (!/^\$\$/.test(body)) body = '$$\n' + body + '\n$$';
      return '<div class="math-block">' + (label ? '<span class="math-label">' + esc(label) + '</span>' : '') + body + '</div>';
    },
    defs: function (code) {
      var cards = code.split(/\r?\n/).map(function (l) {
        var f = l.split(' | ');
        if (f.length < 2) return '';
        return '<div class="card"><div class="card-k">' + esc(f[0]) + '</div><div class="card-t">' + esc(f[1]) + '</div>' +
          (f[2] ? '<div class="card-b">' + esc(f[2]) + '</div>' : '') + '</div>';
      }).join('');
      return '<div class="card-grid">' + cards + '</div>';
    },
    example: function (code) {
      var title = '', steps = [], answer = '';
      code.split(/\r?\n/).forEach(function (l) {
        if (/^title\s*:/.test(l)) title = l.replace(/^title\s*:\s*/, '');
        else if (/^step\s*:/.test(l)) steps.push(l.replace(/^step\s*:\s*/, ''));
        else if (/^answer\s*:/.test(l)) answer = l.replace(/^answer\s*:\s*/, '');
      });
      return '<div class="example"><div class="ex-title"><span class="badge">例</span><span>' + title + '</span></div>' +
        (steps.length ? '<ol>' + steps.map(function (s) { return '<li>' + s + '</li>'; }).join('') + '</ol>' : '') +
        (answer ? '<div class="answer">' + answer + '</div>' : '') + '</div>';
    },
    quiz: function () { return ''; },
    svg: function (code) {
      var caption = '', lines = code.split(/\r?\n/);
      if (/^caption\s*:/.test(lines[0])) { caption = lines.shift().replace(/^caption\s*:\s*/, ''); }
      var svg = lines.join('\n').trim();
      if (!/^<svg/.test(svg)) return '';
      return '<div class="diagram">' + svg + (caption ? '<div class="diagram-cap">' + esc(caption) + '</div>' : '') + '</div>';
    }
  };

  marked.use({ gfm: true, renderer: {
    code: function (code, info) {
      var lang = (info || '').trim().split(/\s+/)[0].toLowerCase();
      if (BLOCK[lang]) return BLOCK[lang](code);
      return '<div class="code"><pre><code>' + esc(code) + '</code></pre></div>';
    }
  } });

  function renderMath(root) {
    if (!window.renderMathInElement) return;
    try {
      window.renderMathInElement(root, {
        delimiters: [
          { left: '$$', right: '$$', display: true },
          { left: '$', right: '$', display: false }
        ],
        throwOnError: false
      });
    } catch (e) { /* 公式渲染失败时保留原文 */ }
  }

  function transformCallouts(root) {
    root.querySelectorAll('blockquote').forEach(function (bq) {
      var p = bq.firstElementChild;
      if (!p || p.tagName !== 'P') return;
      var m = /^\s*\[!(\w+)\][ \t]*([^\n]*)(?:\n|$)/.exec(p.innerHTML);
      if (!m) return;
      var type = m[1].toUpperCase(), title = m[2].trim();
      var rest = p.innerHTML.slice(m[0].length);
      if (rest.trim()) p.innerHTML = rest; else p.remove();
      var def = CALLOUT[type] || CALLOUT.NOTE;
      var box = document.createElement('div');
      box.className = 'callout callout-' + (CALLOUT[type] ? type : 'NOTE');
      box.innerHTML = '<div class="callout-title">' + esc(title || def[0]) + '</div>';
      while (bq.firstChild) box.appendChild(bq.firstChild);
      bq.replaceWith(box);
    });
  }

  function enhance(path) {
    transformCallouts(content);
    content.querySelectorAll('table').forEach(function (t) {
      var w = document.createElement('div'); w.className = 'table-wrap';
      t.parentNode.insertBefore(w, t); w.appendChild(t);
    });
    content.querySelectorAll('a[href]').forEach(function (a) {
      var h = a.getAttribute('href');
      if (/^https?:/.test(h)) { a.target = '_blank'; a.rel = 'noopener'; }
      else if (/^#[^/]/.test(h)) a.setAttribute('href', '#/' + path + h);
      else if (/^#\//.test(h)) {
        var target = h.slice(2).split('#')[0];
        if (target !== 'index' && !byPath[target]) { a.classList.add('soon'); a.removeAttribute('href'); }
      }
    });
    renderMath(content);
  }

  function fetchDoc(path) {
    if (cache[path] !== undefined) return Promise.resolve(cache[path]);
    return fetch('docs/' + path + '.md').then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.text();
    }).then(function (t) { cache[path] = t; return t; });
  }

  function slugify(s, used) {
    var base = s.trim().toLowerCase().replace(/[^\w一-龥]+/g, '-').replace(/^-+|-+$/g, '') || 'section';
    var id = base, i = 1;
    while (used[id]) id = base + '-' + (++i);
    used[id] = true;
    return id;
  }

  /* ================= 三级练习与复习 ================= */
  function persistReview() { try { localStorage.setItem('ee-review', JSON.stringify(review)); } catch (e) {} }

  function ensureQuiz() {
    if (!quizReady) {
      quizReady = fetch('assets/quiz-index.json?v=1').then(function (r) {
        if (!r.ok) throw new Error(r.status);
        return r.json();
      }).then(function (d) {
        quizIndex = d; quizById = {};
        Object.keys(d.pages || {}).forEach(function (p) {
          d.pages[p].items.forEach(function (it) { quizById[it.id] = it; });
        });
        return d;
      }).catch(function () { quizIndex = { v: 1, pages: {} }; quizById = {}; return quizIndex; });
    }
    return quizReady;
  }

  function recordResult(id, ok) {
    var r = review.items[id] || { n: 0, stage: 0, due: 0, last: '' };
    if (ok) { r.n = (r.n || 0) + 1; r.stage = Math.min(4, (r.stage || 0) + 1); }
    else { r.n = 0; r.stage = 0; }
    r.due = Date.now() + [1, 3, 7, 14, 30][r.stage] * 86400000;
    r.last = new Date().toISOString().slice(0, 10);
    review.items[id] = r;
    persistReview();
  }

  function exHtml(it, i) {
    var id = esc(it.id), num = i < 9 ? '0' + (i + 1) : String(i + 1);
    var TYPE = { choice: '选择题', blank: '填空题', self: '自评题' };
    var body = '';
    if (it.type === 'choice') {
      body = '<div class="ex-opts">' + it.options.map(function (o, j) {
        return '<button type="button" class="ex-opt" data-j="' + j + '">' + String.fromCharCode(65 + j) + '. ' + o + '</button>';
      }).join('') + '</div>';
    } else if (it.type === 'blank') {
      body = '<div class="ex-row"><input class="ex-input" type="text" placeholder="输入答案，公式可用 $...$" autocomplete="off" spellcheck="false">' +
        '<button type="button" class="ex-check">检查</button><button type="button" class="ex-hint">提示</button></div>';
    } else {
      body = '<textarea class="ex-area" rows="2" placeholder="先自己写出思路或答案，再点对照参考"></textarea>' +
        '<div class="ex-row"><button type="button" class="ex-reveal">对照参考</button>' +
        '<span class="ex-self" hidden><button type="button" class="ex-rate" data-ok="1">我会了</button>' +
        '<button type="button" class="ex-rate" data-ok="0">还要练</button></span></div>';
    }
    return '<div class="ex" data-id="' + id + '"><div class="ex-head"><span class="ex-num">' + num + '</span>' +
      '<span class="ex-type">' + (TYPE[it.type] || '练习') + '</span></div>' +
      '<div class="ex-q">' + it.q + '</div>' + body + '<div class="ex-fb" hidden></div></div>';
  }

  function buildPractice(path) {
    if (!practiceEl) return;
    practiceEl.innerHTML = '';
    if (path === 'index') return;
    ensureQuiz().then(function () {
      if (current.path !== path) return;
      var data = quizIndex.pages[path];
      if (!data || !data.items.length) return;
      practiceEl.innerHTML = '<div class="practice-head"><span class="kicker">Practice</span><h2>练一遍：做题 → 看步骤 → 自评</h2><p>先自己作答，再看解析。结果会进入「今日复习」。</p></div>' +
        data.items.map(exHtml).join('');
      renderMath(practiceEl);
      if (location.hash.indexOf('#practice') >= 0) practiceEl.scrollIntoView({ block: 'start' });
    });
  }

  function feedback(ex, ok, text) {
    var fb = ex.querySelector('.ex-fb');
    if (!fb) return;
    fb.hidden = false;
    fb.className = 'ex-fb ' + (ok ? 'ok' : 'bad');
    fb.textContent = text;
  }

  function norm(s) {
    return s.toLowerCase().replace(/\$|\s|\\left|\\right|\\quad|\\,|\\!/g, '').replace(/[（）()]/g, '');
  }

  if (practiceEl) {
    practiceEl.addEventListener('click', function (e) {
      var ex = e.target.closest('.ex'); if (!ex) return;
      var it = quizById && quizById[ex.dataset.id]; if (!it) return;
      var opt = e.target.closest('.ex-opt');
      if (opt) {
        if (ex.dataset.done) return;
        ex.dataset.done = '1';
        var pick = Number(opt.dataset.j), ok = pick === it.answer;
        ex.querySelectorAll('.ex-opt').forEach(function (b, j) {
          b.disabled = true;
          b.classList.toggle('right', j === it.answer);
          b.classList.toggle('wrong', !ok && j === pick);
        });
        feedback(ex, ok, ok ? '答对了。' + (it.exp || '') : '正确答案：' + String.fromCharCode(65 + it.answer) + '。' + (it.exp || ''));
        renderMath(ex.querySelector('.ex-fb'));
        recordResult(it.id, ok); return;
      }
      if (e.target.closest('.ex-hint')) {
        feedback(ex, false, '提示：' + (it.hint || '再想想定义和条件。')); return;
      }
      if (e.target.closest('.ex-check')) {
        if (ex.dataset.done) return;
        ex.dataset.done = '1';
        var val = norm(ex.querySelector('.ex-input').value);
        var answers = it.answers.map(norm);
        var ok2 = answers.indexOf(val) >= 0;
        feedback(ex, ok2, ok2 ? '答对了。' + (it.exp || '') : '参考答案：' + it.answers[0] + '。' + (it.exp || ''));
        renderMath(ex.querySelector('.ex-fb'));
        recordResult(it.id, ok2); return;
      }
      if (e.target.closest('.ex-reveal')) {
        var fb = ex.querySelector('.ex-fb');
        fb.hidden = false; fb.className = 'ex-fb';
        fb.textContent = '参考：' + (it.ref || '') + (it.exp ? '。' + it.exp : '');
        renderMath(fb);
        ex.querySelector('.ex-self').hidden = false; return;
      }
      var rate = e.target.closest('.ex-rate');
      if (rate) {
        recordResult(it.id, rate.dataset.ok === '1');
        ex.querySelector('.ex-self').hidden = true;
        var old = ex.querySelector('.ex-fb').textContent;
        feedback(ex, rate.dataset.ok === '1', old + ' · 已记录');
      }
    });
  }

  function renderReviewBox() {
    var box = $('reviewBox'); if (!box) return;
    ensureQuiz().then(function () {
      if (!$('reviewBox')) return;
      var now = Date.now(), due = [], learning = 0, known = 0;
      function itemOf(id) {
        var page = quizIndex.pages[id.replace(/-\d+$/, '')];
        if (!page) return null;
        return page.items.filter(function (x) { return x.id === id; })[0] || null;
      }
      Object.keys(review.items).forEach(function (id) {
        var r = review.items[id];
        if ((r.stage || 0) >= 3) known++; else learning++;
        if ((r.due || 0) <= now) due.push(id);
      });
      var html = '<div class="review-card"><div class="review-top"><span class="kicker">Spaced review</span><b>今日复习</b>' +
        '<span class="review-count">' + due.length + ' 项到期</span></div>';
      html += due.length
        ? '<div class="review-list">' + due.slice(0, 6).map(function (id) {
            var it = itemOf(id); if (!it) return '';
            var clean = it.q.replace(/\$/g, '').slice(0, 60);
            return '<a href="#/' + id.replace(/-\d+$/, '') + '#practice"><span>' + esc(clean) + '</span><small>' + esc(it.type === 'choice' ? '选择题' : it.type === 'blank' ? '填空题' : '自评题') + '</small></a>';
          }).join('') + '</div>'
        : '<p class="review-empty">还没有到期项目。打开任意一页，在页面底部做几道题就会出现在这里。</p>';
      html += '<div class="review-meta">在学 ' + learning + ' · 已掌握 ' + known + '</div></div>';
      box.innerHTML = html;
    });
  }

  /* ================= 文章头 / 目录 / 翻页 ================= */
  function renderHead(p, meta, h1) {
    var title = h1 ? h1.textContent : p.title;
    var defs = content.querySelectorAll('.card').length;
    var exs = content.querySelectorAll('.example').length;
    var maths = content.querySelectorAll('.math-block').length;
    var tags = Array.isArray(meta.tags) ? meta.tags : (meta.tags ? [meta.tags] : []);
    var html = '<h1>' + esc(title) + '</h1>';
    if (meta.summary) html += '<p class="summary">' + esc(meta.summary) + '</p>';
    html += '<div class="meta">';
    if (meta.level) html += '<span class="lv lv-' + esc(meta.level) + '">' + esc(meta.level) + '</span>';
    if (defs) html += '<span class="m">' + ICON.card + defs + ' 个概念</span>';
    if (exs) html += '<span class="m">' + maths + ' 组公式 · ' + exs + ' 道例题</span>';
    if (tags.length) html += '<span class="tags">' + tags.map(function (t) { return '<span class="tag">' + esc(t) + '</span>'; }).join('') + '</span>';
    html += '</div>';
    docHead.innerHTML = html;
    if (h1) h1.remove();
    return title;
  }

  function buildToc(path) {
    var used = {}, heads = content.querySelectorAll('h2, h3');
    if (spy) spy.disconnect();
    if (heads.length < 2) { tocEl.innerHTML = ''; return; }
    var html = '<h4>本页目录</h4>';
    heads.forEach(function (h) {
      h.id = slugify(h.textContent, used);
      var href = '#/' + path + '#' + h.id;
      h.insertAdjacentHTML('afterbegin', '<a class="anchor" href="' + href + '" aria-hidden="true">#</a>');
      html += '<a href="' + href + '" data-id="' + h.id + '" class="' + (h.tagName === 'H3' ? 'l3' : 'l2') + '">' + esc(h.textContent.replace(/^#/, '')) + '</a>';
    });
    html += '<a class="back-top" href="#/' + path + '">↑ 回到顶部</a>';
    tocEl.innerHTML = html;
    var links = tocEl.querySelectorAll('a[data-id]');
    spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (!en.isIntersecting) return;
        links.forEach(function (l) { l.classList.toggle('active', l.dataset.id === en.target.id); });
      });
    }, { rootMargin: '-72px 0px -72% 0px' });
    heads.forEach(function (h) { spy.observe(h); });
  }

  function buildPager(path) {
    var i = pages.findIndex(function (p) { return p.path === path; });
    var html = '';
    if (i > 0) html += '<a class="prev" href="#/' + pages[i - 1].path + '"><small>← 上一篇 · ' + esc(pages[i - 1].cat.title) + '</small><b>' + esc(pages[i - 1].title) + '</b></a>';
    if (i >= 0 && i < pages.length - 1) html += '<a class="next" href="#/' + pages[i + 1].path + '"><small>' + esc(pages[i + 1].cat.title) + ' · 下一篇 →</small><b>' + esc(pages[i + 1].title) + '</b></a>';
    $('pager').innerHTML = html;
  }

  function buildCrumbs(p) {
    var parts = ['<a href="#/index">首页</a>'];
    if (p) {
      parts.push('<a href="#/' + p.cat.pages[0].path + '">' + esc(p.cat.title) + '</a>');
      p.trail.forEach(function (t) { parts.push('<span>' + esc(t) + '</span>'); });
    }
    $('crumbs').innerHTML = parts.join('<span class="sep">/</span>');
  }

  /* ================= 首页 ================= */
  function renderHome() {
    renderReviewBox();
    var cats = $('home-cats');
    if (cats) {
      cats.className = 'cat-grid';
      cats.innerHTML = NAV.map(function (c) {
        var groups = c.children.map(function (g) { return g.title; }).slice(0, 6);
        return '<a class="cat-card" data-cat="' + c.id + '" href="#/' + c.pages[0].path + '">' +
          '<span class="cat-en">' + esc(CAT_EN[c.id] || '') + '</span>' +
          '<div class="ch"><b>' + esc(CAT_ICON[c.id]) + ' ' + esc(c.title) + '</b><span class="n">' + c.pages.length + ' 篇</span></div>' +
          '<p>' + esc(c.desc) + '</p><ul>' + groups.map(function (g) { return '<li>' + esc(g) + '</li>'; }).join('') + '</ul></a>';
      }).join('');
    }
    var stats = $('home-stats');
    if (!stats) return;
    stats.className = 'stats';
    var set = function (nums) {
      stats.innerHTML = [[NAV.length, '门课程'], [pages.length, '篇笔记'], [nums[0], '张电路图'], [nums[1], '道例题与练习']]
        .map(function (s) { return '<div class="stat"><b>' + s[0] + '</b><span>' + s[1] + '</span></div>'; }).join('');
    };
    set(['…', '…']);
    ensureIndex().then(function () {
      var a = 0, b = 0;
      docs.forEach(function (d) { a += d.d || 0; b += (d.x || 0) + (d.q || 0); });
      if ($('home-stats') === stats) set([a, b]);
    });
  }

  /* ================= 路由 ================= */
  function parseHash() {
    var h = decodeURIComponent(location.hash || '');
    if (h.indexOf('#/') !== 0) return { path: 'index', anchor: '' };
    var rest = h.slice(2), k = rest.indexOf('#');
    return { path: k >= 0 ? rest.slice(0, k) : rest, anchor: k >= 0 ? rest.slice(k + 1) : '' };
  }

  function scrollToAnchor(anchor, smooth) {
    if (!anchor) return false;
    var t = document.getElementById(anchor);
    if (t) t.scrollIntoView({ behavior: smooth ? 'smooth' : 'auto' });
    return !!t;
  }

  function route() {
    var r = parseHash(), path = r.path;
    if (path !== 'index' && !byPath[path]) path = 'index';
    if (path === current.path) { scrollToAnchor(r.anchor, true); return; }
    current.path = path;
    document.body.classList.remove('nav-open');
    var p = byPath[path] || null;
    renderSidebar(p ? p.cat : null);
    markActive(path, p ? p.cat : null);

    fetchDoc(path).then(function (md) {
      if (current.path !== path) return;
      var fm = parseFront(md);
      content.innerHTML = marked.parse(guardMath(fm.body));
      enhance(path);
      buildCrumbs(p);
      if (p) {
        var title = renderHead(p, fm.meta, content.querySelector('h1'));
        document.title = title + ' · ' + SITE;
        buildPager(path);
      } else {
        docHead.innerHTML = '';
        document.title = SITE;
        $('pager').innerHTML = '';
        renderHome();
      }
      buildToc(path);
      buildPractice(path);
      if (!scrollToAnchor(r.anchor, false)) window.scrollTo(0, 0);
      updateProgress();
    }).catch(function () {
      docHead.innerHTML = '<h1>页面未找到</h1>';
      content.innerHTML = '<p>无法加载 <code>docs/' + esc(path) + '.md</code>，这一页可能还在编写中。</p>';
      tocEl.innerHTML = ''; $('pager').innerHTML = ''; practiceEl.innerHTML = '';
    });
  }
  window.addEventListener('hashchange', route);

  /* ================= 电路图放大 ================= */
  var zoomEl = null;
  function closeZoom() {
    if (!zoomEl) return;
    zoomEl.classList.remove('on');
    document.body.classList.remove('zoomed');
    var el = zoomEl;
    zoomEl = null;
    setTimeout(function () { if (el.parentNode) el.parentNode.removeChild(el); }, 170);
  }
  function openZoom(svg) {
    if (!zoomEl) {
      zoomEl = document.createElement('div');
      zoomEl.className = 'svg-zoom';
      zoomEl.innerHTML = '<div class="svg-zoom-box"><button type="button" class="svg-zoom-close" aria-label="关闭">×</button>' +
        '<div class="svg-zoom-body"></div><div class="svg-zoom-hint">点击空白处或按 Esc 关闭</div></div>';
      document.body.appendChild(zoomEl);
      zoomEl.addEventListener('click', function (e) {
        if (e.target.closest('.svg-zoom-close')) { closeZoom(); return; }
        if (!e.target.closest('svg')) closeZoom();
      });
    }
    var body = zoomEl.querySelector('.svg-zoom-body');
    var clone = svg.cloneNode(true);
    clone.removeAttribute('width');
    clone.removeAttribute('height');
    body.innerHTML = '';
    body.appendChild(clone);
    requestAnimationFrame(function () {
      zoomEl.classList.add('on');
      document.body.classList.add('zoomed');
    });
  }
  content.addEventListener('click', function (e) {
    var svg = e.target.closest ? e.target.closest('.diagram svg') : null;
    if (svg) openZoom(svg);
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && zoomEl) closeZoom();
  }, true);

  function updateProgress() {
    var d = document.documentElement, max = d.scrollHeight - d.clientHeight;
    $('progress').style.width = (max > 0 ? Math.min(100, d.scrollTop / max * 100) : 0) + '%';
  }
  window.addEventListener('scroll', updateProgress, { passive: true });

  /* ================= 搜索 ================= */
  var palette = $('palette'), searchEl = $('search'), resultsEl = $('results');
  var indexReady = null, docs = null, activeIdx = -1;

  function plain(md) {
    return md.replace(/```\w*/g, ' ').replace(/<[^>]+>/g, ' ')
      .replace(/\[!(\w+)\]/g, ' ').replace(/\[([^\]]+)\]\([^)]*\)/g, '$1')
      .replace(/[#>*`|_]+/g, ' ').replace(/-{3,}/g, ' ').replace(/\s+/g, ' ');
  }
  function counts(body) {
    var m = 0, x = 0, q = 0, d = 0, kind = null;
    body.split(/\r?\n/).forEach(function (l) {
      var open = /^```(math|defs|example|quiz|svg)\s*$/.exec(l);
      if (open) { kind = open[1]; return; }
      if (/^```\s*$/.test(l)) { kind = null; return; }
      if (!kind) return;
      if (kind === 'defs' && l.trim()) m++;
      if (kind === 'example' && /^step\s*:/.test(l)) x++;
      if (kind === 'quiz' && l.trim()) q++;
      if (kind === 'svg' && /^<svg/.test(l)) d++;
    });
    return { m: m, x: x, q: q, d: d };
  }
  function ensureIndex() {
    if (!indexReady) {
      indexReady = fetch('assets/search-index.json').then(function (r) {
        if (!r.ok) throw new Error('no index');
        return r.json();
      }).catch(function () { return null; }).then(function (idx) {
        var pre = (idx && idx.docs) || {};
        return Promise.all(pages.map(function (p) {
          if (pre[p.path]) return pre[p.path];
          return fetchDoc(p.path).then(function (md) {
            var fm = parseFront(md || ''), c = counts(fm.body);
            var tags = Array.isArray(fm.meta.tags) ? fm.meta.tags.join(' ') : (fm.meta.tags || '');
            return { t: tags.toLowerCase(), x: plain(fm.body), m: c.m, ex: c.x, q: c.q };
          }).catch(function () { return { t: '', x: '', m: 0, ex: 0, q: 0 }; });
        })).then(function (list) {
          docs = pages.map(function (p, i) {
            return { p: p, text: list[i].x, tags: list[i].t, m: list[i].m || 0, x: list[i].ex || 0, q: list[i].q || 0, d: list[i].d || 0 };
          });
        });
      });
    }
    return indexReady;
  }

  function openSearch() { palette.hidden = false; searchEl.focus(); searchEl.select(); ensureIndex().then(doSearch); }
  function closeSearch() { palette.hidden = true; }

  function doSearch() {
    var q = searchEl.value.trim().toLowerCase();
    activeIdx = -1;
    if (!q) {
      resultsEl.innerHTML = '<div class="grp">快速跳转</div>' + NAV.map(function (c) {
        return '<a href="#/' + c.pages[0].path + '"><span class="r-title">' + esc(c.title) + '</span><span class="r-path">' + esc(c.desc) + '</span></a>';
      }).join('');
      return;
    }
    if (!docs) { resultsEl.innerHTML = '<div class="empty">正在建立索引…</div>'; return; }
    var terms = q.split(/\s+/).filter(Boolean), hits = [];
    docs.forEach(function (d) {
      var title = d.p.title.toLowerCase(), low = d.text.toLowerCase(), score = 0, firstPos = -1;
      for (var i = 0; i < terms.length; i++) {
        var t = terms[i], s = 0;
        if (title.indexOf(t) >= 0) s += 100;
        if (d.tags.indexOf(t) >= 0) s += 40;
        var pos = low.indexOf(t);
        if (pos >= 0) { s += 10 + Math.min(20, low.split(t).length); if (firstPos < 0) firstPos = pos; }
        if (!s) return;
        score += s;
      }
      var snip = '';
      if (firstPos >= 0) {
        var st = Math.max(0, firstPos - 30), en = Math.min(d.text.length, firstPos + 90);
        snip = (st > 0 ? '…' : '') + esc(d.text.slice(st, en)) + (en < d.text.length ? '…' : '');
        terms.forEach(function (t) {
          var re = new RegExp(esc(t).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'), 'ig');
          snip = snip.replace(re, '<mark>$&</mark>');
        });
      }
      hits.push({ p: d.p, score: score, snip: snip });
    });
    hits.sort(function (a, b) { return b.score - a.score; });
    if (!hits.length) { resultsEl.innerHTML = '<div class="empty">没有找到「' + esc(q) + '」相关内容</div>'; return; }
    var html = '', lastCat = null;
    hits.slice(0, 20).forEach(function (h) {
      if (h.p.cat !== lastCat) { html += '<div class="grp">' + esc(h.p.cat.title) + '</div>'; lastCat = h.p.cat; }
      html += '<a href="#/' + h.p.path + '"><span class="r-title">' + esc(h.p.title) + '</span><span class="r-path">' +
        esc(h.p.trail.join(' / ')) + '</span>' + (h.snip ? '<div class="r-snip">' + h.snip + '</div>' : '') + '</a>';
    });
    resultsEl.innerHTML = html;
  }

  searchEl.addEventListener('input', doSearch);
  searchEl.addEventListener('keydown', function (e) {
    var items = resultsEl.querySelectorAll('a');
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      if (!items.length) return;
      e.preventDefault();
      activeIdx = (activeIdx + (e.key === 'ArrowDown' ? 1 : -1) + items.length) % items.length;
      items.forEach(function (a, i) { a.classList.toggle('active', i === activeIdx); });
      items[activeIdx].scrollIntoView({ block: 'nearest' });
    } else if (e.key === 'Enter' && items.length) {
      location.hash = items[Math.max(activeIdx, 0)].getAttribute('href');
      closeSearch();
    }
  });
  resultsEl.addEventListener('click', function (e) { if (e.target.closest('a')) closeSearch(); });
  palette.addEventListener('click', function (e) { if (e.target === palette) closeSearch(); });
  $('searchBtn').addEventListener('click', openSearch);

  document.addEventListener('keydown', function (e) {
    var typing = /INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName);
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); palette.hidden ? openSearch() : closeSearch(); }
    else if (e.key === '/' && !typing && palette.hidden) { e.preventDefault(); openSearch(); }
    else if (e.key === 'Escape') { if (!palette.hidden) closeSearch(); }
  });

  $('themeBtn').addEventListener('click', function () {
    var next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    try { localStorage.setItem('ee-theme', next); } catch (e) {}
  });
  $('menuBtn').addEventListener('click', function () { document.body.classList.toggle('nav-open'); });
  $('scrim').addEventListener('click', function () { document.body.classList.remove('nav-open'); });

  route();
})();
