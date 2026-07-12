document.addEventListener("DOMContentLoaded", function () {
  const form = document.querySelector(".table-card form");
  if (!form) {
    return;
  }

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    alert("Profile updates are demo-only. No information is saved.");
  });
});
