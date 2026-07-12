/* EcoSphere - Gamification JS */

(function(){
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function animateCounter(el, target, duration=1200){
    if(prefersReduced){ el.textContent = String(target); return; }
    const start = 0;
    const startTime = performance.now();
    function tick(now){
      const t = Math.min(1, (now - startTime) / duration);
      const eased = 1 - Math.pow(1 - t, 3);
      const val = Math.round(start + (target - start) * eased);
      el.textContent = String(val);
      if(t < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  function initCounters(){
    document.querySelectorAll('.counter[data-count]').forEach(el=>{
      const target = Number(el.getAttribute('data-count') || '0');
      animateCounter(el, target);
    });

    const xp = document.querySelector('.xp-counter[data-count]');
    if(xp){
      const target = Number(xp.getAttribute('data-count') || '0');
      animateCounter(xp, target, 1400);
    }
  }

  function init(){
    initCounters();
  }

  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

