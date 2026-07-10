"use client";

import { useEffect, useState } from "react";
import SuccessChart from "@/components/charts/SuccessChart";
import Stats from "@/components/charts/Stats";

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
  const [search, setSearch] = useState("");
  const [destinationFilter, setDestinationFilter] = useState("All");
  const [sortBy, setSortBy] = useState("default");
  const totalMissions = missions.length;

const avgSuccess =
  Math.round(
    missions.reduce(
      (sum, m) => sum + m.success_probability,
      0
    ) / missions.length
  ) + "%";

const highRisk = missions.filter(
  (m) => m.risk_score >= 0.5
).length;

const lowRisk = missions.filter(
  (m) => m.risk_score < 0.5
).length;

const filteredMissions = [...missions]
  .filter((mission) => {
    const matchesSearch = mission.mission_name
      .toLowerCase()
      .includes(search.toLowerCase());

    const matchesDestination =
      destinationFilter === "All" ||
      mission.destination === destinationFilter;

    return matchesSearch && matchesDestination;
  })
  .sort((a, b) => {
    switch (sortBy) {
      case "success-high":
        return b.success_probability - a.success_probability;

      case "success-low":
        return a.success_probability - b.success_probability;

      case "risk-high":
        return b.risk_score - a.risk_score;

      case "risk-low":
        return a.risk_score - b.risk_score;

      default:
        return 0;
    }
  });

const destinations = [
  "All",
  ...new Set(missions.map((m) => m.destination)),
];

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

      <div className="grid md:grid-cols-4 gap-6 mb-10">

  <Stats
    title="Total Missions"
    value={totalMissions}
  />

  <Stats
    title="Average Success"
    value={avgSuccess}
  />

  <Stats
    title="High Risk"
    value={highRisk}
  />

  <Stats
    title="Low Risk"
    value={lowRisk}
  />

</div>

<div className="flex flex-col md:flex-row gap-4 mb-8">

  <input
    type="text"
    placeholder="🔍 Search mission..."
    value={search}
    onChange={(e) => setSearch(e.target.value)}
    className="flex-1 rounded-xl border border-white/10 bg-white/5 px-4 py-3 outline-none focus:border-blue-500"
  />

  <select
    value={destinationFilter}
    onChange={(e) => setDestinationFilter(e.target.value)}
    className="rounded-xl border border-white/10 bg-white/5 px-4 py-3 outline-none focus:border-blue-500"
  >
    {destinations.map((destination) => (
      <option
        key={destination}
        value={destination}
      >
        {destination}
      </option>
    ))}
  </select>

  <select
  value={sortBy}
  onChange={(e) => setSortBy(e.target.value)}
  className="rounded-xl border border-white/10 bg-white/5 px-4 py-3 outline-none focus:border-blue-500"
>
  <option value="default">Sort By</option>

  <option value="success-high">
    Highest Success
  </option>

  <option value="success-low">
    Lowest Success
  </option>

  <option value="risk-high">
    Highest Risk
  </option>

  <option value="risk-low">
    Lowest Risk
  </option>
</select>

</div>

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
          {filteredMissions.map((mission, index) => (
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
              <td>
  {mission.risk_score >= 0.7 ? (
    <span className="px-3 py-1 rounded-full bg-red-500/20 text-red-400 text-sm font-semibold">
      High
    </span>
  ) : mission.risk_score >= 0.4 ? (
    <span className="px-3 py-1 rounded-full bg-yellow-500/20 text-yellow-300 text-sm font-semibold">
      Medium
    </span>
  ) : (
    <span className="px-3 py-1 rounded-full bg-green-500/20 text-green-400 text-sm font-semibold">
      Low
    </span>
  )}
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