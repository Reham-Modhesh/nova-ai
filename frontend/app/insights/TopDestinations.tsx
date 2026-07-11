"use client";

type Mission = {
  destination: string;
};

type Props = {
  missions: Mission[];
};

export default function TopDestinations({ missions }: Props) {
  const counts: Record<string, number> = {};

  missions.forEach((mission) => {
    const destination = mission.destination?.trim();

    if (!destination) return;

    counts[destination] = (counts[destination] || 0) + 1;
  });

  const data = Object.entries(counts)
    .map(([destination, total]) => ({
      destination,
      total,
    }))
    .sort((a, b) => b.total - a.total)
    .slice(0, 5);

  const totalMissions = missions.filter(
    (mission) => mission.destination?.trim()
  ).length;

  return (
    <div className="rounded-2xl bg-white/5 border border-white/10 p-6">
      <div className="mb-8">
        <h2 className="text-2xl font-bold">
          Top Destinations
        </h2>

        <p className="mt-2 text-sm text-slate-400">
          Most frequently analyzed mission destinations.
        </p>
      </div>

      {data.length === 0 ? (
        <p className="text-slate-400">
          No destination data available yet.
        </p>
      ) : (
        <div className="space-y-6">
          {data.map((item, index) => {
            const percentage =
              totalMissions === 0
                ? 0
                : Math.round(
                    (item.total / totalMissions) * 100
                  );

            return (
              <div key={item.destination}>
                <div className="mb-2 flex items-center justify-between gap-4">
                  <div className="flex items-center gap-3">
                    <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-white/10 text-sm font-semibold">
                      {index + 1}
                    </span>

                    <span className="font-medium">
                      {item.destination}
                    </span>
                  </div>

                  <div className="text-right">
                    <span className="font-semibold">
                      {item.total}
                    </span>

                    <span className="ml-2 text-sm text-slate-400">
                      missions
                    </span>
                  </div>
                </div>

                <div className="h-2 overflow-hidden rounded-full bg-white/10">
                  <div
                    className="h-full rounded-full bg-gradient-to-r from-blue-600 to-cyan-500 transition-all duration-500"
                    style={{
                      width: `${percentage}%`,
                    }}
                  />
                </div>

                <p className="mt-2 text-right text-xs text-slate-500">
                  {percentage}% of analyzed missions
                </p>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}