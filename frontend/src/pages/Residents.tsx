import { useEffect, useState } from "react";
import Layout from "../components/Layout";
import { getResidents } from "../api/residents";
import { useNavigate } from "react-router-dom";
import { Link } from "react-router-dom";

export default function Residents() {
  const [residents, setResidents] = useState<any[]>([]);
  const navigate = useNavigate();

<button
  onClick={() => navigate("/residents/new")}
  className="mb-4 bg-teal-600 text-white px-4 py-2 rounded"
>
  + Add Resident
</button>

  useEffect(() => {
    getResidents()
      .then(setResidents)
      .catch(console.error);
  }, []);

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-4">Residents</h1>

      <div className="space-y-2">
        {residents.map((r) => (
          <Link to={`/residents/${r.id}`} key={r.id}>
            <div className="bg-white p-4 rounded shadow hover:bg-gray-50">
              <p className="font-semibold">{r.full_name}</p>
              <p>Room: {r.room_number}</p>
            </div>
          </Link>
        ))}
      </div>
    </Layout>
  );
}