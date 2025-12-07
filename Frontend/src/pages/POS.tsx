import { useEffect, useState } from "react";
import api from "../api/api";

export default function POS() {
  const [tables, setTables] = useState({ total: 0, items: [] });

  useEffect(() => {
    api.get("/tables").then((res) => setTables(res.data));
  }, []);

  return (
    <div className="p-6">
      <h1 className="text-2xl font-bold mb-4">POS Tables</h1>

      <div className="grid grid-cols-4 gap-4">
        {tables.items.map((t: any) => (
          <div
            key={t.id}
            className={`p-4 rounded shadow text-center ${
              t.status === "free" ? "bg-green-200" : "bg-red-300"
            }`}
          >
            <p className="font-bold">{t.table_name}</p>
            <p>Trạng thái: {t.status}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
