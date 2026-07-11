"use client";

import {
  ResponsiveContainer,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  Tooltip,
  CartesianGrid,
} from "recharts";

type Mission = {
  agency: string;
};

type Props = {
  missions: Mission[];
};

export default function AgencyChart({ missions }: Props) {
  const counts: Record<string, number> = {};

  missions.forEach((mission) => {
    const agency = mission.agency?.trim();

    if (!agency) return;

    counts[agency] = (counts[agency] || 0) + 1;
  });

  const data = Object.entries(counts)
    .map(([agency, total]) => ({
      agency,
      total,
    }))
    .sort((a, b) => b.total - a.total);

  return (
    <div className="h-full rounded-2xl border border-white/10 bg-white/5 p-6 backdrop-blur-xl">
      <div className="mb-6">
        <h2 className="text-xl font-bold">
          Missions by Agency
        </h2>

        <p className="mt-2 text-sm text-slate-400">
          Number of analyzed missions for each agency.
        </p>
      </div>

      {data.length === 0 ? (
        <p className="text-slate-400">
          No agency data available yet.
        </p>
      ) : (
        <ResponsiveContainer width="100%" height={300}>
          <BarChart
            data={data}
            margin={{
              top: 10,
              right: 10,
              left: -20,
              bottom: 5,
            }}
          >
            <CartesianGrid
              strokeDasharray="3 3"
              stroke="rgba(148, 163, 184, 0.15)"
              vertical={false}
            />

            <XAxis
              dataKey="agency"
              tick={{ fill: "#94a3b8", fontSize: 12 }}
              axisLine={false}
              tickLine={false}
            />

            <YAxis
              allowDecimals={false}
              tick={{ fill: "#94a3b8", fontSize: 12 }}
              axisLine={false}
              tickLine={false}
            />

            <Tooltip
              cursor={{ fill: "rgba(255,255,255,0.04)" }}
              contentStyle={{
                background: "#111827",
                border: "1px solid rgba(255,255,255,0.1)",
                borderRadius: "12px",
              }}
            />

            <Bar
              dataKey="total"
              name="Missions"
              fill="#3b82f6"
              radius={[8, 8, 0, 0]}
              maxBarSize={70}
            />
          </BarChart>
        </ResponsiveContainer>
      )}
    </div>
  );
}