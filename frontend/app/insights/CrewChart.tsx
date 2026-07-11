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
  crew_type: string;
};

type Props = {
  missions: Mission[];
};

const COLORS = ["#3b82f6", "#06b6d4", "#8b5cf6", "#22c55e"];

export default function CrewChart({ missions }: Props) {
  const counts: Record<string, number> = {};

  missions.forEach((mission) => {
    if (!mission.crew_type) return;

    counts[mission.crew_type] =
      (counts[mission.crew_type] || 0) + 1;
  });

  const data = Object.entries(counts).map(([name, value]) => ({
    name,
    value,
  }));

  return (
    <div className="rounded-2xl bg-white/5 border border-white/10 p-6">
      <h2 className="text-2xl font-bold mb-6">
        Crew Type Distribution
      </h2>

      {data.length === 0 ? (
        <p className="text-slate-400">
          No crew type data available yet.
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
              innerRadius={70}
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