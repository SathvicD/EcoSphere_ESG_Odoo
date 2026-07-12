document.addEventListener("DOMContentLoaded", function () {
  const carbonCtx = document.getElementById("carbonTrendChart");
  const deptCtx = document.getElementById("deptScoreChart");

  if (carbonCtx) {
    new Chart(carbonCtx, {
      type: "line",
      data: {
        labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        datasets: [
          {
            label: "CO₂ (tons)",
            data: [260, 240, 230, 215, 205, 192],
            fill: true,
            backgroundColor: "rgba(47, 155, 89, 0.18)",
            borderColor: "#2f9b59",
            tension: 0.35,
            pointRadius: 4,
            pointBackgroundColor: "#2f9b59",
          },
        ],
      },
      options: {
        responsive: true,
        plugins: {
          legend: { display: false },
        },
        scales: {
          x: {
            grid: { display: false },
            ticks: { color: "#6b7a8a" },
          },
          y: {
            grid: { color: "rgba(22, 36, 59, 0.08)" },
            ticks: { color: "#6b7a8a" },
          },
        },
      },
    });
  }

  if (deptCtx) {
    new Chart(deptCtx, {
      type: "doughnut",
      data: {
        labels: ["Manufacturing", "Engineering", "HR", "Sales"],
        datasets: [
          {
            data: [28, 24, 16, 32],
            backgroundColor: ["#2f9b59", "#2563eb", "#0ea5e9", "#f59e0b"],
            hoverOffset: 8,
          },
        ],
      },
      options: {
        responsive: true,
        plugins: {
          legend: {
            position: "bottom",
            labels: { color: "#6b7a8a" },
          },
        },
      },
    });
  }
});
