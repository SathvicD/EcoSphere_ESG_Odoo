/* EcoSphere - Reports JS */

(function(){
  function setupBar(){
    const el = document.getElementById('barChart');
    if(!el) return;

    new Chart(el, {
      type:'bar',
      data:{
        labels:['Operations','People','IT','Finance','Sales'],
        datasets:[{
          label:'ESG score',
          data:[88, 92, 79, 84, 76],
          backgroundColor:['rgba(25,135,84,.85)','rgba(32,201,151,.85)','rgba(13,110,253,.75)','rgba(255,193,7,.75)','rgba(220,53,69,.70)'],
          borderRadius: 10
        }]
      },
      options:{
        responsive:true,
        maintainAspectRatio:false,
        plugins:{ legend:{ display:false } },
        scales:{
          x:{ grid:{ display:false }, ticks:{ color:'#64748b', font:{ size:12, weight:'800' } } },
          y:{ grid:{ color:'rgba(100,116,139,.18)' }, ticks:{ color:'#64748b', font:{ size:12, weight:'800' }, callback:(v)=> v } }
        }
      }
    });
  }

  function setupPie(){
    const el = document.getElementById('pieChart');
    if(!el) return;

    new Chart(el, {
      type:'pie',
      data:{
        labels:['Environmental','Social','Governance','Gamification'],
        datasets:[{
          data:[42, 28, 22, 8],
          backgroundColor:['rgba(25,135,84,.90)','rgba(32,201,151,.85)','rgba(13,110,253,.78)','rgba(255,193,7,.85)']
        }]
      },
      options:{
        responsive:true,
        maintainAspectRatio:false,
        plugins:{
          legend:{ position:'bottom', labels:{ usePointStyle:true } }
        }
      }
    });
  }

  function setupLine(){
    const el = document.getElementById('lineChart');
    if(!el) return;

    const labels = ['W1','W2','W3','W4','W5','W6','W7','W8'];
    const values = [72, 74, 76, 75, 78, 80, 82, 84];

    new Chart(el, {
      type:'line',
      data:{
        labels,
        datasets:[{
          label:'ESG readiness',
          data: values,
          borderColor:'rgba(32,201,151,1)',
          backgroundColor:'rgba(32,201,151,.12)',
          borderWidth:3,
          fill:true,
          tension:0.35,
          pointRadius:4,
          pointHoverRadius:6
        }]
      },
      options:{
        responsive:true,
        maintainAspectRatio:false,
        plugins:{ legend:{ display:false } },
        scales:{
          x:{ grid:{ display:false }, ticks:{ color:'#64748b', font:{ size:12, weight:'800' } } },
          y:{ grid:{ color:'rgba(100,116,139,.18)' }, ticks:{ color:'#64748b', font:{ size:12, weight:'800' } } }
        }
      }
    });
  }

  function init(){
    setupBar();
    setupPie();
    setupLine();
  }

  if(document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();

