(function () {
  var b = document.body, btn = document.getElementById('modebtn');
  function setMode(admin) {
    b.classList.toggle('admin', admin);
    b.classList.toggle('run', !admin);
    btn.setAttribute('aria-pressed', admin ? 'true' : 'false');
    btn.textContent = admin ? '管理者表示中' : '管理者表示';
    document.querySelectorAll('.tag[data-run]').forEach(function (t) {
      t.textContent = admin ? t.getAttribute('data-adm') : t.getAttribute('data-run');
    });
    try { localStorage.setItem('manualMode', admin ? 'admin' : 'run'); } catch (e) {}
  }
  var saved = null;
  try { saved = localStorage.getItem('manualMode'); } catch (e) {}
  var params = new URLSearchParams(location.search);
  setMode(params.get('mode') === 'admin' || (saved === 'admin' && params.get('mode') !== 'run'));
  btn.addEventListener('click', function () { setMode(!b.classList.contains('admin')); });
  // 管理者向けの項目へ直接飛んできたら、管理者表示にする
  function reveal() {
    var id = decodeURIComponent(location.hash.slice(1));
    if (!id) return;
    var el = document.getElementById(id);
    if (el && el.closest('.adm') && !b.classList.contains('admin')) { setMode(true); el.scrollIntoView(); }
  }
  window.addEventListener('hashchange', reveal); reveal();
  // ホームの検索から来たとき
  var q = params.get('q'), box = document.getElementById('q');
  if (q && box) { box.value = q; box.dispatchEvent(new Event('input')); }
})();
