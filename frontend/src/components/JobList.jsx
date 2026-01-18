import { useEffect, useState } from "react";
import api from "../api/client";

function JobList() {
  const [jobs, setJobs] = useState([]);

  useEffect(() => {
    api.get("/jobs").then(res => {
      setJobs(res.data.slice(0, 10)); // Top 10
    });
  }, []);

  return (
    <div>
      <h2>Top Job Listings</h2>
      <ul>
        {jobs.map(job => (
          <li key={job.id}>
            <strong>{job.title}</strong> – {job.company}  
            <br />
            💰 ${job.salary_min} – ${job.salary_max}
          </li>
        ))}
      </ul>
    </div>
  );
}

export default JobList;