import { Routes, Route, Navigate, useLocation } from "react-router-dom";
import LoginPage from "./pages/LoginPage";
import DashboardPage from "./pages/DashboardPage";
import EnvironmentPage from "./pages/EnvironmentPage";
import SocialPage from "./pages/SocialPage";
import GovernancePage from "./pages/GovernancePage";
import GamificationPage from "./pages/GamificationPage";
import ReportsPage from "./pages/ReportsPage";
import ProfilePage from "./pages/ProfilePage";
import Sidebar from "./components/Sidebar";
import Topbar from "./components/Topbar";

function requireAuth() {
  return localStorage.getItem("ecosphere-auth") === "true";
}

function ProtectedRoute({ children }) {
  const location = useLocation();
  return requireAuth() ? children : <Navigate to="/" state={{ from: location }} replace />;
}

function App() {
  const isAuthenticated = requireAuth();

  return (
    <div className="app-shell d-flex">
      {isAuthenticated && <Sidebar />}
      <div className="main-content flex-grow-1">
        {isAuthenticated && <Topbar />}
        <Routes>
          <Route path="/" element={<LoginPage />} />
          <Route
            path="/dashboard"
            element={
              <ProtectedRoute>
                <DashboardPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/environment"
            element={
              <ProtectedRoute>
                <EnvironmentPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/social"
            element={
              <ProtectedRoute>
                <SocialPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/governance"
            element={
              <ProtectedRoute>
                <GovernancePage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/gamification"
            element={
              <ProtectedRoute>
                <GamificationPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/reports"
            element={
              <ProtectedRoute>
                <ReportsPage />
              </ProtectedRoute>
            }
          />
          <Route
            path="/profile"
            element={
              <ProtectedRoute>
                <ProfilePage />
              </ProtectedRoute>
            }
          />
          <Route path="*" element={<Navigate to={isAuthenticated ? "/dashboard" : "/"} replace />} />
        </Routes>
      </div>
    </div>
  );
}

export default App;
