"use client";

import {
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
  Tooltip,
  Legend,
} from "recharts";

type Mission = {
  risk_score: number;
};

type Props = {
  missions: Mission[];
};

const COLORS = ["#22c55e", "#eab308", "#ef4444"];

export default function RiskDistributionChart({
  missions,
}: Props) {
  const lowRisk = missions.filter(
    (mission) => mission.risk_score < 0.4
  ).length;

  const mediumRisk = missions.filter(
    (mission) =>
      mission.risk_score >= 0.4 &&
      mission.risk_score < 0.7
  ).length;

  const highRisk = missions.filter(
    (mission) => mission.risk_score >= 0.7
  ).length;

  const data = [
    {
      name: "Low Risk",
      value: lowRisk,
    },
    {
      name: "Medium Risk",
      value: mediumRisk,
    },
    {
      name: "High Risk",
      value: highRisk,
    },
  ].filter((item) => item.value > 0);

  return (
    <div className="rounded-2xl bg-white/5 border border-white/10 p-6">
      <div className="mb-6">
        <h2 className="text-2xl font-bold">
          Risk Distribution
        </h2>

        <p className="mt-2 text-sm text-slate-400">
          Distribution of analyzed missions by predicted risk level.
        </p>
      </div>

      {data.length === 0 ? (
        <p className="text-slate-400">
          No risk data available yet.
        </p>
      ) : (
        <ResponsiveContainer width="100%" height={350}>
          <PieChart>
            <Pie
              data={data}
              dataKey="value"
              nameKey="name"
              cx="50%"
              cy="50%"
              innerRadius={75}
              outerRadius={120}
              paddingAngle={4}
              label={({ name, percent }) =>
                `${name} ${((percent ?? 0) * 100).toFixed(0)}%`
              }
            >
              {data.map((entry, index) => (
                <Cell
                  key={entry.name}
                  fill={COLORS[index % COLORS.length]}
                />
              ))}
            </Pie>

            <Tooltip />

            <Legend />
          </PieChart>
        </ResponsiveContainer>
      )}
    </div>
  );
}