"use client";

import { useState } from "react";
import { analyzeMission } from "@/lib/api";

export default function MissionPage() {
  const [missionName, setMissionName] = useState("");
  const [destination, setDestination] = useState("");
  const [duration, setDuration] = useState("");

  const [result, setResult] = useState<any>(null);

  async function handleAnalyze() {
    const data = await analyzeMission({
      mission_name: missionName,
      destination,
      duration: Number(duration),
    });

    setResult(data);
  }

  return (
    <div className="max-w-xl mx-auto mt-20 space-y-4">

      <h1 className="text-4xl font-bold">
        NOVA AI
      </h1>

      <input
        className="border p-3 w-full rounded"
        placeholder="Mission Name"
        value={missionName}
        onChange={(e) => setMissionName(e.target.value)}
      />

      <input
        className="border p-3 w-full rounded"
        placeholder="Destination"
        value={destination}
        onChange={(e) => setDestination(e.target.value)}
      />

      <input
        className="border p-3 w-full rounded"
        placeholder="Duration"
        value={duration}
        onChange={(e) => setDuration(e.target.value)}
      />

      <button
        onClick={handleAnalyze}
        className="bg-blue-600 text-white px-5 py-3 rounded"
      >
        Analyze
      </button>

      {result && (
        <div className="border rounded p-5 mt-6 space-y-2">

          <h2 className="text-2xl font-bold">
            Result
          </h2>

          <p>
            Success Probability:
            {" "}
            {result.success_probability}%
          </p>

          <p>
            Risk Score:
            {" "}
            {result.risk_score}
          </p>

          <p>
            Recommendation:
            {" "}
            {result.recommendation}
          </p>

        </div>
      )}

    </div>
  );
}