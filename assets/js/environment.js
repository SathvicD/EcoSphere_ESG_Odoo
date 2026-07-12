/* EcoSphere - Environment JS */

(function(){
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function animateCounter(el, target, duration=1100){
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
  }

  function setupMonthlyBar(){
    const el = document.getElementById('monthlyBar');
    if(!el) return;

    const labels = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
    const values = [98, 96, 94, 92, 90, 88, 86, 85, 83, 82, 80, 79];

    new Chart(el, {
      type: 'bar',
      data: {
        labels,
        datasets: [{
          label: 'tCO₂e (normalized)',
          data: values,
          borderRadius: 10,
          backgroundColor: values.map((_, i)=> i % 3 === 0 ? 'rgba(25,135,84,.85)' : 'rgba(32,201,151,.72)')
        }]
      },
      options: {
        responsive:true,
        maintainAspectRatio:false,
        plugins:{
          legend:{ display:false },
          tooltip:{ callbacks:{ label: (ctx)=> ` ${ctx.parsed.y} tCO₂e` } }
        },
        scales:{
          x:{ grid:{ display:false }, ticks:{ color:'#64748b', font:{ size:12, weight:'700' } } },
          y:{ grid:{ color:'rgba(100,116,139,.18)' }, ticks:{ color:'#64748b', font:{ size:12, weight:'700' } } }
        }
      }
    });
  }

  function setupDeptDoughnut(){
    const el = document.getElementById('deptDoughnut');
    if(!el) return;

    new Chart(el, {
      type: 'doughnut',
      data: {
        labels: ['Operations','IT','Sales','Finance','People'],
        datasets: [{
          data: [34, 18, 16, 14, 18],
          backgroundColor: [
            'rgba(25,135,84,.95)',
            'rgba(32,201,151,.95)',
            'rgba(13,110,253,.80)',
            'rgba(255,193,7,.80)',
            'rgba(25,135,84,.35)'
          ],
          borderColor: 'rgba(255,255,255,.35)',
          borderWidth: 2
        }]
      },
      options: {
        responsive:true,
        maintainAspectRatio:false,
        plugins:{
          legend:{ display:false },
          tooltip:{ callbacks:{ label: (ctx)=> `${ctx.label}: ${ctx.parsed}%` } }
        },
        cutout: '65%'
      }
    });
  }

  function init(){
    initCounters();
    setupMonthlyBar();
    setupDeptDoughnut();
  }

  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

