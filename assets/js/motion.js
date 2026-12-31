/* FILE: motion.js - scroll-reveal animations and the scroll-progress line in the header.
   CSS for it is in assets/css/extras.css (.mv classes). Nothing here is required for the site to work. */
(function () {
  var d = document, reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* thin progress line under the header */
  var top = d.querySelector('.top');
  if (top && !reduce) {
    var tick = false;
    var upd = function () {
      var h = d.documentElement.scrollHeight - innerHeight;
      top.style.setProperty('--sp', h > 0 ? Math.min(1, scrollY / h).toFixed(3) : 0);
      tick = false;
    };
    addEventListener('scroll', function () {
      if (!tick) { tick = true; requestAnimationFrame(upd); }
    }, { passive: true });
    upd();
  }

  if (reduce || !('IntersectionObserver' in window)) return;

  /* what gets revealed (elements main.js already animates are skipped) */
  var groups = [
    ['.grid > .card', 'up', 70],
    ['.pills > li', 'up', 45],
    ['.split > .pic', 'left', 0],
    ['.split > .txt, .split > div', 'right', 0],
    ['.pd > div', 'up', 120],
    ['.spec tr', 'up', 35],
    ['.two > div', 'up', 120],
    ['.form .fg > label', 'up', 40],
    ['.gh', 'up', 0],
    ['.fgrid > div', 'up', 110],
    ['.sec > .wrap > h2, .sec > .wrap > .c, .narrow', 'up', 0]
  ];
  var seen = [];
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (x) {
      if (!x.isIntersecting) return;
      var el = x.target;
      io.unobserve(el);
      el.classList.add('in');
      /* once finished, drop the helper classes so hover effects work normally */
      setTimeout(function () {
        el.classList.remove('mv', 'in', 'mv-left', 'mv-right');
        el.style.removeProperty('--d');
      }, 1100 + (parseFloat(el.style.getPropertyValue('--d')) || 0));
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });

  groups.forEach(function (g) {
    var els = [].slice.call(d.querySelectorAll(g[0]));
    var n = 0;
    els.forEach(function (el) {
      if (seen.indexOf(el) > -1 || el.classList.contains('rv') || el.closest('.rv')) return;
      if (el.matches('.hero2, .phero') || el.closest('.hero2, .phero')) return;
      seen.push(el);
      el.classList.add('mv');
      if (g[1] === 'left') el.classList.add('mv-left');
      if (g[1] === 'right') el.classList.add('mv-right');
      el.style.setProperty('--d', (Math.min(n, 8) * g[2]) + 'ms');
      n++;
      io.observe(el);
    });
  });
})();
