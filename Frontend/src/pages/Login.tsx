import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/api";

export default function Login() {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const navigate = useNavigate();

  const handleLogin = async () => {
    setError("");

    try {
      const res = await api.post("/auth/login", {
        username,
        password,
      });

      // lưu token
      localStorage.setItem("token", res.data.token);
      localStorage.setItem("username", res.data.user);
      localStorage.setItem("role", res.data.role);

      navigate("/dashboard");  // chuyển trang
    } catch (err: any) {
      setError(err.response?.data?.detail || "Sai tài khoản hoặc mật khẩu");
    }
  };

  return (
    <div className="flex items-center justify-center min-h-screen bg-gray-100">
      <div className="bg-white p-6 rounded-lg shadow-md w-80">
        <h2 className="text-xl mb-4 font-bold">Đăng nhập</h2>

        {error && (
          <div className="text-red-500 text-sm mb-2">{error}</div>
        )}

        <input
          type="text"
          placeholder="Username"
          className="border p-2 w-full rounded mb-3"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
        />
        <input
          type="password"
          placeholder="Password"
          className="border p-2 w-full rounded mb-4"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />

        <button
          className="w-full bg-purple-600 text-white py-2 rounded hover:bg-purple-700"
          onClick={handleLogin}
        >
          Login
        </button>
      </div>
    </div>
  );
}
