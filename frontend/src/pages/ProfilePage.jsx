function ProfilePage() {
  return (
    <section className="content p-4">
      <div className="d-flex align-items-start justify-content-between mb-4 gap-3 flex-wrap">
        <div>
          <h2 className="section-title">Profile</h2>
          <p className="text-muted">Account settings, preferences, and admin details.</p>
        </div>
      </div>

      <div className="row g-4">
        <div className="col-12 col-xl-6">
          <div className="info-card p-4 shadow-sm rounded-4">
            <h5>Admin Details</h5>
            <p className="text-muted">Maya Green • Sustainability Manager</p>
            <p className="mb-1"><strong>Email</strong></p>
            <p className="text-muted">admin@ecosphere.com</p>
          </div>
        </div>
        <div className="col-12 col-xl-6">
          <div className="info-card p-4 shadow-sm rounded-4">
            <h5>Settings</h5>
            <p className="text-muted">Notification preferences and dashboard configuration.</p>
            <div className="form-check form-switch mb-3">
              <input className="form-check-input" type="checkbox" id="notificationsToggle" defaultChecked />
              <label className="form-check-label text-muted" htmlFor="notificationsToggle">Notifications enabled</label>
            </div>
            <div className="form-check form-switch">
              <input className="form-check-input" type="checkbox" id="autoCalcToggle" defaultChecked />
              <label className="form-check-label text-muted" htmlFor="autoCalcToggle">Auto carbon calculation</label>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

export default ProfilePage;
