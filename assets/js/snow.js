// Seasonal snowfall. Loaded by the Christmas block in header() (scripts/build_site.py) only while the season is on.
(function () {
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  var c = document.createElement('canvas');
  var ctx = c.getContext && c.getContext('2d');
  if (!ctx) return;
  c.className = 'snow';
  c.setAttribute('aria-hidden', 'true');
  document.body.appendChild(c);

  var W, H, flakes = [], last = 0;

  function flake(anywhere) {
    var depth = Math.random();
    return {
      x: Math.random() * W,
      y: anywhere ? Math.random() * H : -12,
      r: 1.6 + depth * 3.2,
      vy: 28 + depth * 52,            // px per second; larger flakes fall faster
      sway: 8 + Math.random() * 18,
      phase: Math.random() * 6.283,
      speed: 0.4 + Math.random() * 0.8,
      a: 0.55 + depth * 0.4
    };
  }

  function size() {
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var w = document.documentElement.clientWidth, h = window.innerHeight;
    if (w === W && h === H) return;
    W = w; H = h;
    c.width = W * dpr; c.height = H * dpr;
    c.style.width = W + 'px'; c.style.height = H + 'px';
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var n = Math.max(35, Math.min(110, Math.round(W * H / 11000)));
    while (flakes.length < n) flakes.push(flake(true));
    flakes.length = n;
  }

  function frame(t) {
    var dt = Math.min((t - last) / 1000, 0.05);
    last = t;
    ctx.clearRect(0, 0, W, H);
    ctx.fillStyle = '#FFFFFF';
    ctx.strokeStyle = '#7FA6E8';      // blue edge keeps white flakes visible on the pale page
    ctx.lineWidth = 1;
    for (var i = 0; i < flakes.length; i++) {
      var f = flakes[i];
      f.y += f.vy * dt;
      f.phase += f.speed * dt;
      if (f.y > H + 12 || f.x > W + 30) f = flakes[i] = flake(false);
      ctx.globalAlpha = f.a;
      ctx.beginPath();
      ctx.arc(f.x + Math.sin(f.phase) * f.sway, f.y, f.r, 0, 6.283);
      ctx.fill();
      ctx.stroke();
    }
    requestAnimationFrame(frame);
  }

  size();
  window.addEventListener('resize', size);
  requestAnimationFrame(frame);
})();
