import { useState } from "react";
import Layout from "../components/Layout";
import { createResident } from "../api/residents";
import { useNavigate } from "react-router-dom";
import { handleError } from "../utils/error";

export default function AddResident() {
  const [form, setForm] = useState({
    full_name: "",
    date_of_birth: "",
    gender: "",
    room_number: "",
  });

  const navigate = useNavigate();

  const handleChange = (e: any) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };

  const handleSubmit = async () => {
  try {
    if (!form.full_name || !form.room_number) {
      alert("Name and Room are required");
      return;
    }

    await createResident(form);
    navigate("/residents");

  } catch (err) {
    handleError(err);
  }
};

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-4">Add Resident</h1>

      <div className="space-y-3 max-w-md">
        <input name="full_name" placeholder="Full Name" onChange={handleChange} className="w-full p-2 border" />
        <input name="date_of_birth" type="date" onChange={handleChange} className="w-full p-2 border" />
        <input name="gender" placeholder="Gender" onChange={handleChange} className="w-full p-2 border" />
        <input name="room_number" placeholder="Room Number" onChange={handleChange} className="w-full p-2 border" />

        <button onClick={handleSubmit} className="bg-teal-600 text-white px-4 py-2 rounded">
          Create
        </button>
      </div>
    </Layout>
  );
}