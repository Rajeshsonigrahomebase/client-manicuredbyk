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
        var im = $('img', t);
        $('#lb-content').innerHTML = im
          ? '<img src="' + im.getAttribute('src') + '" alt="' + im.getAttribute('alt') + '">'
          : $('.media', t).outerHTML;
        lb.showModal();
      });
    });
    $('.close', lb).addEventListener('click', function () { lb.close(); });
    lb.addEventListener('click', function (e) { if (e.target === lb) lb.close(); });
  }

  /* Pre-select service from ?service= */
  var sel = $('#service'), q = new URLSearchParams(location.search).get('service');
  if (sel && q) $$('option', sel).forEach(function (o, i) { if (o.text === q) sel.selectedIndex = i; });

  /* Colour swatches (tint the painted layer) */
  var artEl = $('[data-art]');
  if (artEl) {
    var sw = $$('.swatch', artEl), nm = $('.swatch-name', artEl);
    sw.forEach(function (b) {
      b.addEventListener('click', function () {
        sw.forEach(function (o) { o.setAttribute('aria-pressed', o === b); });
        artEl.style.setProperty('--polish', b.getAttribute('data-colour'));
        nm.textContent = b.getAttribute('data-name');
      });
    });
  }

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

  /* Reveal on entry (once) */
  $$('.rv-stagger').forEach(function (g) {
    $$(':scope > *', g).forEach(function (c, i) { c.style.setProperty('--k', i); });
  });
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.05 });
  $$('.rv, .rv-stagger, .rule, .mask').forEach(function (el) { io.observe(el); });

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
  var art = artEl, artStage = art && $('.art-stage', art), artLive = false;
  if (art && win.CSS && CSS.supports('position', 'sticky')) { art.classList.add('live'); artLive = true; }
  var ease = function (t) { return t * t * (3 - 2 * t); };
  var pxScale = coarse ? 0.5 : 1;

  function update() {
    ticking = false;
    var vh = win.innerHeight;
    header.classList.toggle('scrolled', win.scrollY > 8);

    if (hero) {
      var hr = hero.getBoundingClientRect();
      if (hr.bottom > 0) {
        var p = clamp(-hr.top / hr.height);
        if (heroMedia) heroMedia.style.transform = 'scale(' + (1 + 0.12 * p).toFixed(4) + ') translate3d(0,' + (p * 6).toFixed(2) + '%,0)';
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

    if (artLive) {
      var ar = art.getBoundingClientRect(), total = ar.height - artStage.offsetHeight;
      var ap = clamp((header.offsetHeight - ar.top) / total);
      var wipe = ease(clamp((ap - 0.2) / 0.55)), gl = clamp((ap - 0.72) / 0.23);
      art.style.setProperty('--p', ap.toFixed(4));
      art.style.setProperty('--scale', (0.84 + 0.16 * ease(clamp(ap / 0.2))).toFixed(4));
      art.style.setProperty('--wipe', wipe.toFixed(4));
      art.style.setProperty('--gloss', gl.toFixed(4));
      art.style.setProperty('--glossO', Math.sin(gl * Math.PI).toFixed(3));
      art.style.setProperty('--brushO', wipe > 0.002 && wipe < 0.998 ? 1 : 0);
      art.style.setProperty('--bob', (Math.sin(wipe * Math.PI * 4) * 1.5).toFixed(2));
      art.setAttribute('data-stage', ap < 0.22 ? 0 : ap < 0.75 ? 1 : 2);
    }

    darks.forEach(function (d) {
      var r = d.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var v = Math.min(clamp((vh * 0.9 - r.top) / (vh * 0.35)), clamp((r.bottom - vh * 0.3) / (vh * 0.25)));
      d.style.setProperty('--bgp', v.toFixed(3));
      d.classList.toggle('on', v > 0.5);
    });

  }
  function request() { if (!ticking) { ticking = true; win.requestAnimationFrame(update); } }
  win.addEventListener('scroll', request, { passive: true });
  win.addEventListener('resize', request);
  update();
})();
