// the Monkey Vine Rush 2 trailer card: plays silently once it is in view; the button restarts it with sound; tap for pause and full screen
(() => { for (const c of document.querySelectorAll('.tr2')) {
  const v = c.querySelector('video'), snd = c.querySelector('.tr2-snd'), pp = c.querySelector('.tr2-pp'), fs = c.querySelector('.tr2-fs'), all = JSON.parse(c.dataset.t);
  const L = [document.documentElement.lang, ...(c.dataset.auto ? navigator.languages || [] : [])].filter(Boolean), find = l => all[l] || (/^zh-(tw|hk|mo|hant)/i.test(l) ? all['zh-TW'] : all[l.slice(0, 2)]);
  const T = (c.dataset.auto ? L.slice(1).map(find).find(Boolean) : find(L[0] || 'en')) || all.en;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches; let seen = false, byHand = still, t = 0;
  const label = () => { snd.querySelector('span').textContent = v.muted ? T[0] : T[1]; pp.classList.toggle('paused', v.paused); pp.setAttribute('aria-label', v.paused ? T[3] : T[2]); };
  const load = () => { if (!v.getAttribute('src')) { v.src = v.dataset.src; } }, kick = () => { if (seen && !byHand && v.paused && !v.controls && !document.hidden) { load(); v.play().catch(() => {}); } };
  fs.setAttribute('aria-label', T[4]); v.setAttribute('aria-label', 'Monkey Vine Rush 2'); v.muted = true; label();
  if ('IntersectionObserver' in window) new IntersectionObserver(es => es.forEach(e => { seen = e.isIntersecting; if (seen) kick(); else if (v.muted && !v.paused) v.pause(); }), { threshold: .2 }).observe(c); else { seen = true; kick(); }
  document.addEventListener('visibilitychange', kick); v.addEventListener('canplay', kick); for (const ev of ['touchstart', 'pointerdown', 'scroll']) addEventListener(ev, kick, { passive: true, once: true });
  const show = () => { c.classList.add('ctl'); clearTimeout(t); if (!v.paused) t = setTimeout(() => c.classList.remove('ctl'), 3000); };
  v.addEventListener('click', () => { if (c.classList.contains('ctl') && !v.paused) c.classList.remove('ctl'); else show(); });
  snd.addEventListener('click', () => { load(); const on = v.muted; v.muted = !on; if (on) { byHand = false; v.currentTime = 0; v.play().catch(() => {}); for (const o of document.querySelectorAll('video')) if (o !== v) o.muted = true; } label(); });
  pp.addEventListener('click', () => { load(); byHand = !v.paused; v.paused ? v.play().catch(() => {}) : v.pause(); show(); });
  fs.addEventListener('click', () => { load(); v.muted = false; v.currentTime = 0; v.controls = true; const page = document.fullscreenEnabled || document.webkitFullscreenEnabled;
    try { if (!page && v.webkitEnterFullscreen) v.webkitEnterFullscreen(); else if (v.requestFullscreen) v.requestFullscreen().catch(() => {}); else if (v.webkitRequestFullscreen) v.webkitRequestFullscreen(); } catch (e) {} v.play().catch(() => {}); label(); });
  const back = () => { if (!v.controls) return; v.controls = false; v.muted = true; byHand = false; label(); v.play().catch(() => {}); c.classList.remove('ctl'); };
  document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement) back(); }); document.addEventListener('webkitfullscreenchange', () => { if (!document.webkitFullscreenElement) back(); }); v.addEventListener('webkitendfullscreen', back);
  for (const e of ['play', 'pause', 'volumechange']) v.addEventListener(e, label);
} })();
