import { useEffect, useState } from "react";
import { fetchGovernance } from "../utils/api";

function GovernancePage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchGovernance()
      .then((payload) => setData(payload))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <div className="content p-4">Loading governance metrics...</div>;
  }

  return (
    <section className="content p-4">
      <div className="d-flex align-items-start justify-content-between mb-4 gap-3 flex-wrap">
        <div>
          <h2 className="section-title">Governance Overview</h2>
          <p className="text-muted">Policy acknowledgements, audit status, and compliance issues.</p>
        </div>
      </div>

      <div className="row g-4">
        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">Audit Reviews</h5>
            <table className="table table-borderless">
              <thead>
                <tr>
                  <th>Name</th>
                  <th>Department</th>
                  <th>Score</th>
                  <th>Result</th>
                </tr>
              </thead>
              <tbody>
                {data.audits.map((item) => (
                  <tr key={item.name}>
                    <td>{item.name}</td>
                    <td>{item.department}</td>
                    <td>{item.score}</td>
                    <td>{item.result}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">Compliance Issues</h5>
            <table className="table table-borderless">
              <thead>
                <tr>
                  <th>Issue</th>
                  <th>Owner</th>
                  <th>Severity</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {data.compliance_issues.map((item, index) => (
                  <tr key={`${item.issue}-${index}`}>
                    <td>{item.issue}</td>
                    <td>{item.owner}</td>
                    <td>{item.severity}</td>
                    <td>{item.status}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>
  );
}

export default GovernancePage;
