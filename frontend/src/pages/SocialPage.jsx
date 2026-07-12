import { useEffect, useState } from "react";
import { fetchSocial } from "../utils/api";

function SocialPage() {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchSocial()
      .then((payload) => setData(payload))
      .catch(console.error)
      .finally(() => setLoading(false));
  }, []);

  if (loading) {
    return <div className="content p-4">Loading social metrics...</div>;
  }

  return (
    <section className="content p-4">
      <div className="d-flex align-items-start justify-content-between mb-4 gap-3 flex-wrap">
        <div>
          <h2 className="section-title">Social Performance</h2>
          <p className="text-muted">CSR activities, employee participation, and diversity trends.</p>
        </div>
      </div>

      <div className="row g-4">
        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">CSR Activities</h5>
            <table className="table table-borderless">
              <thead>
                <tr>
                  <th>Title</th>
                  <th>Department</th>
                  <th>Points</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {data.activities.map((item) => (
                  <tr key={item.id}>
                    <td>{item.title}</td>
                    <td>{item.department}</td>
                    <td>{item.points}</td>
                    <td>{item.status}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </div>

        <div className="col-12 col-xl-6">
          <div className="table-card p-4 shadow-sm rounded-4">
            <h5 className="mb-4">Employee Participation</h5>
            <table className="table table-borderless">
              <thead>
                <tr>
                  <th>Employee</th>
                  <th>Activity</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {data.participations.map((item, index) => (
                  <tr key={`${item.employee_name}-${index}`}>
                    <td>{item.employee_name}</td>
                    <td>{item.activity_title}</td>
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

export default SocialPage;
