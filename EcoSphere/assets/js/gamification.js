document.addEventListener("DOMContentLoaded", function () {
  const pointsCtx = document.getElementById("teamPointsChart");
  const progressCtx = document.getElementById("challengeProgressChart");

  if (pointsCtx) {
    new Chart(pointsCtx, {
      type: "bar",
      data: {
        labels: ["Engineering", "Manufacturing", "HR", "Sales"],
        datasets: [
          {
            label: "Points",
            data: [4820, 3910, 2680, 3375],
            backgroundColor: ["#2f9b59", "#0ea5e9", "#f59e0b", "#7c3aed"],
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

  if (progressCtx) {
    new Chart(progressCtx, {
      type: "doughnut",
      data: {
        labels: ["Completed", "In-progress", "Not started"],
        datasets: [
          {
            data: [58, 30, 12],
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
