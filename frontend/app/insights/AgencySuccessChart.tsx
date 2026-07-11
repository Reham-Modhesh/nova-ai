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
  success_probability: number;
};

type Props = {
  missions: Mission[];
};

export default function AgencySuccessChart({ missions }: Props) {
  const agencyStats: Record<
    string,
    {
      totalProbability: number;
      missionCount: number;
    }
  > = {};

  missions.forEach((mission) => {
    const agency = mission.agency?.trim();

    if (!agency) return;

    if (!agencyStats[agency]) {
      agencyStats[agency] = {
        totalProbability: 0,
        missionCount: 0,
      };
    }

    agencyStats[agency].totalProbability +=
      mission.success_probability;

    agencyStats[agency].missionCount += 1;
  });

  const data = Object.entries(agencyStats)
    .map(([agency, stats]) => ({
      agency,
      averageSuccess: Number(
        (
          stats.totalProbability /
          stats.missionCount
        ).toFixed(2)
      ),
    }))
    .sort(
      (a, b) =>
        b.averageSuccess - a.averageSuccess
    );

  return (
    <div className="h-full rounded-2xl border border-white/10 bg-white/5 p-6 backdrop-blur-xl">
      <div className="mb-6">
        <h2 className="text-xl font-bold">
          Average Predicted Success
        </h2>

        <p className="mt-2 text-sm text-slate-400">
          Average AI prediction by agency.
        </p>
      </div>

      {data.length === 0 ? (
        <p className="text-slate-400">
          No prediction data available yet.
        </p>
      ) : (
        <ResponsiveContainer width="100%" height={300}>
          <BarChart
            data={data}
            margin={{
              top: 10,
              right: 10,
              left: -10,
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
              domain={[0, 100]}
              tickFormatter={(value) => `${value}%`}
              tick={{ fill: "#94a3b8", fontSize: 12 }}
              axisLine={false}
              tickLine={false}
            />

            <Tooltip
              cursor={{ fill: "rgba(255,255,255,0.04)" }}
              formatter={(value) => [
                `${Number(value).toFixed(2)}%`,
                "Average Success",
              ]}
              contentStyle={{
                background: "#111827",
                border: "1px solid rgba(255,255,255,0.1)",
                borderRadius: "12px",
              }}
            />

            <Bar
              dataKey="averageSuccess"
              fill="#06b6d4"
              radius={[8, 8, 0, 0]}
              maxBarSize={70}
            />
          </BarChart>
        </ResponsiveContainer>
      )}
    </div>
  );
}