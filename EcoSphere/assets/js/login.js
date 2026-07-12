document.addEventListener("DOMContentLoaded", function () {
  const loginForm = document.getElementById("loginForm");
  const registerForm = document.getElementById("registerForm");
  const signInBtn = document.getElementById("signInBtn");
  const registerBtn = document.getElementById("registerBtn");
  const signInPanel = document.getElementById("signInPanel");
  const registerPanel = document.getElementById("registerPanel");

  function switchPanel(panel) {
    if (panel === "signIn") {
      signInBtn.classList.add("active");
      registerBtn.classList.remove("active");
      signInPanel.classList.add("active");
      registerPanel.classList.remove("active");
    } else {
      registerBtn.classList.add("active");
      signInBtn.classList.remove("active");
      registerPanel.classList.add("active");
      signInPanel.classList.remove("active");
    }
  }

  if (signInBtn && registerBtn) {
    signInBtn.addEventListener("click", function () {
      switchPanel("signIn");
    });
    registerBtn.addEventListener("click", function () {
      switchPanel("register");
    });
  }

  if (loginForm) {
    loginForm.addEventListener("submit", function (event) {
      event.preventDefault();
      event.stopPropagation();

      if (!loginForm.checkValidity()) {
        loginForm.classList.add("was-validated");
        return;
      }

      const email = document.getElementById("loginEmail").value.trim();
      const password = document.getElementById("loginPassword").value;
      const validEmail = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

      if (!validEmail.test(email) || password.length < 6) {
        loginForm.classList.add("was-validated");
        return;
      }

      if (email === "admin@ecosphere.com" && password === "securePass") {
        window.location.href = "dashboard.html";
      } else {
        const feedback = document.createElement("div");
        feedback.className = "alert alert-danger mt-4";
        feedback.textContent = "Invalid credentials. Use admin@ecosphere.com / securePass for demo access.";
        const existing = loginForm.querySelector(".alert");
        if (existing) {
          existing.remove();
        }
        loginForm.appendChild(feedback);
      }
    });
  }

  if (registerForm) {
    registerForm.addEventListener("submit", function (event) {
      event.preventDefault();
      event.stopPropagation();

      if (!registerForm.checkValidity()) {
        registerForm.classList.add("was-validated");
        return;
      }

      alert("Registration submitted. Admin account setup is demo-only in this prototype.");
      registerForm.reset();
      registerForm.classList.remove("was-validated");
      switchPanel("signIn");
    });
  }
});
