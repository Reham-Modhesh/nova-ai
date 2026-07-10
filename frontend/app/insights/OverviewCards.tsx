type Props = {
  total: number;
  success: number;
  failed: number;
  average: number;
};

export default function OverviewCards({
  total,
  success,
  failed,
  average,
}: Props) {
  const cards = [
    {
      title: "Total Missions",
      value: total,
    },
    {
      title: "Successful Missions",
      value: success,
    },
    {
      title: "Failed Missions",
      value: failed,
    },
    {
      title: "Average Success",
      value: `${average}%`,
    },
  ];

  return (
    <div className="grid gap-6 md:grid-cols-2 xl:grid-cols-4 mb-10">
      {cards.map((card) => (
        <div
          key={card.title}
          className="rounded-2xl bg-white/5 border border-white/10 backdrop-blur-xl p-6"
        >
          <p className="text-slate-400 text-sm">
            {card.title}
          </p>

          <h2 className="text-4xl font-bold mt-3">
            {card.value}
          </h2>
        </div>
      ))}
    </div>
  );
}