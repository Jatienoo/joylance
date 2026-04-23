import { api } from "./client";

export const getNotifications = async () => {
  const res = await api.get("/notifications/");
  return res.data;
};

export const markAsRead = async (id: number) => {
  await api.put(`/notifications/${id}/read`);
};