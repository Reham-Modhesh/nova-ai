"use client";

import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

interface Mission {
  mission_name: string;
  success_probability: number;
}

export default function SuccessChart({
  missions,
}: {
  missions: Mission[];
}) {
  return (
    <div className="bg-white/5 backdrop-blur-md rounded-2xl p-6 shadow-xl">

      <h2 className="text-2xl font-bold mb-6 text-white">
        Mission Success Trend
      </h2>

      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={missions}>

          <CartesianGrid strokeDasharray="3 3" />

          <XAxis dataKey="mission_name" />

          <YAxis domain={[0, 100]} />

          <Tooltip />

          <Line
            type="monotone"
            dataKey="success_probability"
            stroke="#3b82f6"
            strokeWidth={3}
          />

        </LineChart>
      </ResponsiveContainer>

    </div>
  );
}