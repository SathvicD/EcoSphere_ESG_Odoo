function Topbar() {
  return (
    <header className="topbar d-flex align-items-center justify-content-between px-4 py-3 border-bottom shadow-sm">
      <div className="topbar-left d-flex align-items-center gap-3">
        <div className="search-box input-group shadow-sm">
          <span className="input-group-text border-0">
            <i className="bi bi-search"></i>
          </span>
          <input
            className="form-control border-0"
            type="search"
            placeholder="Search projects, reports, teams"
          />
        </div>
        <button className="btn btn-outline-secondary btn-sm px-3">
          <i className="bi bi-bell"></i>
          <span className="badge bg-success ms-2">4</span>
        </button>
      </div>
      <div className="topbar-right d-flex align-items-center gap-3">
        <button className="btn btn-outline-secondary btn-sm">
          <i className="bi bi-moon-stars"></i>
        </button>
        <div className="profile-dropdown d-flex align-items-center gap-2">
          <img src="/assets/images/avatar.svg" alt="User Avatar" className="avatar" />
          <div>
            <div className="fw-bold">Maya Green</div>
            <small className="text-muted">Sustainability Manager</small>
          </div>
        </div>
      </div>
    </header>
  );
}

export default Topbar;
