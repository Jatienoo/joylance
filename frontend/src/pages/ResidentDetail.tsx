import { useEffect, useState } from "react";
import Layout from "../components/Layout";
import { useParams } from "react-router-dom";

import { getResidentById } from "../api/residents";
import { getCarePlans, getVitals, getNotes, createCarePlan, createVital, createNote } from "../api/medical";
import { getInvoicesByResident } from "../api/billing";
import { getMedications, createMedication, createSchedule, logMedication, getLogs, } from "../api/medications";

export default function ResidentDetail() {
  const { id } = useParams();
  const residentId = Number(id);

  const [resident, setResident] = useState<any>(null);
  const [tab, setTab] = useState("overview");

  const [carePlans, setCarePlans] = useState<any[]>([]);
  const [vitals, setVitals] = useState<any[]>([]);
  const [notes, setNotes] = useState<any[]>([]);
  const [medications, setMedications] = useState<any[]>([]);
  const [invoices, setInvoices] = useState<any[]>([]);

  const [carePlanText, setCarePlanText] = useState("");
  const [vital, setVital] = useState({
    temperature: "",
    blood_pressure: "",
    heart_rate: "",
  });
  const [noteText, setNoteText] = useState("");

  const addCarePlan = async () => {
    await createCarePlan({
      resident_id: residentId,
      plan_details: carePlanText,
    });
    setCarePlanText("");
    getCarePlans(residentId).then(setCarePlans);
  };

  const addVital = async () => {
    await createVital({
      resident_id: residentId,
      temperature: Number(vital.temperature),
      blood_pressure: vital.blood_pressure,
      heart_rate: Number(vital.heart_rate),
    });
    setVital({ temperature: "", blood_pressure: "", heart_rate: "" });
    getVitals(residentId).then(setVitals);
  };

  const addNote = async () => {
    await createNote({
      resident_id: residentId,
      note: noteText,
    });
    setNoteText("");
    getNotes(residentId).then(setNotes);
  };

  useEffect(() => {
    if (residentId) {
      getResidentById(residentId).then(setResident).catch(console.error);
    }
  }, [residentId]);

  useEffect(() => {
    if (!residentId) return;

    if (tab === "medical") {
      getCarePlans(residentId).then(setCarePlans);
      getVitals(residentId).then(setVitals);
      getNotes(residentId).then(setNotes);
    }

    if (tab === "medications") {
      getMedications(residentId).then(setMedications);
    }

    if (tab === "billing") {
      getInvoicesByResident(residentId).then(setInvoices);
    }
  }, [tab, residentId]);

  if (!resident) {
    return <Layout>Loading...</Layout>;
  }


  const [newMed, setNewMed] = useState({
  name: "",
  dosage: "",
  });

  const [logs, setLogs] = useState<{ [key: number]: any[] }>({});

  const addMedication = async () => {
  const med = await createMedication({
    resident_id: residentId,
    name: newMed.name,
    dosage: newMed.dosage,
  });

  // optional default schedule
  await createSchedule({
    medication_id: med.id,
    time: "08:00:00",
  });

  setNewMed({ name: "", dosage: "" });
  getMedications(residentId).then(setMedications);
};

const handleLog = async (medicationId: number, status: string) => {
  await logMedication({
    medication_id: medicationId,
    status,
  });

  const updatedLogs = await getLogs(medicationId);

  setLogs((prev) => ({
    ...prev,
    [medicationId]: updatedLogs,
  }));
};

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-4">{resident.full_name}</h1>

      {/* Tabs */}
      <div className="flex border-b mb-6 space-x-6">
        <button
          onClick={() => setTab("overview")}
          className={`pb-2 ${
            tab === "overview"
              ? "border-b-2 border-teal-600 text-teal-600 font-semibold"
              : "text-gray-500"
          }`}
        >
          Overview
        </button>

        <button
          onClick={() => setTab("medical")}
          className={`pb-2 ${
            tab === "medical"
              ? "border-b-2 border-teal-600 text-teal-600 font-semibold"
              : "text-gray-500"
          }`}
        >
          Medical
        </button>

        <button
          onClick={() => setTab("medications")}
          className={`pb-2 ${
            tab === "medications"
              ? "border-b-2 border-teal-600 text-teal-600 font-semibold"
              : "text-gray-500"
          }`}
        >
          Medications
        </button>

        <button
          onClick={() => setTab("billing")}
          className={`pb-2 ${
            tab === "billing"
              ? "border-b-2 border-teal-600 text-teal-600 font-semibold"
              : "text-gray-500"
          }`}
        >
          Billing
        </button>
      </div>

      {/* OVERVIEW */}
      {tab === "overview" && (
        <div className="space-y-2">
          <p>Room: {resident.room_number}</p>
          <p>Gender: {resident.gender}</p>
          <p>DOB: {resident.date_of_birth}</p>

          <hr />

          <p>Conditions: {resident.medical_conditions}</p>
          <p>Allergies: {resident.allergies}</p>
        </div>
      )}

      {/* MEDICAL */}
      {tab === "medical" && (
        <div className="space-y-6">
          {/* CARE PLANS */}
          <div>
            <h3 className="font-bold">Care Plans</h3>

            <div className="flex gap-2 mb-2">
              <input
                value={carePlanText}
                onChange={(e) => setCarePlanText(e.target.value)}
                placeholder="New care plan..."
                className="border p-2 w-full"
              />
              <button onClick={addCarePlan} className="bg-teal-600 text-white px-3">
                Add
              </button>
            </div>

            {carePlans.map((c) => (
              <p key={c.id}>{c.plan_details}</p>
            ))}
          </div>

          {/* VITALS */}
          <div>
            <h3 className="font-bold">Vitals</h3>

            <div className="flex gap-2 mb-2">
              <input
                placeholder="Temp"
                value={vital.temperature}
                onChange={(e) => setVital({ ...vital, temperature: e.target.value })}
                className="border p-2"
              />
              <input
                placeholder="BP"
                value={vital.blood_pressure}
                onChange={(e) => setVital({ ...vital, blood_pressure: e.target.value })}
                className="border p-2"
              />
              <input
                placeholder="HR"
                value={vital.heart_rate}
                onChange={(e) => setVital({ ...vital, heart_rate: e.target.value })}
                className="border p-2"
              />

              <button onClick={addVital} className="bg-teal-600 text-white px-3">
                Add
              </button>
            </div>

            {vitals.map((v) => (
              <p key={v.id}>
                Temp: {v.temperature} | BP: {v.blood_pressure} | HR: {v.heart_rate}
              </p>
            ))}
          </div>

          {/* NOTES */}
          <div>
            <h3 className="font-bold">Notes</h3>

            <div className="flex gap-2 mb-2">
              <input
                value={noteText}
                onChange={(e) => setNoteText(e.target.value)}
                placeholder="New note..."
                className="border p-2 w-full"
              />
              <button onClick={addNote} className="bg-teal-600 text-white px-3">
                Add
              </button>
            </div>

            {notes.map((n) => (
              <p key={n.id}>{n.note}</p>
            ))}
          </div>
        </div>
      )}

      {/* MEDICATIONS */}
      {tab === "medications" && (
  <div className="space-y-6">

    {/* ADD MEDICATION */}
    <div>
      <h3 className="font-bold mb-2">Add Medication</h3>

      <div className="flex gap-2 mb-4">
        <input
          placeholder="Name"
          value={newMed.name}
          onChange={(e) => setNewMed({ ...newMed, name: e.target.value })}
          className="border p-2"
        />

        <input
          placeholder="Dosage"
          value={newMed.dosage}
          onChange={(e) => setNewMed({ ...newMed, dosage: e.target.value })}
          className="border p-2"
        />

        <button onClick={addMedication} className="bg-teal-600 text-white px-3">
          Add
        </button>
      </div>
    </div>

    {/* MEDICATION LIST */}
    <div>
      <h3 className="font-bold mb-2">Medications</h3>

      {medications.map((m) => (
        <div key={m.id} className="border p-3 mb-3 rounded">

          <p className="font-semibold">
            {m.name} — {m.dosage}
          </p>

          {/* LOG BUTTONS */}
          <div className="flex gap-2 mt-2">
            <button
              onClick={() => handleLog(m.id, "given")}
              className="bg-green-500 text-white px-2"
            >
              Given
            </button>

            <button
              onClick={() => handleLog(m.id, "missed")}
              className="bg-yellow-500 text-white px-2"
            >
              Missed
            </button>

            <button
              onClick={() => handleLog(m.id, "refused")}
              className="bg-red-500 text-white px-2"
            >
              Refused
            </button>
          </div>

          {/* LOG HISTORY */}
          <div className="mt-2 text-sm text-gray-600">
            {(logs[m.id] || []).map((l) => (
              <p key={l.id}>
                {l.status} at {l.administered_at}
              </p>
            ))}
          </div>

        </div>
      ))}
    </div>

  </div>
)}

      {/* BILLING */}
      {tab === "billing" && (
        <div>
          <h3 className="font-bold">Invoices</h3>
          {invoices.map((i) => (
            <p key={i.id}>
              ${i.amount} — {i.status}
            </p>
          ))}
        </div>
      )}
    </Layout>
  );
}
