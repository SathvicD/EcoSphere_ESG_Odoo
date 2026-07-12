import { useState } from "react";
import { useNavigate } from "react-router-dom";

const validUser = {
  email: "admin@ecosphere.com",
  password: "securePass",
};

function LoginPage() {
  const [activePanel, setActivePanel] = useState("signIn");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleSignIn = (event) => {
    event.preventDefault();
    const email = event.target.loginEmail.value.trim();
    const password = event.target.loginPassword.value;

    if (email === validUser.email && password === validUser.password) {
      localStorage.setItem("ecosphere-auth", "true");
      navigate("/dashboard");
      return;
    }

    setError("Invalid credentials. Use admin@ecosphere.com / securePass for demo access.");
  };

  const handleRegister = (event) => {
    event.preventDefault();
    setError("");
    alert("Registration submitted. Admin account setup is demo-only in this prototype.");
    setActivePanel("signIn");
  };

  return (
    <main className="login-page d-flex align-items-center min-vh-100">
      <div className="container-fluid px-0">
        <div className="row gx-0">
          <section className="col-xl-6 col-lg-6 left-panel d-flex flex-column justify-content-center text-white p-5">
            <div className="brand-logo mb-4">
              <img src="/assets/images/logo.svg" alt="EcoSphere Logo" />
            </div>
            <h1 className="display-5 fw-bold">EcoSphere</h1>
            <p className="lead text-white-75 mb-4">
              Enterprise ESG Management Platform for modern sustainability, compliance, and workforce engagement.
            </p>
            <ul className="feature-list list-unstyled">
              <li>
                <i className="bi bi-check-circle-fill"></i> Carbon tracking with audit-grade reporting
              </li>
              <li>
                <i className="bi bi-check-circle-fill"></i> Employee CSR activity management
              </li>
              <li>
                <i className="bi bi-check-circle-fill"></i> Governance compliance and badge gamification
              </li>
            </ul>
            <div className="illustration mt-auto">
              <img src="/assets/images/avatar.svg" alt="ESG illustration" className="img-fluid" />
            </div>
          </section>

          <section className="col-xl-6 col-lg-6 right-panel d-flex align-items-center justify-content-center p-5">
            <div className="login-card p-5 shadow-lg rounded-4 glass-card">
              <div className="auth-toggle mb-4">
                <button
                  type="button"
                  className={`btn btn-sm btn-outline-light ${activePanel === "signIn" ? "active" : ""}`}
                  onClick={() => setActivePanel("signIn")}
                >
                  Sign In
                </button>
                <button
                  type="button"
                  className={`btn btn-sm btn-outline-light ${activePanel === "register" ? "active" : ""}`}
                  onClick={() => setActivePanel("register")}
                >
                  Register
                </button>
              </div>

              {activePanel === "signIn" ? (
                <div className="auth-panel active">
                  <h2 className="fw-bold mb-3">Welcome Back</h2>
                  <p className="text-muted mb-4">Sign in to access your EcoSphere ESG dashboard.</p>
                  <form onSubmit={handleSignIn} className="needs-validation" noValidate>
                    <div className="mb-3 form-floating">
                      <input type="email" className="form-control" id="loginEmail" placeholder="name@example.com" required />
                      <label htmlFor="loginEmail">Email address</label>
                    </div>
                    <div className="mb-3 form-floating">
                      <input type="password" className="form-control" id="loginPassword" placeholder="Password" required minLength={6} />
                      <label htmlFor="loginPassword">Password</label>
                    </div>
                    <div className="d-flex justify-content-between align-items-center mb-4">
                      <div className="form-check">
                        <input className="form-check-input" type="checkbox" value="" id="rememberMe" />
                        <label className="form-check-label text-muted" htmlFor="rememberMe">
                          Remember me
                        </label>
                      </div>
                      <a href="#" className="text-success text-decoration-none">
                        Forgot Password?
                      </a>
                    </div>
                    <button type="submit" className="btn btn-success btn-lg w-100">
                      Login
                    </button>
                    {error && <div className="alert alert-danger mt-4">{error}</div>}
                    <p className="mt-4 text-center text-muted">
                      Use <strong>admin@ecosphere.com</strong> / <strong>securePass</strong> to test.
                    </p>
                  </form>
                </div>
              ) : (
                <div className="auth-panel active">
                  <h2 className="fw-bold mb-3">Join EcoSphere</h2>
                  <p className="text-muted mb-4">Register as an admin to manage your company ESG program.</p>
                  <form onSubmit={handleRegister} className="needs-validation" noValidate>
                    <div className="mb-3 form-floating">
                      <input type="text" className="form-control" id="registerName" placeholder="Full Name" required />
                      <label htmlFor="registerName">Full Name</label>
                    </div>
                    <div className="mb-3 form-floating">
                      <input type="email" className="form-control" id="registerEmail" placeholder="admin@example.com" required />
                      <label htmlFor="registerEmail">Company Email</label>
                    </div>
                    <div className="mb-3 form-floating">
                      <input type="password" className="form-control" id="registerPassword" placeholder="Password" required minLength={6} />
                      <label htmlFor="registerPassword">Password</label>
                    </div>
                    <div className="mb-3 form-floating">
                      <input type="text" className="form-control" id="companyName" placeholder="Company" required />
                      <label htmlFor="companyName">Company Name</label>
                    </div>
                    <button type="submit" className="btn btn-success btn-lg w-100">
                      Register
                    </button>
                    <p className="mt-4 text-center text-muted">Already admin? Switch back to sign in.</p>
                  </form>
                </div>
              )}
            </div>
          </section>
        </div>
      </div>
    </main>
  );
}

export default LoginPage;
