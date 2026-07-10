"use client";

import { useEffect, useState } from "react";
import OverviewCards from "@/app/insights/OverviewCards";
import AgencyChart from "@/app/insights/AgencyChart";

type Mission = {
  mission_name: string;
  agency: string;
  success_probability: number;
  recommendation: string;
};

export default function InsightsPage() {
  const [missions, setMissions] = useState<Mission[]>([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/history")
      .then((res) => res.json())
      .then((data) => setMissions(data));
  }, []);

  const total = missions.length;

  const success = missions.filter(
    (m) => m.success_probability >= 70
  ).length;

  const failed = missions.filter(
    (m) => m.success_probability < 70
  ).length;

  const average =
    missions.length === 0
      ? 0
      : Math.round(
          missions.reduce(
            (sum, m) => sum + m.success_probability,
            0
          ) / missions.length
        );

  return (
    <div className="max-w-7xl mx-auto py-12">

      <h1 className="text-5xl font-bold mb-3">
        AI Insights
      </h1>

      <p className="text-slate-400 mb-10">
        Analytics powered by NOVA AI.
      </p>

      <OverviewCards
        total={total}
        success={success}
        failed={failed}
        average={average}
      />
      <AgencyChart missions={missions} />

    </div>
  );
}