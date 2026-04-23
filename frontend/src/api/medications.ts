import { api } from "./client";

// -------- GET --------
export const getMedications = async (residentId: number) => {
  const res = await api.get(`/medications/${residentId}`);
  return res.data;
};

export const getSchedules = async (medicationId: number) => {
  const res = await api.get(`/medications/schedule/${medicationId}`);
  return res.data;
};

export const getLogs = async (medicationId: number) => {
  const res = await api.get(`/medications/log/${medicationId}`);
  return res.data;
};

// -------- CREATE --------
export const createMedication = async (data: any) => {
  const res = await api.post("/medications/", data);
  return res.data;
};

export const createSchedule = async (data: any) => {
  const res = await api.post("/medications/schedule", data);
  return res.data;
};

export const logMedication = async (data: any) => {
  const res = await api.post("/medications/log", data);
  return res.data;
};