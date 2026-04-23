import { BrowserRouter, Routes, Route } from "react-router-dom";
import Dashboard from "../pages/Dashboard";
import Residents from "../pages/Residents";
import Billing from "../pages/Billing";
import Login from "../pages/Login.tsx";
import ProtectedRoute from "./ProtectedRoute";
import AddResident from "../pages/AddResident";
import ResidentDetail from "../pages/ResidentDetail";

export default function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Login />} />

        <Route path="/dashboard" element={
          <ProtectedRoute><Dashboard /></ProtectedRoute>
        } />

        <Route path="/residents" element={
          <ProtectedRoute><Residents /></ProtectedRoute>
        } />
        <Route path="/residents/new" element={
  <ProtectedRoute><AddResident /></ProtectedRoute>
} />

<Route path="/residents/:id" element={
  <ProtectedRoute><ResidentDetail /></ProtectedRoute>
} />
        <Route
  path="/billing"
  element={
    <ProtectedRoute allowedRoles={["billing_admin", "super_admin"]}>
      <Billing />
    </ProtectedRoute>
  }
/>
      </Routes>
    </BrowserRouter>
  );
}