/* FILE: typeahead.js - suggestion dropdowns used by:
   1) the header search icon (products, categories, pages)
   2) the enquiry form (Country, Interested product) - see suggest.js
   Loaded on every page, right after products.js. */
(function () {
  var s = document.currentScript;
  var src = (s && s.getAttribute('src')) || 'assets/js/typeahead.js';
  var ROOT = src.replace(/assets\/js\/typeahead\.js.*$/, '');

  /* ---------- helpers ---------- */
  function esc(t) {
    return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function norm(t) {
    return String(t || '').toLowerCase().replace(/&/g, ' and ').replace(/[^a-z0-9]+/g, ' ').trim();
  }
  function tokens(q) {
    var n = norm(q);
    return n ? n.split(' ') : [];
  }
  /* wraps the typed letters in <mark> (works on the original text, case-insensitive) */
  function mark(text, toks) {
    var out = esc(text);
    if (!toks.length) return out;
    toks.slice().sort(function (a, b) { return b.length - a.length; }).forEach(function (t) {
      if (t.length < 1) return;
      var re = new RegExp('(' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')(?![^<]*>)', 'ig');
      out = out.replace(re, '<mark>$1</mark>');
    });
    return out;
  }
  /* score: 0 = best, null = no match. Every typed word must be found. */
  function score(hay, toks, first) {
    if (!toks.length) return 50;
    var h = ' ' + norm(hay), joined = h.replace(/ /g, ''), total = 0;
    for (var i = 0; i < toks.length; i++) {
      var t = toks[i];
      if (h.indexOf(' ' + t) > -1) total += 0;        // a word starts with it
      else if (h.indexOf(t) > -1) total += 3;         // found inside a word
      else if (joined.indexOf(t) > -1) total += 4;    // yw2513 finds YW-2513
      else if (t.length > 3 && t.slice(-1) === 's' && h.indexOf(t.slice(0, -1)) > -1) total += 2; // plural
      else return null;
    }
    if (first && norm(first).indexOf(toks.join(' ')) === 0) total -= 2; // name starts with the whole query
    return total;
  }

  /* ---------- the dropdown engine ---------- */
  var uid = 0;
  function attach(input, o) {
    var id = 'ta' + (++uid);
    var box = document.createElement('div');
    box.className = 'ta-list' + (o.cls ? ' ' + o.cls : '');
    box.id = id;
    box.setAttribute('role', 'listbox');
    box.hidden = true;
    var host = o.host || input.parentNode;
    host.appendChild(box);
    input.setAttribute('role', 'combobox');
    input.setAttribute('aria-autocomplete', 'list');
    input.setAttribute('aria-expanded', 'false');
    input.setAttribute('aria-controls', id);
    input.setAttribute('autocomplete', 'off');

    var items = [], active = -1, isOpen = false;

    function open() {
      if (isOpen) return;
      isOpen = true; box.hidden = false;
      input.setAttribute('aria-expanded', 'true');
      requestAnimationFrame(function () { box.classList.add('on'); });
    }
    function close() {
      if (!isOpen) return;
      isOpen = false; active = -1;
      box.classList.remove('on');
      input.setAttribute('aria-expanded', 'false');
      input.removeAttribute('aria-activedescendant');
      setTimeout(function () { if (!isOpen) box.hidden = true; }, 160);
    }
    function setActive(i, scroll) {
      var els = box.querySelectorAll('.ta-item');
      if (active > -1 && els[active]) els[active].classList.remove('act');
      active = i;
      if (i > -1 && els[i]) {
        els[i].classList.add('act');
        input.setAttribute('aria-activedescendant', els[i].id);
        if (scroll !== false) {
          var t = els[i].offsetTop, b = t + els[i].offsetHeight;
          if (t < box.scrollTop) box.scrollTop = t - 40;
          else if (b > box.scrollTop + box.clientHeight) box.scrollTop = b - box.clientHeight + 8;
        }
      } else input.removeAttribute('aria-activedescendant');
    }
    function pick(i) {
      var it = items[i];
      if (!it) return;
      close();
      if (o.onPick) o.onPick(it, input);
    }
    function render() {
      var q = input.value, toks = tokens(q);
      items = o.source(q, toks) || [];
      var html = '', last = null;
      if (!items.length) {
        html = '<div class="ta-empty">' + (o.empty ? o.empty(q) : 'No matches') + '</div>';
      }
      items.forEach(function (it, i) {
        if (it.group && it.group !== last) { html += '<div class="ta-group">' + esc(it.group) + '</div>'; last = it.group; }
        html += '<div class="ta-item" role="option" id="' + id + '-' + i + '" data-i="' + i + '" style="--d:' + Math.min(i, 8) * 22 + 'ms">' +
          (it.img ? '<img class="ta-img" src="' + esc(it.img) + '" alt="" loading="lazy" onerror="this.style.visibility=\'hidden\'">' :
            it.icon ? '<span class="ta-ico" aria-hidden="true">' + it.icon + '</span>' : '') +
          '<span class="ta-txt"><span class="ta-main">' + mark(it.label, toks) + '</span>' +
          (it.sub ? '<span class="ta-sub">' + mark(it.sub, toks) + '</span>' : '') + '</span>' +
          (it.tag ? '<span class="ta-tag">' + esc(it.tag) + '</span>' : '') + '</div>';
      });
      if (o.footer) html += o.footer(q, items);
      box.innerHTML = html;
      active = -1;
      if (items.length && toks.length) setActive(0, false);
      open();
      if (o.onRender) o.onRender(box);
    }
    input.addEventListener('input', render);
    input.addEventListener('focus', function () { if (o.openOnFocus !== false) render(); });
    input.addEventListener('click', function () { if (!isOpen && o.openOnFocus !== false) render(); });
    input.addEventListener('blur', function () { setTimeout(close, 120); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') {
        e.preventDefault(); if (!isOpen) render();
        if (items.length) setActive((active + 1) % items.length);
      } else if (e.key === 'ArrowUp') {
        e.preventDefault();
        if (items.length) setActive(active <= 0 ? items.length - 1 : active - 1);
      } else if (e.key === 'Enter') {
        if (isOpen && active > -1) { e.preventDefault(); pick(active); }
        else if (o.onEnter) { e.preventDefault(); o.onEnter(input, items); }
      } else if (e.key === 'Escape') {
        if (isOpen) { e.stopPropagation(); close(); }
      } else if (e.key === 'Tab') close();
    });
    box.addEventListener('mousedown', function (e) {
      e.preventDefault(); // keep focus in the input
      var el = e.target.closest('.ta-item');
      if (el) pick(+el.getAttribute('data-i'));
    });
    box.addEventListener('mousemove', function (e) {
      var el = e.target.closest('.ta-item');
      if (el) { var i = +el.getAttribute('data-i'); if (i !== active) setActive(i, false); }
    });
    return { open: render, close: close, box: box };
  }

  /* ---------- data ---------- */
  var P = function () { return (window.DDC_PRODUCTS || []).filter(function (p) { return p.published !== false; }); };
  var C = function () { return (window.DDC_CATEGORIES || []).filter(function (c) { return c.published !== false; }); };
  var catTitle = {};
  C().forEach(function (c) { catTitle[c.slug] = c.title; });

  var ICON = {
    cat: '<svg viewBox="0 0 24 24" width="18" height="18"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" d="M4 4h7v7H4zM13 4h7v7h-7zM4 13h7v7H4zM13 13h7v7h-7z"/></svg>',
    page: '<svg viewBox="0 0 24 24" width="18" height="18"><path fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" d="M7 3h7l5 5v13H7zM14 3v5h5"/></svg>',
    globe: '<svg viewBox="0 0 24 24" width="18" height="18"><g fill="none" stroke="currentColor" stroke-width="1.8"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/></g></svg>'
  };

  /* ---------- 1) header site search ---------- */
  var PAGES = [
    ['Home', 'index.html', 'home start'], ['About us', 'about.html', 'company who we are'], ['All products', 'products.html', 'catalogue categories'],
    ['Services & support', 'services.html', 'technical help service'], ["Let's Talk / Contact", 'contact.html', 'contact phone email address location'],
    ['Request a quotation', 'enquiry.html', 'enquiry quote price'], ['Brands', 'brands.html', 'brands'], ['Gallery', 'gallery.html', 'photos pictures']
  ];
  function siteSource(q, toks) {
    var out = [];
    if (!toks.length) {
      C().forEach(function (c) {
        out.push({ group: 'Browse categories', label: c.title, icon: ICON.cat, href: ROOT + 'categories/' + c.slug + '.html', tag: 'Category' });
      });
      return out;
    }
    var cs = [], ps = [], pg = [];
    C().forEach(function (c) {
      var sc = score(c.title + ' ' + (c.type || '') + ' ' + (c.brand || ''), toks, c.title);
      if (sc !== null) cs.push([sc, { group: 'Categories', label: c.title, icon: ICON.cat, href: ROOT + 'categories/' + c.slug + '.html', tag: 'Category' }]);
    });
    P().forEach(function (p) {
      var sc = score([p.name, p.model, p.brand, p.type, p.config, catTitle[p.category]].join(' '), toks, p.name);
      if (sc !== null) ps.push([sc, { group: 'Products', label: p.name, sub: [catTitle[p.category], p.brand].filter(Boolean).join(' \u00b7 '), img: ROOT + p.image, href: ROOT + 'products/' + p.slug + '.html' }]);
    });
    PAGES.forEach(function (x) {
      var sc = score(x[0] + ' ' + x[2], toks, x[0]);
      if (sc !== null) pg.push([sc, { group: 'Pages', label: x[0], icon: ICON.page, href: ROOT + x[1], tag: 'Page' }]);
    });
    var by = function (a, b) { return a[0] - b[0]; };
    cs.sort(by); ps.sort(by); pg.sort(by);
    return cs.slice(0, 3).concat(ps.slice(0, 10), pg.slice(0, 2)).map(function (x) { return x[1]; });
  }

  var li = document.querySelector('.nav-search');
  if (li) {
    var btn = li.querySelector('.ns-btn'), inp = li.querySelector('.ns-in'), clr = li.querySelector('.ns-x');
    var ta = attach(inp, {
      cls: 'ta-site', host: li.querySelector('.ns-box'), source: siteSource,
      empty: function (q) { return 'No match for \u201c' + esc(q) + '\u201d. Try a model number or <a href="' + ROOT + 'contact.html">ask our team</a>.'; },
      onPick: function (it) { location.href = it.href; },
      onEnter: function (input, items) { if (items[0]) location.href = items[0].href; }
    });
    var openS = function () {
      li.classList.add('open'); btn.setAttribute('aria-expanded', 'true');
      setTimeout(function () { inp.focus(); }, 60);
    };
    var closeS = function () {
      li.classList.remove('open'); btn.setAttribute('aria-expanded', 'false');
      inp.value = ''; ta.close();
    };
    btn.addEventListener('click', function () { li.classList.contains('open') ? closeS() : openS(); });
    clr.addEventListener('click', closeS);
    inp.addEventListener('keydown', function (e) { if (e.key === 'Escape') { closeS(); btn.focus(); } });
    document.addEventListener('mousedown', function (e) { if (li.classList.contains('open') && !li.contains(e.target)) closeS(); });
    document.addEventListener('keydown', function (e) {
      var tag = (document.activeElement && document.activeElement.tagName) || '';
      if (e.key === '/' && !/INPUT|TEXTAREA|SELECT/.test(tag)) { e.preventDefault(); openS(); }
    });
  }

  /* ---------- 2) enquiry form fields (called by suggest.js) ---------- */
  function wrapField(input) {
    var w = document.createElement('span');
    w.className = 'ta-wrap';
    input.parentNode.insertBefore(w, input);
    w.appendChild(input);
    return w;
  }
  function countrySource(q, toks) {
    var all = window.DDC_COUNTRIES || [];
    if (!toks.length) {
      var pop = ['Sri Lanka', 'India', 'Bangladesh', 'Maldives', 'Pakistan', 'Nepal', 'United Arab Emirates', 'Kenya'];
      return pop.filter(function (x) { return all.indexOf(x) > -1; }).map(function (x) { return { group: 'Popular', label: x, icon: ICON.globe, value: x }; });
    }
    var r = [];
    all.forEach(function (c) {
      var sc = score(c, toks, c);
      if (sc !== null) r.push([sc, c]);
    });
    r.sort(function (a, b) { return a[0] - b[0] || a[1].localeCompare(b[1]); });
    return r.slice(0, 8).map(function (x) { return { label: x[1], icon: ICON.globe, value: x[1] }; });
  }
  function productSource(q, toks) {
    var list = P(), r = [];
    if (!toks.length) {
      return list.filter(function (p) { return p.featured; }).slice(0, 8).map(function (p) {
        return { group: 'Popular products', label: p.name, sub: catTitle[p.category], img: ROOT + p.image, value: p.name };
      });
    }
    list.forEach(function (p) {
      var sc = score([p.name, p.model, p.brand, p.type, p.config, catTitle[p.category]].join(' '), toks, p.name);
      if (sc !== null) r.push([sc, p]);
    });
    r.sort(function (a, b) { return a[0] - b[0]; });
    return r.slice(0, 8).map(function (x) {
      var p = x[1];
      return { label: p.name, sub: [catTitle[p.category], p.brand].filter(Boolean).join(' \u00b7 '), img: ROOT + p.image, value: p.name };
    });
  }
  function field(input, kind) {
    var host = wrapField(input);
    attach(input, {
      host: host,
      source: kind === 'country' ? countrySource : productSource,
      empty: function () { return 'No suggestion \u2013 you can still type it in your own words.'; },
      onPick: function (it, inp) {
        inp.value = it.value;
        inp.dispatchEvent(new Event('change', { bubbles: true }));
      }
    });
  }

  window.DDC_TA = { attach: attach, field: field };
})();
