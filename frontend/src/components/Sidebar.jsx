import { NavLink } from "react-router-dom";

const links = [
  { to: "/dashboard", label: "Dashboard", icon: "bi-speedometer2" },
  { to: "/environment", label: "Environmental", icon: "bi-tree-fill" },
  { to: "/social", label: "Social", icon: "bi-people-fill" },
  { to: "/governance", label: "Governance", icon: "bi-shield-lock-fill" },
  { to: "/gamification", label: "Gamification", icon: "bi-trophy-fill" },
  { to: "/reports", label: "Reports", icon: "bi-file-earmark-bar-graph-fill" },
  { to: "/profile", label: "Profile", icon: "bi-person-circle" },
];

function Sidebar() {
  return (
    <aside className="sidebar bg-dark text-white d-flex flex-column">
      <div className="sidebar-brand px-4 py-4">
        <img src="/assets/images/logo.svg" alt="EcoSphere" className="logo" />
        <div>
          <h5 className="mb-0">EcoSphere</h5>
          <small className="text-secondary">ESG Management</small>
        </div>
      </div>
      <nav className="nav flex-column px-3">
        {links.map((item) => (
          <NavLink
            key={item.to}
            to={item.to}
            className={({ isActive }) =>
              `nav-link ${isActive ? "active" : "text-white-75"}`
            }
          >
            <i className={`bi ${item.icon} me-2`}></i>
            {item.label}
          </NavLink>
        ))}
        <button
          type="button"
          className="nav-link mt-auto text-danger btn btn-link text-start"
          onClick={() => {
            localStorage.removeItem("ecosphere-auth");
            window.location.href = "/";
          }}
        >
          <i className="bi bi-box-arrow-right me-2"></i>
          Logout
        </button>
      </nav>
    </aside>
  );
}

export default Sidebar;
