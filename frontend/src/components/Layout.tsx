import { type ReactNode } from "react";
import { useNavigate } from "react-router-dom";
import { getCurrentUser } from "../utils/auth";
import NotificationBell from "./NotificationBell";

export default function Layout({ children }: { children: ReactNode }) {
  const navigate = useNavigate();
  const user = getCurrentUser();

  const logout = () => {
    localStorage.removeItem("token");
    navigate("/");
  };

  return (
    <div className="flex h-screen">
      
      {/* Sidebar */}
      <div className="w-64 bg-teal-700 text-white p-5 space-y-4">
        <h2 className="text-xl font-bold">Joylance</h2>

        <button onClick={() => navigate("/dashboard")}>Dashboard</button>

        {(user?.role === "doctor" || user?.role === "nurse" || user?.role === "super_admin") && (
          <button onClick={() => navigate("/residents")}>Residents</button>
        )}

        {(user?.role === "billing_admin" || user?.role === "super_admin") && (
          <button onClick={() => navigate("/billing")}>Billing</button>
        )}

        <button onClick={logout} className="mt-10 bg-red-500 px-3 py-1 rounded">
          Logout
        </button>
      </div>

      {/* Content */}
      <div className="flex-1 flex flex-col">

  {/* Topbar */}
  <div className="flex justify-end items-center p-4 bg-white shadow">
    <NotificationBell />
  </div>

  {/* Page Content */}
  <div className="p-6 bg-gray-100 flex-1 overflow-y-auto">
    {children}
  </div>

</div>
    </div>
  );
}