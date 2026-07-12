document.addEventListener("DOMContentLoaded", function () {
  const scoreCtx = document.getElementById("performanceScoreChart");
  const usageCtx = document.getElementById("reportUsageChart");

  if (scoreCtx) {
    new Chart(scoreCtx, {
      type: "line",
      data: {
        labels: ["Week 1", "Week 2", "Week 3", "Week 4"],
        datasets: [
          {
            label: "Score",
            data: [76, 79, 83, 86],
            borderColor: "#2563eb",
            backgroundColor: "rgba(37, 99, 235, 0.16)",
            tension: 0.35,
            fill: true,
            pointRadius: 4,
            pointBackgroundColor: "#2563eb",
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

  if (usageCtx) {
    new Chart(usageCtx, {
      type: "bar",
      data: {
        labels: ["ESG Scorecard", "Carbon Summary", "Audit Review"],
        datasets: [
          {
            label: "Views",
            data: [420, 312, 286],
            backgroundColor: "#7c3aed",
            borderRadius: 10,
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
            ticks: { color: "#6b7a8a" },
            grid: { display: false },
          },
          y: {
            ticks: { color: "#6b7a8a" },
            grid: { color: "rgba(22, 36, 59, 0.08)" },
          },
        },
      },
    });
  }
});
