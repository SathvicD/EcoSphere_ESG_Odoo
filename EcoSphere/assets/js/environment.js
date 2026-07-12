document.addEventListener("DOMContentLoaded", function () {
  const monthlyCtx = document.getElementById("monthlyCarbonChart");
  const deptCtx = document.getElementById("deptEmissionsChart");

  if (monthlyCtx) {
    new Chart(monthlyCtx, {
      type: "line",
      data: {
        labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        datasets: [
          {
            label: "Emissions (kg)",
            data: [720, 680, 650, 620, 590, 640],
            fill: true,
            backgroundColor: "rgba(14, 165, 233, 0.16)",
            borderColor: "#0ea5e9",
            tension: 0.35,
            pointRadius: 4,
            pointBackgroundColor: "#0ea5e9",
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
        labels: ["Manufacturing", "Engineering", "HR"],
        datasets: [
          {
            data: [38, 42, 20],
            backgroundColor: ["#2f9b59", "#0ea5e9", "#f59e0b"],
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
