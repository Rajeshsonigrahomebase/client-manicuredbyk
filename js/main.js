/* Manicured by K: small, dependency-free enhancements.
   Everything here is progressive: without JavaScript the site is fully readable and usable. */
(function () {
  'use strict';
  var doc = document, win = window;
  var reduce = win.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var coarse = win.matchMedia('(pointer: coarse)').matches;
  var $ = function (s, c) { return (c || doc).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || doc).querySelectorAll(s)); };
  var clamp = function (x) { return Math.max(0, Math.min(1, x)); };

  /* Menu */
  var btn = $('.menu-btn'), nav = $('#nav');
  function setMenu(open) {
    nav.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open);
    $('.label', btn).textContent = open ? 'Close' : 'Menu';
    doc.body.style.overflow = open ? 'hidden' : '';
  }
  if (btn && nav) {
    btn.addEventListener('click', function () { setMenu(!nav.classList.contains('open')); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a')) setMenu(false); });
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape') setMenu(false); });
    win.matchMedia('(min-width: 60rem)').addEventListener('change', function () { setMenu(false); });
  }

  /* Gallery lightbox */
  var lb = $('#lightbox');
  if (lb) {
    $$('.thumb').forEach(function (t) {
      t.addEventListener('click', function () {
        $('#lb-content').innerHTML = $('.media', t).outerHTML;
        lb.showModal();
      });
    });
    $('.close', lb).addEventListener('click', function () { lb.close(); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
  }

  /* Pre-select service from ?service= */
  var sel = $('#service'), q = new URLSearchParams(location.search).get('service');
  if (sel && q) $$('option', sel).forEach(function (o, i) { if (o.text === q) sel.selectedIndex = i; });

  /* Scroll header border */
  var header = $('.site-header');

  /* Dark sections need light text when motion is reduced (no scroll-linked fade) */
  var darks = $$('[data-dark]');
  var staticMode = reduce || !('IntersectionObserver' in win);
  if (staticMode) { darks.forEach(function (d) { d.classList.add('on'); }); }

  if (staticMode) {
    // Static experience: track only the header border.
    win.addEventListener('scroll', function () { header.classList.toggle('scrolled', win.scrollY > 8); }, { passive: true });
    return;
  }

  /* Split headings into words for staggered reveal */
  $$('[data-split]').forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.setAttribute('aria-label', words.join(' '));
    el.innerHTML = words.map(function (w, i) {
      return '<span class="sw" aria-hidden="true"><span style="--i:' + i + '">' + w + '</span></span>';
    }).join(' ');
  });

  /* Words that light up as you scroll */
  var statement = $('[data-words]'), wordEls = [], lit = -1;
  if (statement) {
    var text = statement.textContent.trim();
    statement.setAttribute('aria-label', text);
    statement.innerHTML = text.split(/\s+/).map(function (w) {
      return '<span class="w" aria-hidden="true">' + w + '</span>';
    }).join(' ');
    wordEls = $$('.w', statement);
  }

  /* Reveal on entry (once) */
  $$('.rv-stagger').forEach(function (g) {
    $$(':scope > *', g).forEach(function (c, i) { c.style.setProperty('--k', i); });
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.05 });
  $$('.rv, .rv-stagger, .rule, .mask, [data-split]').forEach(function (el) { io.observe(el); });

  /* Sticky story: swap the image as each step passes the middle of the screen */
  var story = $('.story');
  if (story) {
    var sio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) story.setAttribute('data-active', e.target.getAttribute('data-i')); });
    }, { rootMargin: '-45% 0px -45% 0px' });
    $$('.step', story).forEach(function (s) { sio.observe(s); });
  }

  /* Scroll-linked effects, one rAF-throttled handler */
  var hero = $('.hero'), heroMedia = $('[data-hero-media]'), heroCopy = $('[data-hero-copy]'), cue = $('.scroll-cue');
  var pxs = $$('[data-parallax]'), ticking = false;
  var pxScale = coarse ? 0.5 : 1;

  function update() {
    ticking = false;
    var vh = win.innerHeight;
    header.classList.toggle('scrolled', win.scrollY > 8);

    if (hero) {
      var hr = hero.getBoundingClientRect();
      if (hr.bottom > 0) {
        var p = clamp(-hr.top / hr.height);
        heroMedia.style.transform = 'scale(' + (1 + 0.12 * p).toFixed(4) + ') translate3d(0,' + (p * 6).toFixed(2) + '%,0)';
        heroCopy.style.transform = 'translate3d(0,' + (-p * 50).toFixed(1) + 'px,0)';
        heroCopy.style.opacity = Math.max(0, 1 - p * 1.5).toFixed(3);
        if (cue) cue.style.opacity = Math.max(0, 1 - p * 4).toFixed(3);
      }
    }

    pxs.forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.bottom < -100 || r.top > vh + 100) return;
      var speed = parseFloat(el.getAttribute('data-parallax')) * pxScale;
      var y = (r.top + r.height / 2 - vh / 2) * -speed;
      $('.px', el).style.transform = 'translate3d(0,' + y.toFixed(1) + 'px,0)';
    });

    darks.forEach(function (d) {
      var r = d.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var v = Math.min(clamp((vh * 0.9 - r.top) / (vh * 0.35)), clamp((r.bottom - vh * 0.3) / (vh * 0.25)));
      d.style.setProperty('--bgp', v.toFixed(3));
      d.classList.toggle('on', v > 0.5);
    });

    if (statement) {
      var sr = statement.getBoundingClientRect();
      var prog = clamp((vh * 0.85 - sr.top) / (vh * 0.55 + sr.height * 0.5));
      var n = Math.round(prog * wordEls.length);
      if (n !== lit) {
        wordEls.forEach(function (w, i) { w.classList.toggle('lit', i < n); });
        lit = n;
      }
    }
  }
  function request() { if (!ticking) { ticking = true; win.requestAnimationFrame(update); } }
  win.addEventListener('scroll', request, { passive: true });
  win.addEventListener('resize', request);
  update();
})();
