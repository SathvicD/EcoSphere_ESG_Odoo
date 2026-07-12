import { useEffect, useState } from "react";
import { fetchGamification } from "../utils/api";

function GamificationPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchGamification()
      .then((payload) => setData(payload))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <div className="content p-4">Loading gamification data...</div>;
  }

  return (
    <section className="content p-4">
      <div className="d-flex align-items-start justify-content-between mb-4 gap-3 flex-wrap">
        <div>
          <h2 className="section-title">Gamification</h2>
          <p className="text-muted">Challenges, XP progress, and badge rewards driving engagement.</p>
        </div>
      </div>

      <div className="row g-4">
        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">Active Challenges</h5>
            <ul className="list-unstyled mb-0">
              {data.challenges.map((item) => (
                <li key={item.title} className="py-3 border-bottom">
                  <strong>{item.title}</strong>
                  <div className="text-muted">{item.xp} XP • {item.status}</div>
                </li>
              ))}
            </ul>
          </div>
        </div>

        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">Recent Participation</h5>
            <table className="table table-borderless">
              <thead>
                <tr>
                  <th>Employee</th>
                  <th>Challenge</th>
                  <th>Progress</th>
                </tr>
              </thead>
              <tbody>
                {data.participations.map((item, index) => (
                  <tr key={`${item.employee_name}-${index}`}>
                    <td>{item.employee_name}</td>
                    <td>{item.challenge_title}</td>
                    <td>{item.progress}%</td>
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

export default GamificationPage;
