{
  const u = document.body.dataset.unit;
  const key = k => 'chk:' + u + ':' + k;
  const get = k => { try { return localStorage.getItem(k); } catch (e) { return null; } };
  const set = (k, v) => { try { v ? localStorage.setItem(k, '1') : localStorage.removeItem(k); } catch (e) {} };
  const gated = document.body.dataset.gate === 'lp';
  const lps = gated ? [...document.querySelectorAll('a.ext')] : [];
  const allSeen = () => lps.every(a => get('lp:' + a.href));
  for (const a of lps) {
    const box = document.createElement('input');
    box.type = 'checkbox'; box.disabled = true; box.className = 'lpbox';
    box.setAttribute('aria-label', 'このLPを開いた');
    box.checked = !!get('lp:' + a.href);
    a.before(box);
    a.addEventListener('click', () => { set('lp:' + a.href, 1); box.checked = true; refresh(); });
  }
  const btns = [...document.querySelectorAll('.cks button')];
  function refresh() {
    if (!gated) return;
    const ok = allSeen();
    const a = btns.find(b => b.dataset.k === 'a');
    if (a) { a.disabled = !ok; }
    const m = document.getElementById('gatemsg');
    if (m) m.textContent = ok ? 'LPを全部開きました。「教えた」を押せます。' : `上の1-1-4のLPを全部開くと「教えた」を押せるようになります（${lps.filter(x => get('lp:' + x.href)).length}／${lps.length}件）。`;
  }
  for (const b of btns) {
    if (get(key(b.dataset.k))) b.classList.add('on');
    b.setAttribute('aria-pressed', b.classList.contains('on'));
    b.addEventListener('click', () => {
      if (b.disabled) return;
      const on = b.classList.toggle('on');
      b.setAttribute('aria-pressed', on);
      set(key(b.dataset.k), on);
    });
  }
  refresh();
}
{
  for (const b of document.querySelectorAll('.copy')) {
    b.addEventListener('click', async () => {
      const t = b.closest('.script').querySelector('.st').innerText;
      try { await navigator.clipboard.writeText(t); b.textContent = 'コピーしました'; }
      catch (e) { b.textContent = 'コピーできません'; }
      setTimeout(() => { b.textContent = 'コピー'; }, 1600);
    });
  }
}
