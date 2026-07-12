function ReportsPage() {
  return (
    <section className="content p-4">
      <div className="d-flex align-items-start justify-content-between mb-4 gap-3 flex-wrap">
        <div>
          <h2 className="section-title">Reports</h2>
          <p className="text-muted">Export ESG summaries, environmental reports, and governance dashboards.</p>
        </div>
      </div>

      <div className="row g-4">
        <div className="col-12 col-xl-4">
          <div className="info-card p-4 shadow-sm rounded-4 border-top border-success border-3">
            <h5>ESG Report</h5>
            <p className="text-muted">Generate a full enterprise sustainability report.</p>
            <button className="btn btn-success btn-sm">Download</button>
          </div>
        </div>
        <div className="col-12 col-xl-4">
          <div className="info-card p-4 shadow-sm rounded-4 border-top border-primary border-3">
            <h5>Carbon Summary</h5>
            <p className="text-muted">Export energy and emissions trends.</p>
            <button className="btn btn-primary btn-sm">Export</button>
          </div>
        </div>
        <div className="col-12 col-xl-4">
          <div className="info-card p-4 shadow-sm rounded-4 border-top border-warning border-3">
            <h5>Compliance Brief</h5>
            <p className="text-muted">Create governance and audit summaries.</p>
            <button className="btn btn-warning btn-sm">Create</button>
          </div>
        </div>
      </div>
    </section>
  );
}

export default ReportsPage;
