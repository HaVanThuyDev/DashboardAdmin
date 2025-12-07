import { Link } from "react-router-dom";

export default function Sidebar() {
  return (
    <div className="w-64 min-h-screen bg-purple-700 text-white p-5 space-y-4">
      <h1 className="text-2xl font-bold">🎱 Billiards Pro</h1>

      <nav className="space-y-2">
        <Link className="block hover:text-gray-300" to="/">Dashboard</Link>
        <Link className="block hover:text-gray-300" to="/orders">Orders</Link>
        <Link className="block hover:text-gray-300" to="/pos">POS Tables</Link>
      </nav>
    </div>
  );
}
