import { Navigate } from "react-router-dom";
import { getCurrentUser } from "../utils/auth";
import type { ReactNode } from "react";

export default function ProtectedRoute({
  children,
  allowedRoles,
}: {
  children: ReactNode;
  allowedRoles?: string[];
}) {
  const token = localStorage.getItem("token");
  const user = getCurrentUser();

  if (!token) {
    return <Navigate to="/" replace />;
  }

  if (allowedRoles && !allowedRoles.includes(user?.role)) {
    return <Navigate to="/dashboard" replace />;
  }

  return children;
}