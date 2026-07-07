"use client";

import { useState } from "react";
import { Rocket } from "lucide-react";

import { analyzeMission } from "@/lib/api";

import MissionForm from "@/components/mission/MissionForm";
import ResultCard from "@/components/mission/ResultCard";

export default function MissionPage() {
  const [missionName, setMissionName] = useState("");
  const [destination, setDestination] = useState("");
  const [duration, setDuration] = useState("");

  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);

  async function handleAnalyze() {
    setLoading(true);

    try {
      const data = await analyzeMission({
        mission_name: missionName,
        destination,
        duration: Number(duration),
      });

      setResult(data);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="relative min-h-screen overflow-hidden px-6 py-20">

      {/* Background Glow */}
      <div className="absolute -top-40 -left-32 h-96 w-96 rounded-full bg-blue-600/20 blur-3xl" />

      <div className="absolute top-96 -right-32 h-96 w-96 rounded-full bg-cyan-500/20 blur-3xl" />

      <div className="relative max-w-5xl mx-auto">

        {/* Hero */}
        <div className="text-center mb-16">

          <div className="inline-flex items-center gap-2 rounded-full border border-blue-500/20 bg-blue-500/10 px-4 py-2 text-blue-300 mb-6">

            <Rocket size={18} />

            AI Mission Analysis

          </div>

          <h1 className="text-5xl md:text-6xl font-extrabold text-white mb-5">

            Analyze Your Next{" "}

            <span className="bg-gradient-to-r from-cyan-400 to-blue-500 bg-clip-text text-transparent">
              Space Mission
            </span>

          </h1>

          <p className="text-slate-300 text-lg leading-8 max-w-2xl mx-auto">

            Enter your mission details and let NOVA AI
            estimate mission success probability,
            evaluate risks, and generate intelligent
            recommendations before launch.

          </p>

        </div>

        {/* Form */}
        <MissionForm
          missionName={missionName}
          destination={destination}
          duration={duration}
          setMissionName={setMissionName}
          setDestination={setDestination}
          setDuration={setDuration}
          onAnalyze={handleAnalyze}
          loading={loading}
        />

        {/* Result */}
        {result && (
          <div className="mt-10">
            <ResultCard
              successProbability={result.success_probability}
              riskScore={result.risk_score}
              recommendation={result.recommendation}
            />
          </div>
        )}

      </div>

    </main>
  );
}