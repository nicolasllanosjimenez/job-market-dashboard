import { useEffect, useState } from "react";
import api from "../api/client";
import { BarChart, Bar, XAxis, YAxis, Tooltip } from "recharts";

function SalaryChart() {
  const [data, setData] = useState([]);

  useEffect(() => {
  api.get("/charts/salaries").then(res => {
    const processed = res.data.map(job => ({
      avg: (job.min + job.max) / 2
    }));

    setData(processed);
  });
}, []);


  return (
    <div>
      <h2>Salary Distribution</h2>

      <BarChart width={600} height={300} data={data}>
        <XAxis />
        <YAxis />
        <Tooltip />
        <Bar dataKey="avg" fill="#8884d8" />
      </BarChart>
    </div>
  );
}

export default SalaryChart;