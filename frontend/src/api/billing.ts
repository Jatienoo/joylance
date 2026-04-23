import { api } from "./client";

export const getInvoicesByResident = async (residentId: number) => {
  const res = await api.get(`/billing/invoices/${residentId}`);
  return res.data;
};