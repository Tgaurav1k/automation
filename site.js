const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
const calm = matchMedia('(prefers-reduced-motion:reduce)').matches, phone = matchMedia('(max-width:900px),(max-height:560px)');
const part = (p, a = 0, b = 1) => Math.min(1, Math.max(0, (p - a) / (b - a)));
const mix = (a, b, t) => a + (b - a) * t, glide = t => t * t * (3 - 2 * t);

// scroll scenes: each reads a 0..1 progress, eases towards it and draws itself
const scenes = [];
let frame = 0;
const wake = () => frame ||= requestAnimationFrame(() => {
  frame = 0;
  const goals = scenes.map(s => s.read());
  let moving = false;
  scenes.forEach((s, i) => {
    s.now = calm || Math.abs(goals[i] - s.now) < .0005 ? goals[i] : mix(s.now, goals[i], .16);
    moving ||= s.now !== goals[i];
    s.draw(s.now);
  });
  if (moving) wake();
});
const scene = (read, draw) => { scenes.push({ read, draw, now: read() }); draw(scenes.at(-1).now); };
const through = el => () => part(-el.getBoundingClientRect().top / Math.max(1, el.offsetHeight - innerHeight));
addEventListener('scroll', wake, { passive: true });
addEventListener('resize', wake);

// hero: a line is written, then its card drops on the pile
const live = $('.live');
if (live) {
  const lines = $$('.lines li', live), cards = $$('.pile>*', live), n = lines.length, stop = $('.stop');
  let at = 3, seen = true, paused = calm;
  const show = () => [lines, cards].forEach(set => set.forEach((el, k) => el.dataset.age = (at - k + n) % n));
  show();
  new IntersectionObserver(([e]) => seen = e.isIntersecting).observe(live);
  setInterval(() => { if (seen && !paused && !document.hidden) { at = (at + 1) % n; show(); } }, 2600);
  stop.hidden = calm;
  stop.onclick = () => { paused = !paused; stop.textContent = paused ? 'Play' : 'Pause'; document.documentElement.classList.toggle('paused', paused); };
}

// loose messages fly into one card while the green turns to cream
const gather = $('.gather');
if (gather && !calm) {
  const stage = $('.stage', gather), card = $('.inbox', gather), notes = $$('.inbox li', gather);
  const wide = [[.09, .2], [.62, .17], [.03, .42], [.75, .4], [.15, .74], [.6, .78]];
  const slim = [[.05, .15], [.26, .25], [.06, .35], [.24, .66], [.05, .76], [.3, .86]];
  // pin the scene only where the finished card fits on the screen; otherwise it stays a plain section
  let width;
  const fit = () => {
    if (width === innerWidth) return;   // phones fire resize when the address bar hides
    width = innerWidth;
    gather.classList.add('on');
    const need = phone.matches ? card.offsetHeight + $('.tell', gather).offsetHeight + 116 : card.offsetHeight + 112;
    if (need <= innerHeight) return;
    gather.classList.remove('on');
    stage.removeAttribute('style');
    notes.forEach(li => { li.style.transform = ''; li.classList.remove('loose'); });
  };
  fit();
  addEventListener('resize', fit);
  scene(through(gather), p => {
    if (!gather.classList.contains('on')) return;
    const spots = phone.matches ? slim : wide, W = stage.offsetWidth, H = stage.offsetHeight, set = (k, v) => stage.style.setProperty(k, v);
    set('--turn', part(p, .4, .6)); set('--shell', part(p, .28, .48)); set('--ask', 1 - part(p, .1, .28)); set('--tell', part(p, .62, .76));
    set('--round', 1 - part(p, 0, .1));
    notes.forEach((li, i) => {
      const t = glide(part(p, .1 + i * .04, .42 + i * .04)), x = card.offsetLeft + li.offsetLeft, y = card.offsetTop + li.offsetTop;
      li.style.transform = `translate(${mix(spots[i][0] * W - x, 0, t)}px,${mix(spots[i][1] * H - y, 0, t)}px) rotate(${Math.sin(t * Math.PI) * (i % 2 ? 5 : -5)}deg) scale(${mix(phone.matches ? 1 : 1.3, 1, t)})`;
      li.style.setProperty('--drift', 1 - t);
      li.classList.toggle('loose', t < .75);
      li.classList.toggle('done', t > .97);
    });
  });
}

// product walkthrough: scroll position picks the product on show
const feat = $('.feat');
if (feat) {
  const steps = $$('.step', feat), tabs = $$('.feat-nav button', feat);
  scene(through(feat), p => {
    if (phone.matches) return;
    const on = feat.getBoundingClientRect().top <= 2, i = on ? Math.min(steps.length - 1, Math.floor(p * steps.length)) : -1;
    feat.classList.toggle('live-now', on);
    feat.style.setProperty('--p', p);
    steps.forEach((s, k) => { s.classList.toggle('on', k === i); s.classList.toggle('past', k < i); });
    tabs.forEach((t, k) => t.classList.toggle('on', k === i));
  });
  tabs.forEach((t, k) => t.onclick = () => scrollTo({ top: feat.offsetTop + (k + .5) / steps.length * (feat.offsetHeight - innerHeight) }));
}

// project folders swing flat as they reach the stack
if (!calm) $$('.folder').forEach((f, i) => scene(
  () => part(f.getBoundingClientRect().top, 160, innerHeight),
  p => f.firstElementChild.style.transform = `translateY(${p * 60}px) rotate(${p * (i % 2 ? -5 : 5)}deg)`));

// the line through the project steps
$$('.process').forEach(el => scene(
  () => part(innerHeight * .85 - el.getBoundingClientRect().top, 0, innerHeight * .5),
  p => { el.style.setProperty('--p', p); [...el.children].forEach((li, i) => li.classList.toggle('on', p > i / 5 + .02)); }));

// things below the fold arrive once
if (!calm) {
  const seen = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); } }), { rootMargin: '0px 0px -10%' });
  const arrive = (sel, cls) => $$(sel).forEach(el => {
    if (el.getBoundingClientRect().top < innerHeight || el.closest('.gather')) return;
    el.style.setProperty('--i', [...el.parentElement.children].indexOf(el) % 4);
    el.classList.add(cls); seen.observe(el);
  });
  arrive('h2', 'wipe');
  arrive('.rows>*,.names a,.reviews figure,.plans>div,.faq details,main .lead,main section>.wrap>.actions' + (phone.matches ? ',.step .win,.step>div:last-child' : ''), 'rise');
}

// enquiry form: writes the email for the visitor, who sends it from their own mail app
// ponytail: mailto needs no backend; swap for a form endpoint when enquiries must be stored
const form = $('form');
if (form) {
  const want = new URLSearchParams(location.search).get('for');
  const opt = want && $$('option', form).find(o => o.dataset.id === want);
  if (opt) opt.selected = true;
  form.onsubmit = e => {
    e.preventDefault();
    const body = [...new FormData(form)].map(([k, v]) => `${k}: ${v}`).join('\n');
    location.href = `${form.getAttribute('action')}?subject=${encodeURIComponent('Consultation request')}&body=${encodeURIComponent(body)}`;
    $('.sent', form).hidden = false;
  };
}
