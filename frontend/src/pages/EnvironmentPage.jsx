import { useEffect, useState } from "react";
import { fetchEnvironmental } from "../utils/api";

function EnvironmentPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchEnvironmental()
      .then((payload) => setData(payload))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <div className="content p-4">Loading environmental metrics...</div>;
  }

  return (
    <section className="content p-4">
      <div className="d-flex align-items-start justify-content-between mb-4 gap-3 flex-wrap">
        <div>
          <h2 className="section-title">Environmental Insights</h2>
          <p className="text-muted">Carbon emissions, energy factors, and department sustainability scores.</p>
        </div>
      </div>

      <div className="row g-4">
        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">Emission Factors</h5>
            <table className="table table-borderless">
              <thead>
                <tr>
                  <th>Source</th>
                  <th>Factor</th>
                  <th>Unit</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {data.factors.map((factor) => (
                  <tr key={factor.id}>
                    <td>{factor.source}</td>
                    <td>{factor.factor}</td>
                    <td>{factor.unit}</td>
                    <td>{factor.status}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">Department Scores</h5>
            <table className="table table-borderless">
              <thead>
                <tr>
                  <th>Department</th>
                  <th>Environmental</th>
                  <th>Overall</th>
                </tr>
              </thead>
              <tbody>
                {data.scores.map((score) => (
                  <tr key={score.department}>
                    <td>{score.department}</td>
                    <td>{score.environmental}%</td>
                    <td>{score.overall}</td>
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

export default EnvironmentPage;
