/* EcoSphere - App Shell JS (frontend only)
   Centralizes common UI behaviors across all dashboard pages:
   - mobile sidebar open/close
   - dark mode toggle with persistence
   - reveal-on-scroll helper hook (optional)
*/

(function () {
  function getEl(id) {
    return document.getElementById(id);
  }

  function initSidebar() {
    const sidebar = getEl('sidebar');
    const hamburger = getEl('hamburger');
    if (!sidebar || !hamburger) return;

    hamburger.addEventListener('click', () => {
      sidebar.classList.toggle('show');
    });

    // Close sidebar when clicking outside (mobile only)
    document.addEventListener('click', (e) => {
      const isMobile = window.innerWidth <= 767.98;
      if (!isMobile) return;
      if (!sidebar.classList.contains('show')) return;

      const clickInside = sidebar.contains(e.target) || hamburger.contains(e.target);
      if (!clickInside) sidebar.classList.remove('show');
    });
  }

  function initTheme() {
    const saved = localStorage.getItem('ecos_theme');
    if (saved === 'dark') {
      document.body.classList.remove('theme-light');
      document.body.classList.add('theme-dark');
    } else {
      // Default to light for safety
      document.body.classList.add('theme-light');
      document.body.classList.remove('theme-dark');
    }

    const themeToggle = getEl('themeToggle');
    if (!themeToggle) return;

    themeToggle.addEventListener('click', () => {
      const isDark = document.body.classList.toggle('theme-dark');
      document.body.classList.toggle('theme-light', !isDark);
      localStorage.setItem('ecos_theme', isDark ? 'dark' : 'light');

      // Update icon semantics (optional)
      const icon = themeToggle.querySelector('i');
      if (icon) {
        icon.classList.toggle('bi-moon-stars-fill', isDark);
        icon.classList.toggle('bi-sun-fill', !isDark);
      }
    });
  }

  function initReveal() {
    const revealEls = document.querySelectorAll('.reveal');
    if (!revealEls || revealEls.length === 0) return;

    const obs = new IntersectionObserver(
      (entries) => {
        for (const ent of entries) {
          if (ent.isIntersecting) {
            ent.target.classList.add('in');
            obs.unobserve(ent.target);
          }
        }
      },
      { threshold: 0.15 }
    );

    revealEls.forEach((el) => obs.observe(el));
  }

  function init() {
    initSidebar();
    initTheme();
    initReveal();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

