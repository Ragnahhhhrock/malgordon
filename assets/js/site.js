(function () {
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function ga(name, params) {
    if (typeof gtag === 'function') gtag('event', name, params || {});
  }

  // Counters: count up from zero on page load, then bump
  document.querySelectorAll('[data-count]').forEach(function (el, i) {
    var target = parseInt(el.getAttribute('data-count'), 10) || 0;
    var pre = el.getAttribute('data-prefix') || '', suf = el.getAttribute('data-suffix') || '';
    var fmt = function (n) { return pre + n.toLocaleString('en-AU') + suf; };
    if (reduce) { el.textContent = fmt(target); return; }
    el.style.display = 'inline-block';
    el.textContent = fmt(0);
    var start = null, delay = 450 + i * 120, dur = 1300;
    function step(now) {
      if (start === null) start = now + delay;
      var p = Math.max(0, Math.min(1, (now - start) / dur));
      el.textContent = fmt(Math.round(target * (1 - Math.pow(1 - p, 3))));
      if (p < 1) requestAnimationFrame(step);
      else el.classList.add('bump');
    }
    requestAnimationFrame(step);
  });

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

  // Category filter on /products/
  var filters = document.querySelector('[data-filters]');
  if (filters) {
    var items = document.querySelectorAll('[data-cats]');
    var count = document.querySelector('[data-filter-count]');
    filters.addEventListener('click', function (e) {
      var btn = e.target.closest('button[data-filter]');
      if (!btn) return;
      var f = btn.getAttribute('data-filter');
      filters.querySelectorAll('button').forEach(function (b) { b.setAttribute('aria-pressed', b === btn ? 'true' : 'false'); });
      var shown = 0;
      items.forEach(function (it) {
        var ok = f === 'all' || (' ' + it.getAttribute('data-cats') + ' ').indexOf(' ' + f + ' ') !== -1;
        it.hidden = !ok;
        if (ok) shown++;
      });
      if (count) count.textContent = shown;
      ga('product_filter', { category: f });
    });
  }

  // Analytics
  document.addEventListener('click', function (e) {
    var a = e.target.closest('a');
    if (!a) return;
    if (a.classList.contains('launch')) {
      ga('project_card_click', { project_name: (a.querySelector('.launch__title') || a).textContent.trim() });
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
})();
