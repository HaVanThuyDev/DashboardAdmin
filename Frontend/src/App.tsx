import { BrowserRouter, Routes, Route } from "react-router-dom";

import Sidebar from "./components/Sidebar";
import ProtectedRoute from "./auth/ProtectedRoute";

import Login from "./pages/Login";
import Dashboard from "./pages/Dashboard";
import Orders from "./pages/Orders";
import POS from "./pages/POS";

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<Login />} />

        {/* Các trang cần đăng nhập */}
        <Route
  path="/dashboard"
  element={
    <ProtectedRoute>
      <LayoutWithSidebar>
        <Dashboard />
      </LayoutWithSidebar>
    </ProtectedRoute>
  }
/>
        <Route
          path="/orders"
          element={
            <ProtectedRoute>
              <LayoutWithSidebar>
                <Orders />
              </LayoutWithSidebar>
            </ProtectedRoute>
          }
        />
        <Route
          path="/pos"
          element={
            <ProtectedRoute>
              <LayoutWithSidebar>
                <POS />
              </LayoutWithSidebar>
            </ProtectedRoute>
          }
        />
      </Routes>
    </BrowserRouter>
  );
}

function LayoutWithSidebar({ children }: any) {
  return (
    <div className="flex">
      <Sidebar />
      <div className="flex-1 p-6">{children}</div>
    </div>
  );
}
