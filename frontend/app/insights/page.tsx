"use client";

import { useEffect, useState } from "react";

import OverviewCards from "@/app/insights/OverviewCards";
import AgencyChart from "@/app/insights/AgencyChart";
import CategoryChart from "@/app/insights/CategoryChart";
import CrewChart from "@/app/insights/CrewChart";
import TopDestinations from "@/app/insights/TopDestinations";
import AgencySuccessChart from "@/app/insights/AgencySuccessChart";
import RiskDistributionChart from "@/app/insights/RiskDistributionChart";
import QuickInsights from "@/app/insights/QuickInsights";

type Mission = {
  mission_name: string;
  agency: string;
  destination: string;
  mission_category: string;
  crew_type: string;
  duration: number;
  success_probability: number;
  risk_score: number;
  recommendation: string;
};

export default function InsightsPage() {
  const [missions, setMissions] = useState<Mission[]>([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/history")
      .then((res) => {
        if (!res.ok) {
          throw new Error("Failed to fetch missions");
        }

        return res.json();
      })
      .then((data) => {
        setMissions(data);
      })
      .catch((error) => {
        console.error(error);
      });
  }, []);

  const total = missions.length;

  const success = missions.filter(
    (mission) => mission.success_probability >= 70
  ).length;

  const failed = missions.filter(
    (mission) => mission.success_probability < 70
  ).length;

  const average =
    total === 0
      ? 0
      : Math.round(
          missions.reduce(
            (sum, mission) =>
              sum + mission.success_probability,
            0
          ) / total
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

     <div className="space-y-6">

  <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
    <AgencyChart missions={missions} />

    <AgencySuccessChart missions={missions} />
  </div>


  <div className="grid grid-cols-1 xl:grid-cols-5 gap-6 items-stretch">

  <div className="xl:col-span-3">
    <CategoryChart missions={missions} />
  </div>

  <div className="xl:col-span-2 grid gap-6">
    <TopDestinations missions={missions} />

    <QuickInsights missions={missions} />
  </div>

</div>


  <div className="grid grid-cols-1 xl:grid-cols-2 gap-6">
    <CrewChart missions={missions} />

    <RiskDistributionChart missions={missions} />
  </div>

</div>
    </div>
  );
}