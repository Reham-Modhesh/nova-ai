"use client";

import { useEffect, useState } from "react";
import SuccessChart from "@/components/charts/SuccessChart";

type Mission = {
  mission_name: string;
  destination: string;
  duration: number;
  success_probability: number;
  risk_score: number;
  recommendation: string;
};

export default function HistoryPage() {
  const [missions, setMissions] = useState<Mission[]>([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/history")
      .then((res) => res.json())
      .then((data) => setMissions(data));
  }, []);

  return (
    <div className="max-w-6xl mx-auto py-12">

      <h1 className="text-4xl font-bold mb-8">
        Mission History
      </h1>

      <table className="w-full border rounded-lg overflow-hidden">
        <thead className="bg-slate-900 text-white">
          <tr>
            <th className="p-3">Mission</th>
            <th className="p-3">Destination</th>
            <th className="p-3">Duration</th>
            <th className="p-3">Success %</th>
            <th className="p-3">Risk</th>
          </tr>
        </thead>

        <tbody>
          {missions.map((mission, index) => (
            <tr
              key={index}
              className="border-b text-center"
            >
              <td className="p-3">{mission.mission_name}</td>
              <td className="p-3">{mission.destination}</td>
              <td className="p-3">{mission.duration}</td>
              <td className="p-3">
                {mission.success_probability}%
              </td>
              <td className="p-3">
                {mission.risk_score}
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      <div className="mt-12">
  <SuccessChart missions={missions} />
</div>

    </div>
  );
}