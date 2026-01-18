import { useEffect, useState } from "react";
import api from "./api/client";
import JobList from "./components/JobList";
import SalaryChart from "./components/SalaryChart";

function App() {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    api.get("/jobs")
      .then(res => setJobs(res.data))
      .catch(err => console.error(err));
  }, []);

  return (
    <div style={{ padding: "20px" }}>
      <h1>Job Market Analytics Dashboard</h1>

      <p>Analyzing {jobs.length} jobs across the market</p>

      <p>
        This chart shows the average salary range across available jobs,
        helping identify market compensation trends.
      </p>

      <SalaryChart />
      <JobList jobs={jobs.slice(0, 10)} />
    </div>
  );
}

export default App;