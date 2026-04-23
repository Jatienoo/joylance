import { api } from "./client";

export const getDashboardStats = async () => {
  const res = await api.get("/dashboard/stats");
  return res.data;
};

export const getVitalsTrend = async () => {
  const res = await api.get("/dashboard/vitals-trend");
  return res.data;
};