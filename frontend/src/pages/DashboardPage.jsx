import { useEffect, useState } from "react";
import { Chart as ChartJS, LineElement, CategoryScale, LinearScale, PointElement, Tooltip, Legend, ArcElement } from "chart.js";
import { Line, Doughnut } from "react-chartjs-2";
import { fetchOverview } from "../utils/api";

ChartJS.register(LineElement, CategoryScale, LinearScale, PointElement, Tooltip, Legend, ArcElement);

function DashboardPage() {
  const [overview, setOverview] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchOverview()
      .then((data) => {
        setOverview(data);
      })
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  const carbonData = {
    labels: ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    datasets: [
      {
        label: "CO₂ (tons)",
        data: [260, 240, 230, 215, 205, 192],
        fill: true,
        backgroundColor: "rgba(47, 155, 89, 0.18)",
        borderColor: "#2f9b59",
        tension: 0.35,
        pointRadius: 4,
        pointBackgroundColor: "#2f9b59",
      },
    ],
  };

  const deptData = {
    labels: ["Manufacturing", "Engineering", "HR", "Finance"],
    datasets: [
      {
        data: [28, 24, 16, 32],
        backgroundColor: ["#2f9b59", "#2563eb", "#0ea5e9", "#f59e0b"],
        hoverOffset: 8,
      },
    ],
  };

  if (loading) {
    return <div className="content p-4">Loading dashboard...</div>;
  }

  return (
    <section className="content p-4">
      <div className="d-flex align-items-start justify-content-between mb-4 gap-3 flex-wrap">
        <div>
          <h2 className="section-title">Executive ESG Dashboard</h2>
          <p className="text-muted">Review carbon insights, CSR momentum, governance health, and team performance.</p>
        </div>
        <div className="d-flex gap-2 flex-wrap">
          <button className="btn btn-outline-success">
            <i className="bi bi-download"></i> Export Summary
          </button>
          <button className="btn btn-success">
            <i className="bi bi-plus-lg"></i> Generate Report
          </button>
        </div>
      </div>

      <div className="row g-4">
        <StatCard title="Overall ESG" value={overview.overall_esg} badge="Overall ESG" icon="bi-graph-up-arrow" colorClass="border-success" />
        <StatCard title="Environmental" value={overview.carbon_emitted} badge="Environmental" icon="bi-droplet-half" colorClass="border-primary" />
        <StatCard title="Social" value={overview.csr_activities} badge="Social" icon="bi-people-fill" colorClass="border-info" />
        <StatCard title="Governance" value={overview.compliance_issues} badge="Governance" icon="bi-shield-check" colorClass="border-warning" />
      </div>

      <div className="row g-4 mt-1">
        <div className="col-12 col-xxl-8">
          <div className="chart-card p-4 shadow-sm rounded-4">
            <div className="d-flex align-items-center justify-content-between mb-4">
              <div>
                <h4 className="mb-1">Carbon Emission Trend</h4>
                <small className="text-muted">Monthly emission performance for the enterprise.</small>
              </div>
              <button className="btn btn-outline-secondary btn-sm">Last 6 Months</button>
            </div>
            <Line data={carbonData} options={{ responsive: true, plugins: { legend: { display: false } }, scales: { x: { grid: { display: false }, ticks: { color: "#6b7a8a" } }, y: { grid: { color: "rgba(22, 36, 59, 0.08)" }, ticks: { color: "#6b7a8a" } } } }} />
          </div>
        </div>
        <div className="col-12 col-xxl-4">
          <div className="chart-card p-4 shadow-sm rounded-4">
            <div className="d-flex align-items-center justify-content-between mb-4">
              <div>
                <h4 className="mb-1">Department Score</h4>
                <small className="text-muted">ESG rank by department.</small>
              </div>
              <span className="badge bg-secondary">Live</span>
            </div>
            <Doughnut data={deptData} options={{ responsive: true, plugins: { legend: { position: "bottom", labels: { color: "#6b7a8a" } } } }} />
          </div>
        </div>
      </div>

      <div className="row g-4 mt-1">
        <div className="col-12 col-xl-4">
          <div className="list-card p-4 shadow-sm rounded-4">
            <div className="d-flex align-items-center justify-content-between mb-4">
              <h5>Leaderboard</h5>
              <span className="badge bg-success">Top 5</span>
            </div>
            <div className="leaderboard-list">
              <LeaderboardItem name="Raj Kumar" team="Engineering" xp="890 XP" badge="Planet Hero" />
              <LeaderboardItem name="Priya Nair" team="HR" xp="760 XP" badge="Earth Guardian" />
              <LeaderboardItem name="Aman Verma" team="Manufacturing" xp="620 XP" badge="Green Warrior" />
            </div>
          </div>
        </div>
        <div className="col-12 col-xl-4">
          <div className="list-card p-4 shadow-sm rounded-4">
            <div className="d-flex align-items-center justify-content-between mb-4">
              <h5>Recent Activities</h5>
              <span className="text-muted">Live updates</span>
            </div>
            <ul className="activity-list list-unstyled mb-0">
              <li><i className="bi bi-arrow-up-right-circle-fill text-success"></i> Raj completed Beach Cleanup challenge.</li>
              <li><i className="bi bi-arrow-up-right-circle-fill text-success"></i> Carbon transaction added for Manufacturing.</li>
              <li><i className="bi bi-arrow-up-right-circle-fill text-success"></i> Policy acceptance rate reached 94%.</li>
              <li><i className="bi bi-arrow-up-right-circle-fill text-success"></i> Three governance issues moved to review.</li>
            </ul>
          </div>
        </div>
        <div className="col-12 col-xl-4">
          <div className="list-card p-4 shadow-sm rounded-4">
            <div className="d-flex align-items-center justify-content-between mb-4">
              <h5>Quick Actions</h5>
              <button className="btn btn-sm btn-outline-success">Create</button>
            </div>
            <div className="d-grid gap-3">
              <button className="btn btn-outline-light border rounded-4 text-start py-3">
                <strong>Generate Report</strong>
                <br />
                <small className="text-muted">Export ESG analytics</small>
              </button>
              <button className="btn btn-outline-light border rounded-4 text-start py-3">
                <strong>Create Challenge</strong>
                <br />
                <small className="text-muted">Launch gamification activity</small>
              </button>
              <button className="btn btn-outline-light border rounded-4 text-start py-3">
                <strong>Add CSR Activity</strong>
                <br />
                <small className="text-muted">Invite team participation</small>
              </button>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}

function StatCard({ title, value, badge, icon, colorClass }) {
  return (
    <div className="col-12 col-xl-3">
      <div className={`info-card p-4 shadow-sm rounded-4 ${colorClass}`}>
        <div className="d-flex align-items-center justify-content-between mb-3">
          <span className="badge bg-success">{badge}</span>
          <i className={`bi ${icon} text-success fs-4`}></i>
        </div>
        <h3 className="display-6">{value}</h3>
        <p className="text-muted">{title}</p>
      </div>
    </div>
  );
}

function LeaderboardItem({ name, team, xp, badge }) {
  return (
    <div className="leaderboard-item d-flex align-items-center justify-content-between py-3 border-bottom">
      <div>
        <strong>{name}</strong>
        <div className="text-muted">{team} - {xp}</div>
      </div>
      <span className="badge bg-success rounded-pill">{badge}</span>
    </div>
  );
}

export default DashboardPage;
