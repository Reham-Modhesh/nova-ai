"use client";

type Mission = {
  agency: string;
  mission_category: string;
  crew_type: string;
  success_probability: number;
};

type Props = {
  missions: Mission[];
};

function getMostFrequent(values: string[]) {
  const counts: Record<string, number> = {};

  values.forEach((value) => {
    const cleanValue = value?.trim();

    if (!cleanValue) return;

    counts[cleanValue] = (counts[cleanValue] || 0) + 1;
  });

  const sorted = Object.entries(counts).sort(
    (a, b) => b[1] - a[1]
  );

  return sorted[0]?.[0] ?? "No data";
}

export default function QuickInsights({ missions }: Props) {
  const agencyStats: Record<
    string,
    {
      totalSuccess: number;
      count: number;
    }
  > = {};

  missions.forEach((mission) => {
    const agency = mission.agency?.trim();

    if (!agency) return;

    if (!agencyStats[agency]) {
      agencyStats[agency] = {
        totalSuccess: 0,
        count: 0,
      };
    }

    agencyStats[agency].totalSuccess +=
      mission.success_probability;

    agencyStats[agency].count += 1;
  });

  const bestAgency =
    Object.entries(agencyStats)
      .map(([agency, stats]) => ({
        agency,
        average:
          stats.totalSuccess / stats.count,
      }))
      .sort((a, b) => b.average - a.average)[0]
      ?.agency ?? "No data";

  const topCategory = getMostFrequent(
    missions.map((mission) => mission.mission_category)
  );

  const topCrewType = getMostFrequent(
    missions.map((mission) => mission.crew_type)
  );

  const insights = [
    {
      label: "Top Predicted Agency",
      value: bestAgency,
    },
    {
      label: "Most Used Category",
      value: topCategory,
    },
    {
      label: "Most Common Crew Type",
      value: topCrewType,
    },
  ];

  return (
    <div className="h-full rounded-2xl border border-white/10 bg-white/5 p-6 backdrop-blur-xl">
      <div className="mb-5">
        <h2 className="text-xl font-bold">
          Quick Insights
        </h2>

        <p className="mt-2 text-sm text-slate-400">
          Key patterns from analyzed missions.
        </p>
      </div>

      <div className="space-y-3">
        {insights.map((insight) => (
          <div
            key={insight.label}
            className="flex items-center justify-between gap-4 rounded-xl border border-white/5 bg-white/[0.03] px-4 py-4"
          >
            <span className="text-sm text-slate-400">
              {insight.label}
            </span>

            <span className="text-right font-semibold text-slate-100">
              {insight.value}
            </span>
          </div>
        ))}
      </div>
    </div>
  );
}