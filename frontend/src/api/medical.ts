import { api } from "./client";

// -------- GET --------
export const getCarePlans = async (residentId: number) => {
  const res = await api.get(`/medical/care-plan/${residentId}`);
  return res.data;
};

export const getVitals = async (residentId: number) => {
  const res = await api.get(`/medical/vitals/${residentId}`);
  return res.data;
};

export const getNotes = async (residentId: number) => {
  const res = await api.get(`/medical/notes/${residentId}`);
  return res.data;
};

// -------- CREATE --------
export const createCarePlan = async (data: any) => {
  const res = await api.post("/medical/care-plan", data);
  return res.data;
};

export const createVital = async (data: any) => {
  const res = await api.post("/medical/vitals", data);
  return res.data;
};

export const createNote = async (data: any) => {
  const res = await api.post("/medical/notes", data);
  return res.data;
};