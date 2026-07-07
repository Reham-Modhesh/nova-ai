"use client";

import { useEffect, useState } from "react";

type Stats = {
  total_missions: number;
  average_success: number;
  average_risk: number;
};

export default function Stats() {
  const [stats, setStats] = useState<Stats | null>(null);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/stats")
      .then((res) => res.json())
      .then(setStats);
  }, []);

  if (!stats) return null;

  return (
    <section className="py-20 bg-slate-950 text-white">
      <div className="max-w-6xl mx-auto grid md:grid-cols-3 gap-6">

        <div className="bg-slate-800 rounded-xl p-8 text-center">
          <h3 className="text-4xl font-bold">
            {stats.total_missions}
          </h3>

          <p className="text-gray-400 mt-2">
            Total Missions
          </p>
        </div>

        <div className="bg-slate-800 rounded-xl p-8 text-center">
          <h3 className="text-4xl font-bold text-green-400">
            {stats.average_success}%
          </h3>

          <p className="text-gray-400 mt-2">
            Average Success
          </p>
        </div>

        <div className="bg-slate-800 rounded-xl p-8 text-center">
          <h3 className="text-4xl font-bold text-red-400">
            {stats.average_risk}
          </h3>

          <p className="text-gray-400 mt-2">
            Average Risk
          </p>
        </div>

      </div>
    </section>
  );
}