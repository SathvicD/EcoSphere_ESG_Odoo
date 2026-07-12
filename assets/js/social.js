/* EcoSphere - Social JS */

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

  function setupCsrPie(){
    const el = document.getElementById('csrPie');
    if(!el) return;

    new Chart(el, {
      type: 'pie',
      data: {
        labels: ['Education','Health','Environment','Community'],
        datasets: [{
          data: [34, 28, 22, 16],
          backgroundColor: [
            'rgba(13,110,253,.88)',
            'rgba(32,201,151,.88)',
            'rgba(25,135,84,.88)',
            'rgba(255,193,7,.85)'
          ],
          borderWidth: 0
        }]
      },
      options: {
        responsive:true,
        maintainAspectRatio:false,
        plugins:{
          legend:{ position:'bottom', labels:{ usePointStyle:true } },
          tooltip:{ callbacks:{ label:(ctx)=> `${ctx.label}: ${ctx.parsed}%` } }
        }
      }
    });
  }

  function setupGenderBar(){
    const el = document.getElementById('genderBar');
    if(!el) return;

    const labels = ['Leadership','Mid-level'];
    const male = [46, 52];
    const female = [54, 48];

    new Chart(el, {
      type: 'bar',
      data: {
        labels,
        datasets: [
          { label:'Female', data:female, backgroundColor:'rgba(32,201,151,.85)', borderRadius: 10 },
          { label:'Male', data:male, backgroundColor:'rgba(13,110,253,.75)', borderRadius: 10 }
        ]
      },
      options: {
        responsive:true,
        maintainAspectRatio:false,
        plugins:{
          legend:{ position:'bottom', labels:{ usePointStyle:true } }
        },
        scales:{
          x:{ grid:{ display:false }, ticks:{ color:'#64748b', font:{ size:12, weight:'700' } } },
          y:{ grid:{ color:'rgba(100,116,139,.18)' }, ticks:{ color:'#64748b', font:{ size:12, weight:'700' }, callback:(v)=> v+'%' } }
        }
      }
    });
  }

  function init(){
    initCounters();
    setupCsrPie();
    setupGenderBar();
  }

  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

