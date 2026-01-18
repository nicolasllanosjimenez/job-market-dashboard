import { useEffect, useState } from "react";
import api from "../api/client";

function SalaryTrends() {
  const [data, setData] = useState(null);

  useEffect(() => {
    api.get("/charts/salary-trends").then(res => setData(res.data));
  }, []);

  if (!data) return <p>Loading trends...</p>;

  return (
    <div>
      <h2>Salary Trends</h2>
      <p>Average minimum salary: ${data.avg_min}</p>
      <p>Average maximum salary: ${data.avg_max}</p>
    </div>
  );
}

export default SalaryTrends;