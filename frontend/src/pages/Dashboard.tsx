import { useEffect, useState } from "react";
import Layout from "../components/Layout";
import { getDashboardStats, getVitalsTrend } from "../api/dashboard";
import VitalsChart from "../components/VitalsChart";

export default function Dashboard() {
  const [stats, setStats] = useState<any>(null);
  const [trend, setTrend] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
  Promise.all([
    getDashboardStats(),
    getVitalsTrend()
  ])
    .then(([statsData, trendData]) => {
      setStats(statsData);
      setTrend(trendData);
    })
    .finally(() => setLoading(false));
}, []);

  if (loading) {
    return <Layout>Loading...</Layout>;
  }

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-6">Dashboard</h1>

      {/* KPI CARDS */}
      <div className="grid grid-cols-3 gap-4 mb-6">

        <div className="bg-white p-4 rounded shadow">
          <p className="text-gray-500">Residents</p>
          <p className="text-2xl font-bold">{stats.residents}</p>
        </div>

        <div className="bg-white p-4 rounded shadow">
          <p className="text-gray-500">Staff</p>
          <p className="text-2xl font-bold">{stats.staff}</p>
        </div>

        <div className="bg-white p-4 rounded shadow">
          <p className="text-gray-500">Medications Today</p>
          <p className="text-2xl font-bold">{stats.medications_today}</p>
        </div>

      </div>

      {/* CHART */}
      <VitalsChart data={trend} />

    </Layout>
  );
}