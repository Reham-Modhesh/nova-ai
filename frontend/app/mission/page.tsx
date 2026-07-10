"use client";

import { useState } from "react";

import { analyzeMission } from "@/lib/api";

import MissionForm from "@/components/mission/MissionForm";
import ResultCard from "@/components/mission/ResultCard";

export default function MissionPage() {
  const [missionName, setMissionName] = useState("");

  const [destination, setDestination] = useState("");

  const [agency, setAgency] = useState<string | null>(null);

const [missionCategory, setMissionCategory] =
  useState<string | null>(null);

const [crewType, setCrewType] =
  useState<string | null>(null);

  const [duration, setDuration] = useState("");

  const [loading, setLoading] = useState(false);

  const [result, setResult] = useState<any>(null);

  async function handleAnalyze() {
    try {
      setLoading(true);

      const data = await analyzeMission({
  mission_name: missionName,
  agency: agency ?? "",
  destination,
  mission_category: missionCategory ?? "",
  crew_type: crewType ?? "",
  duration: Number(duration),
});

      setResult(data);
    } catch (error) {
      console.error(error);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="max-w-2xl mx-auto py-12 space-y-8">

      <div>

        <h1 className="text-4xl font-bold">
          Mission Analysis
        </h1>

        <p className="text-muted-foreground mt-2">
          Analyze your space mission using our AI model.
        </p>

      </div>

      <MissionForm
        missionName={missionName}
        agency={agency}
        destination={destination}
        missionCategory={missionCategory}
        crewType={crewType}
        duration={duration}
        loading={loading}
        setMissionName={setMissionName}
        setAgency={setAgency}
        setDestination={setDestination}
        setMissionCategory={setMissionCategory}
        setCrewType={setCrewType}
        setDuration={setDuration}
        onAnalyze={handleAnalyze}
      />

      {result && (
        <ResultCard
          successProbability={result.success_probability}
          riskScore={result.risk_score}
          recommendation={result.recommendation}
        />
      )}

    </div>
  );
}