import React, { useEffect, useState } from "react";
import api from "../api/api";

export default function Dashboard() {
  const [stats, setStats] = useState({
    total_orders: 0,
    total_tables: 0,
    total_revenue: 0,
  });

  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadStats = async () => {
      try {
        const res = await api.get("/dashboard");
        setStats(res.data);
      } catch (error) {
        console.error("Dashboard error:", error);
      } finally {
        setLoading(false);
      }
    };

    loadStats();
  }, []);

  if (loading)
    return (
      <div className="flex justify-center mt-20 text-lg">
        Đang tải thống kê...
      </div>
    );

  return (
    <div className="p-6">
      <h1 className="text-3xl font-bold mb-6">Dashboard</h1>

      <div className="grid grid-cols-3 gap-6">
        
        <div className="bg-white p-6 shadow rounded-lg">
          <p className="text-gray-500">Tổng đơn hàng</p>
          <p className="text-3xl font-bold">{stats.total_orders}</p>
        </div>

        <div className="bg-white p-6 shadow rounded-lg">
          <p className="text-gray-500">Số bàn</p>
          <p className="text-3xl font-bold">{stats.total_tables}</p>
        </div>

        <div className="bg-white p-6 shadow rounded-lg">
          <p className="text-gray-500">Tổng doanh thu</p>
          <p className="text-3xl font-bold">
            {stats.total_revenue.toLocaleString()} VND
          </p>
        </div>

      </div>
    </div>
  );
}
