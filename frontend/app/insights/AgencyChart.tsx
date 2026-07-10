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

export default function AgencyChart({
  missions,
}: Props) {
  const counts: Record<string, number> = {};

  missions.forEach((m) => {
    counts[m.agency] = (counts[m.agency] || 0) + 1;
  });

  const data = Object.entries(counts).map(([agency, total]) => ({
    agency,
    total,
  }));

  return (
    <div className="rounded-2xl bg-white/5 border border-white/10 p-6 mt-10">

      <h2 className="text-2xl font-bold mb-6">
        Missions by Agency
      </h2>

      <ResponsiveContainer width="100%" height={350}>
        <BarChart data={data}>

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis dataKey="agency" />

          <YAxis />

          <Tooltip />

          <Bar
            dataKey="total"
            radius={[8,8,0,0]}
          />

        </BarChart>
      </ResponsiveContainer>

    </div>
  );
}