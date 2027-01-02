(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Tagline: cycle the word after "I build, launch and sell/grow" once the intro animation finishes
  (function () {
    var box = document.querySelector('.tagline .hrot');
    if (!box || reduce || !box.animate) return;
    var words = (box.getAttribute('data-words') || '').split('|').filter(Boolean);
    if (words.length < 2) return;
    var idx = 0;
    var cur = box.querySelector('.hrot__w');
    var ease = 'cubic-bezier(.3, 1.3, .5, 1)';
    function swap() {
      idx = (idx + 1) % words.length;
      var next = document.createElement('span');
      next.className = 'hrot__w hrot__w--in';
      next.textContent = words[idx];
      box.style.width = box.offsetWidth + 'px';
      box.appendChild(next);
      var w = next.offsetWidth;
      // Shrink long phrases (e.g. "productivity apps") so they stay on one line on narrow screens
      var avail = box.closest('.tagline').clientWidth * 0.9;
      if (w > avail) { next.style.fontSize = (avail / w) + 'em'; w = next.offsetWidth; }
      requestAnimationFrame(function () { box.style.width = w + 'px'; });
      cur.animate([{ transform: 'none', opacity: 1 }, { transform: 'translateY(-110%) rotate(-4deg)', opacity: 0 }], { duration: 380, easing: 'ease-in', fill: 'forwards' });
      var a = next.animate([{ transform: 'translateY(110%) rotate(4deg)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 480, easing: ease, delay: 120, fill: 'backwards' });
      var old = cur;
      a.onfinish = function () {
        old.remove();
        next.classList.remove('hrot__w--in');
        box.style.width = '';
      };
      cur = next;
    }
    setTimeout(function () { swap(); setInterval(swap, 1700); }, 2600);
  })();

  // Tagline: alternate the highlighted verb between "sell" and "grow"
  (function () {
    var el = document.querySelector('.tagline .hswap');
    if (!el || reduce || !el.animate) return;
    var words = (el.getAttribute('data-words') || '').split('|').filter(Boolean);
    if (words.length < 2) return;
    // Fix the width to the widest word so the pink box doesn't jump
    var w = 0;
    words.forEach(function (t) { el.textContent = t; w = Math.max(w, el.offsetWidth); });
    el.textContent = words[0];
    el.style.minWidth = w + 'px';
    var idx = 0;
    function flip() {
      idx = (idx + 1) % words.length;
      var out = el.animate([{ transform: 'none', opacity: 1 }, { transform: 'translateY(-60%) scaleY(.4)', opacity: 0 }], { duration: 220, easing: 'ease-in' });
      out.onfinish = function () {
        el.textContent = words[idx];
        el.animate([{ transform: 'translateY(60%) scaleY(.4)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 380, easing: 'cubic-bezier(.3, 1.4, .5, 1)' });
      };
    }
    setTimeout(function () { flip(); setInterval(flip, 3400); }, 3400);
  })();

  function ga(name, params) {
    if (typeof gtag === 'function') gtag('event', name, params || {});
  }

  // Dollar signs fly out of $ counters in all directions
  var dollarColors = ['#1f9d55', '#2bb36a', '#f2b705', '#16803f'];
  function spawnDollar(el, big) {
    if (!el.animate) return;
    var r = el.getBoundingClientRect();
    var d = document.createElement('span');
    d.textContent = '$';
    d.setAttribute('aria-hidden', 'true');
    var size = big ? 18 + Math.random() * 16 : 12 + Math.random() * 10;
    d.style.cssText = 'position:fixed;left:' + (r.left + r.width / 2) + 'px;top:' + (r.top + r.height / 2) +
      'px;font-weight:800;pointer-events:none;z-index:9999;will-change:transform,opacity;line-height:1;' +
      'font-size:' + size + 'px;color:' + dollarColors[Math.floor(Math.random() * dollarColors.length)];
    document.body.appendChild(d);
    var ang = Math.random() * Math.PI * 2;
    var dist = (big ? 90 : 50) + Math.random() * (big ? 110 : 60);
    var dx = Math.cos(ang) * dist, dy = Math.sin(ang) * dist;
    var rot = (Math.random() - 0.5) * 120;
    var a = d.animate([
      { transform: 'translate(-50%,-50%) scale(.4) rotate(0deg)', opacity: 0 },
      { transform: 'translate(calc(-50% + ' + dx * 0.3 + 'px),calc(-50% + ' + dy * 0.3 + 'px)) scale(1)', opacity: 1, offset: 0.2 },
      { transform: 'translate(calc(-50% + ' + dx + 'px),calc(-50% + ' + (dy + 30) + 'px)) scale(.8) rotate(' + rot + 'deg)', opacity: 0 }
    ], { duration: 900 + Math.random() * 600, easing: 'cubic-bezier(.2,.7,.3,1)' });
    a.onfinish = function () { d.remove(); };
  }

  // About stats: on hover, the block's icon bursts out in all directions like confetti
  function iconConfetti(block, svg, bg) {
    var r = block.getBoundingClientRect();
    var cx = r.left + r.width / 2, cy = r.top + r.height / 2;
    var ang = Math.random() * Math.PI * 2;
    // start on the block's edge in the direction of travel
    var ex = Math.cos(ang), ey = Math.sin(ang);
    var t = Math.min(Math.abs((r.width / 2) / (ex || 1e-6)), Math.abs((r.height / 2) / (ey || 1e-6)));
    var sx = cx + ex * t * 0.85, sy = cy + ey * t * 0.85;
    var size = 18 + Math.random() * 12;
    var c = document.createElement('span');
    c.setAttribute('aria-hidden', 'true');
    c.style.cssText = 'position:fixed;left:' + sx + 'px;top:' + sy + 'px;width:' + size + 'px;height:' + size +
      'px;display:flex;align-items:center;justify-content:center;border:1.5px solid #111;border-radius:6px;' +
      'pointer-events:none;z-index:9999;will-change:transform,opacity;color:#111;background:' + bg;
    var icon = svg.cloneNode(true);
    icon.style.width = icon.style.height = (size * 0.6) + 'px';
    c.appendChild(icon);
    document.body.appendChild(c);
    var dist = 60 + Math.random() * 110;
    var dx = ex * dist, dy = ey * dist;
    var spin = (Math.random() - 0.5) * 720;
    var a = c.animate([
      { transform: 'translate(-50%,-50%) scale(.3) rotate(0deg)', opacity: 0 },
      { transform: 'translate(calc(-50% + ' + dx * 0.35 + 'px),calc(-50% + ' + dy * 0.35 + 'px)) scale(1) rotate(' + spin * 0.3 + 'deg)', opacity: 1, offset: 0.2 },
      { transform: 'translate(calc(-50% + ' + dx * 0.8 + 'px),calc(-50% + ' + (dy * 0.8 + 30) + 'px)) scale(.9) rotate(' + spin * 0.75 + 'deg)', opacity: 1, offset: 0.7 },
      { transform: 'translate(calc(-50% + ' + dx + 'px),calc(-50% + ' + (dy + 60) + 'px)) scale(.7) rotate(' + spin + 'deg)', opacity: 0 }
    ], { duration: 1000 + Math.random() * 600, easing: 'cubic-bezier(.15,.7,.35,1)' });
    a.onfinish = function () { c.remove(); };
  }
  if (!reduce && document.body.animate && window.matchMedia('(hover: hover)').matches) {
    document.querySelectorAll('.stat').forEach(function (block) {
      var svg = block.querySelector('.stat__icon svg');
      if (!svg) return;
      var timer = null;
      block.addEventListener('mouseenter', function () {
        var bg = getComputedStyle(block).backgroundColor;
        for (var k = 0; k < 14; k++) iconConfetti(block, svg, bg);
        clearInterval(timer);
        timer = setInterval(function () { iconConfetti(block, svg, bg); }, 140);
      });
      block.addEventListener('mouseleave', function () { clearInterval(timer); timer = null; });
    });
  }

  // Launch posts: on open, tiny copies of the product's icon tile burst out from the post's icon
  function launchTile(origin, src, i) {
    var r = origin.getBoundingClientRect();
    if (r.bottom < 0 || r.top > window.innerHeight) return;
    var size = 20 + Math.random() * 18;
    var t = document.createElement('img');
    t.src = src;
    t.alt = '';
    t.setAttribute('aria-hidden', 'true');
    t.style.cssText = 'position:fixed;left:' + (r.left + r.width / 2) + 'px;top:' + (r.top + r.height / 2) +
      'px;width:' + size + 'px;height:' + size + 'px;pointer-events:none;z-index:9999;will-change:transform,opacity;';
    document.body.appendChild(t);
    // spread evenly around the circle with jitter, so the first wave reads as a ring
    var ang = (i / 14) * Math.PI * 2 + (Math.random() - 0.5) * 0.6;
    var dist = 120 + Math.random() * 220;
    var dx = Math.cos(ang) * dist, dy = Math.sin(ang) * dist;
    var spin = (Math.random() - 0.5) * 540;
    var a = t.animate([
      { transform: 'translate(-50%,-50%) scale(.2) rotate(0deg)', opacity: 0 },
      { transform: 'translate(calc(-50% + ' + dx * 0.3 + 'px),calc(-50% + ' + dy * 0.3 + 'px)) scale(1) rotate(' + spin * 0.3 + 'deg)', opacity: 1, offset: 0.18 },
      { transform: 'translate(calc(-50% + ' + dx * 0.85 + 'px),calc(-50% + ' + (dy * 0.85 + 40) + 'px)) scale(.9) rotate(' + spin * 0.8 + 'deg)', opacity: 1, offset: 0.7 },
      { transform: 'translate(calc(-50% + ' + dx + 'px),calc(-50% + ' + (dy + 90) + 'px)) scale(.6) rotate(' + spin + 'deg)', opacity: 0 }
    ], { duration: 1300 + Math.random() * 700, easing: 'cubic-bezier(.15,.7,.35,1)' });
    a.onfinish = function () { t.remove(); };
  }
  var launchPost = document.querySelector('[data-launch-icon]');
  if (launchPost && !reduce && document.body.animate) {
    var src = launchPost.getAttribute('data-launch-icon');
    var origin = launchPost.querySelector('.product-hero__icon') || launchPost;
    var pre = new Image();
    pre.onload = function () {
      setTimeout(function () {
        var n = 0;
        for (; n < 14; n++) launchTile(origin, src, n);
        var trickle = setInterval(function () {
          launchTile(origin, src, Math.random() * 14);
          if (++n >= 26) clearInterval(trickle);
        }, 90);
      }, 350);
    };
    pre.src = src;
  }

  // Icon tiles: on hover, the same burst as a launch post opening
  if (!reduce && document.body.animate && window.matchMedia('(hover: hover)').matches) {
    document.querySelectorAll('.launch__icon, .lcard__badge, .entry__badge, .product-hero__icon').forEach(function (icon) {
      var timer = null;
      icon.addEventListener('mouseenter', function () {
        var src = icon.currentSrc || icon.src;
        for (var k = 0; k < 14; k++) launchTile(icon, src, k);
        clearInterval(timer);
        timer = setInterval(function () { launchTile(icon, src, Math.random() * 14); }, 90);
      });
      icon.addEventListener('mouseleave', function () { clearInterval(timer); timer = null; });
    });
  }

  // Year in review video: count the first play, and mute the showreel if it is playing with sound
  document.querySelectorAll('.yir-video').forEach(function (v) {
    var play = v.parentNode.querySelector('.yir-play');
    if (play) {
      var begin = function () { if (play.hidden) return; play.hidden = true; v.controls = true; v.play(); v.focus(); };
      v.controls = false; play.hidden = false;
      play.addEventListener('click', begin);
      v.addEventListener('click', begin);
    }
    v.addEventListener('play', function once() { ga('year_in_review_play'); v.removeEventListener('play', once); });
    v.addEventListener('play', function () {
      var r = document.querySelector('.reel__video'), b = document.querySelector('.reel__sound');
      if (r && !r.muted && b) b.click();
    });
  });

  // Showreel: muted autoplay while on screen (unless reduced motion), sound toggle
  var reel = document.querySelector('.reel__video');
  if (reel) {
    var btn = document.querySelector('.reel__sound');
    if (reduce) { reel.controls = true; }
    else if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (en) {
        en.forEach(function (x) { if (x.isIntersecting) { var p = reel.play(); if (p && p.catch) p.catch(function () { reel.controls = true; }); } else reel.pause(); });
      }, { threshold: 0.25 }).observe(reel);
    }
    if (btn) btn.addEventListener('click', function () {
      reel.muted = !reel.muted;
      if (!reel.muted) { reel.play(); ga('showreel_sound_on'); }
      btn.setAttribute('aria-pressed', String(!reel.muted));
      btn.textContent = reel.muted ? 'Sound on' : 'Sound off';
    });
    reel.addEventListener('play', function once() { ga('showreel_play'); reel.removeEventListener('play', once); });
  }

  // Counters: count up from zero, then bump (and burst dollars for $ counters)
  function runCounter(el, i) {
    var target = parseInt(el.getAttribute('data-count'), 10) || 0;
    var pre = el.getAttribute('data-prefix') || '', suf = el.getAttribute('data-suffix') || '';
    var fmt = function (n) { return pre + n.toLocaleString('en-AU') + suf; };
    var run = (el._countRun || 0) + 1;
    el._countRun = run;
    el.classList.remove('bump');
    if (reduce) { el.textContent = fmt(target); return; }
    el.style.display = 'inline-block';
    el.textContent = fmt(0);
    var money = pre === '$';
    var start = null, delay = 450 + i * 120, dur = 1300, lastSpawn = 0;
    function step(now) {
      if (el._countRun !== run) return;
      if (start === null) start = now + delay;
      var p = Math.max(0, Math.min(1, (now - start) / dur));
      el.textContent = fmt(Math.round(target * (1 - Math.pow(1 - p, 3))));
      if (money && p > 0 && p < 1 && now - lastSpawn > 70) { lastSpawn = now; spawnDollar(el, false); }
      if (p < 1) requestAnimationFrame(step);
      else {
        void el.offsetWidth;
        el.classList.add('bump');
        if (money) for (var k = 0; k < 16; k++) spawnDollar(el, true);
      }
    }
    requestAnimationFrame(step);
  }
  function runCounters(scope) {
    var i = 0;
    scope.querySelectorAll('[data-count]').forEach(function (el) {
      if (el.closest('[hidden]')) return;
      runCounter(el, i++);
    });
  }
  runCounters(document);

  // Homepage counters: hidden by default, toggled by the hero button; replay all animations on show
  var tileToggle = document.querySelector('.hero__toggle');
  var tileBox = document.getElementById('hero-tiles');
  if (tileToggle && tileBox) {
    var hero = tileBox.closest('.hero');
    tileToggle.addEventListener('click', function () {
      var show = tileBox.hidden;
      tileBox.hidden = !show;
      if (hero) hero.classList.toggle('hero--tiles', show);
      tileToggle.setAttribute('aria-expanded', String(show));
      tileToggle.textContent = show ? 'Hide the numbers' : 'Show the numbers';
      if (show) {
        tileBox.querySelectorAll('[data-count]').forEach(function (el) { el.textContent = (el.getAttribute('data-prefix') || '') + '0' + (el.getAttribute('data-suffix') || ''); });
        runCounters(tileBox);
      }
      ga(show ? 'hero_numbers_show' : 'hero_numbers_hide');
    });
  }

  // Home launch grid: cards rise in as they scroll into view; each launch clip loads and autoplays (muted loop)
  // only while on screen. Phones get the portrait recording, wider screens the 16:9 desktop recording.
  // Under reduced motion the clips stay on their poster frame.
  var lcards = document.querySelectorAll('.lcard');
  if (lcards.length) {
    if ('IntersectionObserver' in window && !reduce) {
      var lio = new IntersectionObserver(function (entries) {
        entries.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('in'); lio.unobserve(x.target); } });
      }, { rootMargin: '0px 0px -40px 0px', threshold: 0.1 });
      lcards.forEach(function (c) { lio.observe(c); });
    } else {
      lcards.forEach(function (c) { c.classList.add('in'); });
    }
    var tall = window.matchMedia('(max-width: 600px)').matches;
    var clips = document.querySelectorAll('.lcard__video');
    clips.forEach(function (v) {
      var src = v.getAttribute(tall ? 'data-tall' : 'data-wide');
      v.poster = v.getAttribute(tall ? 'data-tall-poster' : 'data-wide-poster');
      v.width = tall ? 360 : 960; v.height = tall ? 640 : 540;
      if (tall) v.closest('.lcard__mediawrap').classList.add('is-tall');
      v.dataset.src = src;
    });
    if (!reduce && 'IntersectionObserver' in window) {
      var vio = new IntersectionObserver(function (entries) {
        entries.forEach(function (x) {
          var v = x.target;
          if (x.isIntersecting) {
            if (!v.getAttribute('src')) { v.src = v.dataset.src; v.preload = 'auto'; }
            var pr = v.play(); if (pr && pr.catch) pr.catch(function () {});
          } else if (!v.paused) v.pause();
        });
      }, { threshold: 0.35, rootMargin: '200px 0px' });
      clips.forEach(function (v) { vio.observe(v); });
    }
  }

  // Feed rows animate in as they scroll into view
  var rows = document.querySelectorAll('.launch');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      var n = 0;
      entries.forEach(function (e) {
        if (e.isIntersecting) {
          e.target.style.setProperty('--n', n++);
          e.target.classList.add('in');
          io.unobserve(e.target);
        }
      });
    }, { rootMargin: '0px 0px -40px 0px' });
    rows.forEach(function (r) { io.observe(r); });
  } else {
    rows.forEach(function (r) { r.classList.add('in'); });
  }

  // Blog entries and post paragraphs reveal as they scroll into view
  var reveals = document.querySelectorAll('.entry.reveal, .post > *');
  if ('IntersectionObserver' in window && !reduce) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add(en.target.classList.contains('entry') ? 'is-in' : 'rv-in');
          ro.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px -60px 0px', threshold: 0.08 });
    reveals.forEach(function (r) { ro.observe(r); });
  } else {
    reveals.forEach(function (r) { r.classList.add(r.classList.contains('entry') ? 'is-in' : 'rv-in'); });
  }

  // Site-wide scroll reveal: sections, cards and rows unhide as they enter the viewport
  var srGroups = [
    ['.launch, .grid > .card, .rec-card, .prevnext a, .card.panel', 'sr--pop'],
    ['.eyebrow, .section-head, .skill-row, .entry.role, .entry.mentor, .entry.venture', 'sr--left'],
    ['.banner, .cta, .pager, .section > h2, .site-foot .wrap > *', '']
  ];
  if ('IntersectionObserver' in window && !reduce) {
    var so = new IntersectionObserver(function (entries) {
      var n = 0;
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.style.setProperty('--sr', n++);
        e.target.classList.add('sr-in');
        so.unobserve(e.target);
      });
    }, { rootMargin: '0px 0px -50px 0px', threshold: 0.05 });
    // Drop the reveal classes once done so hover transforms work again
    document.addEventListener('animationend', function (e) {
      var t = e.target;
      if (t.classList && t.classList.contains('sr-in')) {
        t.classList.remove('sr', 'sr--pop', 'sr--left', 'sr--text', 'sr-in');
        t.style.removeProperty('--sr');
      }
    });
    srGroups.forEach(function (g) {
      document.querySelectorAll(g[0]).forEach(function (el) {
        if (el.classList.contains('sr') || el.matches('.entry.reveal') || el.closest('.hero, .page-hero, .post, .sr')) return;
        el.classList.add('sr');
        if (g[1]) el.classList.add(g[1]);
        so.observe(el);
      });
    });

    // Text reveal: headings rise in word by word, body text fades up
    var skipText = '.sr-only, .hero, .post, .launch, nav, form, .site-head, .tagline, .entry.reveal, [hidden]';
    var main = document.querySelector('main') || document.body;
    main.querySelectorAll('h1, h2, h3, p, li, blockquote, .kicker').forEach(function (el) {
      if (el.closest(skipText) || el.closest('li') !== el && el.closest('li')) return;
      if (!el.textContent.trim()) return;
      var isHead = /^H[123]$/.test(el.tagName);
      var plain = Array.prototype.every.call(el.childNodes, function (c) { return c.nodeType === 3; });
      if (isHead && plain) {
        var words = el.textContent.trim().split(/\s+/);
        el.setAttribute('aria-label', el.textContent.trim());
        el.innerHTML = words.map(function (w, i) {
          return '<span class="srw" aria-hidden="true" style="--w:' + i + '">' + w.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>';
        }).join(' ');
        el.classList.add('srt-words');
      } else {
        el.classList.add('sr', 'sr--text');
      }
      so.observe(el);
    });

    // At the very bottom of the page, reveal anything still waiting (e.g. footer links)
    window.addEventListener('scroll', function () {
      if (window.innerHeight + window.scrollY < document.documentElement.scrollHeight - 4) return;
      document.querySelectorAll('.sr:not(.sr-in), .srt-words:not(.sr-in)').forEach(function (el) {
        var r = el.getBoundingClientRect();
        if (r.bottom > 0 && r.top < window.innerHeight) { el.classList.add('sr-in'); so.unobserve(el); }
      });
    }, { passive: true });
  }

  // Category filter on /products/ — each category has its own URL (/products/<category>/)
  var filters = document.querySelector('[data-filters]');
  if (filters) {
    var items = document.querySelectorAll('[data-cats]');
    var count = document.querySelector('[data-filter-count]');
    var heading = document.querySelector('[data-filter-title]');
    var applyFilter = function (f) {
      var link = filters.querySelector('a[data-filter="' + f + '"]') || filters.querySelector('a[data-filter="all"]');
      f = link.getAttribute('data-filter');
      filters.querySelectorAll('a[data-filter]').forEach(function (a) {
        if (a === link) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
      });
      var shown = 0;
      items.forEach(function (it) {
        var ok = f === 'all' || (' ' + it.getAttribute('data-cats') + ' ').indexOf(' ' + f + ' ') !== -1;
        it.hidden = !ok;
        if (ok) {
          var card = it.querySelector('.lcard');
          if (card) card.style.setProperty('--n', shown % 3);
          shown++;
        }
      });
      if (count) count.textContent = shown;
      var label = link.getAttribute('data-label');
      if (heading) heading.textContent = f === 'all' ? 'Products' : label + ' products';
      document.title = (f === 'all' ? 'Products' : label + ' products') + ' — Mal Gordon';
    };
    filters.addEventListener('click', function (e) {
      var a = e.target.closest('a[data-filter]');
      if (!a || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
      e.preventDefault();
      var f = a.getAttribute('data-filter');
      if (a.pathname !== location.pathname) history.pushState({ filter: f }, '', a.pathname);
      applyFilter(f);
      ga('product_filter', { category: f });
    });
    window.addEventListener('popstate', function () {
      var m = location.pathname.match(/^\/products\/([^\/]+)\/?$/);
      applyFilter(m ? m[1] : 'all');
    });
  }

  // Analytics
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a) return;
    if (a.classList.contains('launch')) {
      ga('project_card_click', { project_name: (a.querySelector('.launch__title') || a).textContent.trim() });
    } else if (a.closest('.lcard')) {
      ga('project_card_click', { project_name: a.closest('.lcard').querySelector('.lcard__title').textContent.trim() });
    } else if (a.hasAttribute('data-outbound')) {
      ga('outbound_project_click', { project_name: a.getAttribute('data-outbound'), destination_url: a.href });
    } else if (a.closest('.social-row')) {
      ga('social_click', { platform: a.textContent.trim().toLowerCase(), link_location: 'footer' });
    } else if (a.classList.contains('pill--malspace')) {
      ga('malspace_nav_click', { from_page: location.pathname });
    } else if (a.classList.contains('p30-badge')) {
      ga('p30_badge_click', {});
    }
  });

  // Launch OG images: reveal once loaded (and once scrolled into view)
  document.querySelectorAll('.og-frame').forEach(function (frame) {
    var img = frame.querySelector('img');
    if (!img) return;
    var show = function () {
      var go = function () { frame.classList.add('is-loaded'); };
      if (img.decode) img.decode().then(go, go); else go();
    };
    var ready = function () {
      img.loading = 'eager'; // clipped images don't trigger native lazy loading
      if (img.complete && img.naturalWidth) show();
      else { img.addEventListener('load', show, { once: true }); img.addEventListener('error', function () { frame.classList.add('is-loaded', 'is-error'); }, { once: true }); }
    };
    if (reduce || !('IntersectionObserver' in window)) return ready();
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { io.disconnect(); setTimeout(ready, 120); } });
    }, { threshold: 0.2 });
    io.observe(frame);
  });
})();
