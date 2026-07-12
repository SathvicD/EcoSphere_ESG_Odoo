document.addEventListener("DOMContentLoaded", function () {
  const csrCtx = document.getElementById("csrParticipationChart");
  const genderCtx = document.getElementById("genderDiversityChart");

  if (csrCtx) {
    new Chart(csrCtx, {
      type: "bar",
      data: {
        labels: ["Environment", "Education", "Health", "Community"],
        datasets: [
          {
            label: "Participation",
            data: [82, 74, 69, 57],
            backgroundColor: "#2f9b59",
            borderRadius: 12,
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

  if (genderCtx) {
    new Chart(genderCtx, {
      type: "doughnut",
      data: {
        labels: ["Female", "Male", "Non-binary"],
        datasets: [
          {
            data: [45, 50, 5],
            backgroundColor: ["#2563eb", "#0ea5e9", "#a855f7"],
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
