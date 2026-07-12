/* EcoSphere - Dashboard JS */

(function(){
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Animated counters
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
    const counters = document.querySelectorAll('.counter[data-count]');
    counters.forEach(el=>{
      const target = Number(el.getAttribute('data-count') || '0');
      animateCounter(el, target);
    });
  }

  // Charts
  function setupCarbonTrend(){
    const ctx = document.getElementById('carbonTrend');
    if(!ctx) return;

    const labels = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
    const data = [980, 960, 940, 920, 900, 885, 870, 860, 850, 840, 830, 820];

    new Chart(ctx, {
      type: 'line',
      data: {
        labels,
        datasets: [{
          label: 'tCO₂e',
          data,
          borderWidth: 3,
          borderColor: 'rgba(32, 201, 151, 1)',
          backgroundColor: 'rgba(32, 201, 151, .10)',
          fill: true,
          tension: 0.35,
          pointRadius: 4,
          pointHoverRadius: 6,
          pointBackgroundColor: 'rgba(25, 135, 84, 1)'
        }]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false },
          tooltip: { mode: 'index', intersect: false }
        },
        scales: {
          x: {
            grid: { display: false },
            ticks: { color: '#64748b', font: { size: 12, weight: '600' } }
          },
          y: {
            grid: { color: 'rgba(100,116,139,.18)' },
            ticks: {
              color: '#64748b',
              font: { size: 12, weight: '600' },
              callback: (v)=> v
            }
          }
        }
      }
    });
  }

  function setupDeptDoughnut(){
    const ctx = document.getElementById('deptDoughnut');
    if(!ctx) return;

    new Chart(ctx, {
      type: 'doughnut',
      data: {
        labels: ['Operations','People','Finance','IT','Sales'],
        datasets: [{
          data: [92, 88, 84, 79, 73],
          backgroundColor: [
            'rgba(25,135,84, .95)',
            'rgba(32,201,151, .95)',
            'rgba(13,110,253, .85)',
            'rgba(255,193,7, .85)',
            'rgba(220,53,69, .80)'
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
          tooltip:{
            callbacks:{
              label:(ctx)=> `${ctx.label}: ${ctx.parsed}`
            }
          }
        },
        cutout: '68%'
      }
    });
  }

  function init(){
    initCounters();
    setupCarbonTrend();
    setupDeptDoughnut();
  }

  if(document.readyState === 'loading'){
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();

