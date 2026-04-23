import { api } from "./client";

export const getResidents = async () => {
  const res = await api.get("/residents/");
  return res.data;
};

export const createResident = async (data: any) => {
  const res = await api.post("/residents/", data);
  return res.data;
};

export const getResidentById = async (id: number) => {
  const res = await api.get(`/residents/${id}`);
  return res.data;
};