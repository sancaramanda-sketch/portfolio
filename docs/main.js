(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // aparecer ao rolar
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -6% 0px' });
    els.forEach(function (el) { io.observe(el); });
  } else { els.forEach(function (el) { el.classList.add('in'); }); }

  // palavras que trocam na capa
  var rot = document.querySelector('.rot');
  if (rot) {
    var words = rot.children, k = 0;
    words[0].classList.add('cur');
    if (!reduce && words.length > 1) setInterval(function () {
      var cur = words[k]; k = (k + 1) % words.length; var nx = words[k];
      cur.classList.remove('cur'); cur.classList.add('out');
      nx.classList.remove('out'); nx.classList.add('cur');
      setTimeout(function () { cur.classList.remove('out'); }, 650);
    }, 2200);
  }

  // nome: cada letra pula e ganha cor ao passar o mouse, e uma "ola" de tempos em tempos
  var name = document.querySelector('[data-name]');
  if (!name || reduce) return;
  var colors = ['#FF5FA2', '#FFC83D', '#00B86B', '#3BA4F5', '#FF6A3D'];
  var chars = Array.prototype.slice.call(name.querySelectorAll('.ch:not(.period)'));
  function hop(ch, color, keep) {
    ch.classList.remove('hop'); void ch.offsetWidth; ch.classList.add('hop');
    ch.style.setProperty('--c', color); ch.classList.add('on');
    clearTimeout(ch._t);
    ch._t = setTimeout(function () { ch.classList.remove('on'); }, keep);
  }
  chars.forEach(function (ch, i) {
    ch.addEventListener('animationend', function (ev) { if (ev.animationName === 'rise') ch.classList.add('ready'); if (ev.animationName === 'hop') ch.classList.remove('hop'); });
    ch.addEventListener('mouseenter', function () { if (ch.classList.contains('ready')) hop(ch, colors[Math.floor(Math.random() * colors.length)], 1400); });
  });
  function wave() {
    chars.forEach(function (ch, i) { setTimeout(function () { if (ch.classList.contains('ready')) hop(ch, colors[i % colors.length], 700); }, i * 70); });
  }
  setTimeout(wave, 2200);
  setInterval(wave, 7000);
})();
