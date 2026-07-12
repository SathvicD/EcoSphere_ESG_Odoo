(function(){
  // Profile page uses same selectors as dashboard (data-user-name, data-logout)
  // Keeping this file so you can expand later without touching auth.js.
  const API_BASE = (window.ECOS_API_BASE || '').replace(/\/+$/, '');

  const nameEls = document.querySelectorAll('[data-user-name]');
  if(!nameEls.length) return;

  fetch(`${API_BASE}/me`, { method: 'GET', credentials: 'include' })
    .then(r => (r.ok ? r.json() : Promise.reject(r)))
    .then(data => {
      if(!data || !data.ok) return;
      nameEls.forEach(el => { el.textContent = data.name || ''; });
    })
    .catch(() => {
      window.location.href = 'signin.html';
    });

  document.addEventListener('click', async (e) => {
    const target = e.target.closest('[data-logout]');
    if(!target) return;
    e.preventDefault();
    try { await fetch(`${API_BASE}/logout`, { method: 'POST', credentials: 'include' }); } catch(_) {}
    window.location.href = 'signin.html';
  });
})();

