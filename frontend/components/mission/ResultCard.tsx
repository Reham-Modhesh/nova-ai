"use client";

import {
  CheckCircle2,
  TriangleAlert,
  Activity,
  Gauge,
  BrainCircuit,
  Database,
  History,
  EyeOff,
} from "lucide-react";

type Props = {
  successProbability: number;
  riskScore: number;

  riskLevel: string;
  predictedOutcome: string;
  decisionThreshold: number;

  recommendation: string;

  reliabilityLevel: string;
  evidenceScore: number;
  unseenFields: string[];

  extrapolationLevel: string;
  yearsBeyondTraining: number;
};

export default function ResultCard({
  successProbability,
  riskScore,
  riskLevel,
  predictedOutcome,
  decisionThreshold,
  recommendation,
  reliabilityLevel,
  evidenceScore,
  unseenFields,
  extrapolationLevel,
  yearsBeyondTraining,
}: Props) {
  const riskStyle =
    riskLevel === "Low"
      ? "border-emerald-500/20 bg-emerald-500/10 text-emerald-400"
      : riskLevel === "Moderate"
      ? "border-amber-500/20 bg-amber-500/10 text-amber-400"
      : "border-red-500/20 bg-red-500/10 text-red-400";

  const reliabilityStyle =
    reliabilityLevel === "High"
      ? "border-emerald-500/20 bg-emerald-500/10 text-emerald-400"
      : reliabilityLevel === "Medium"
      ? "border-amber-500/20 bg-amber-500/10 text-amber-400"
      : "border-red-500/20 bg-red-500/10 text-red-400";

  const historicalSupport =
    evidenceScore >= 8
      ? "Strong"
      : evidenceScore >= 4
      ? "Limited"
      : "Very Limited";

  const formatField = (field: string) =>
    field
      .split("_")
      .map(
        (word) =>
          word.charAt(0).toUpperCase() + word.slice(1)
      )
      .join(" ");

  return (
    <div className="rounded-2xl border border-white/10 bg-white/[0.035] p-8 shadow-2xl backdrop-blur-xl">

      {/* HEADER */}

      <div className="flex items-start justify-between gap-6">

        <div>
          <p className="text-sm font-semibold tracking-[0.28em] text-blue-400">
            ANALYSIS RESULT
          </p>

          <h2 className="mt-3 text-2xl font-bold">
            Historical Launch Risk Assessment
          </h2>
        </div>

        <div
          className={`rounded-full border px-4 py-2 text-sm font-semibold ${riskStyle}`}
        >
          {riskLevel} Risk
        </div>

      </div>


      <div className="my-8 border-t border-white/10" />


      {/* MAIN METRICS */}

      <div className="grid gap-4 md:grid-cols-2">

        <MetricCard
          icon={<CheckCircle2 className="text-blue-400" size={21} />}
          title="Success Probability"
          value={`${successProbability.toFixed(2)}%`}
        />

        <MetricCard
          icon={<TriangleAlert className="text-amber-400" size={21} />}
          title="Estimated Risk"
          value={`${riskScore.toFixed(2)}%`}
        />

        <MetricCard
          icon={<Activity className="text-cyan-400" size={21} />}
          title="Model Decision"
          value={predictedOutcome}
        />

        <MetricCard
          icon={<Gauge className="text-violet-400" size={21} />}
          title="Decision Threshold"
          value={`${decisionThreshold.toFixed(2)}%`}
        />

      </div>


      {/* RECOMMENDATION */}

      <div className="mt-6 rounded-2xl border border-blue-500/20 bg-blue-500/[0.07] p-5">

        <div className="flex items-center gap-3">
          <BrainCircuit className="text-blue-400" size={21} />

          <h3 className="font-semibold">
            Model Recommendation
          </h3>
        </div>

        <p className="mt-3 pl-8 text-sm leading-7 text-slate-400">
          {recommendation}
        </p>

      </div>


      {/* DATA RELIABILITY */}

      <div className="mt-6 rounded-2xl border border-white/10 bg-black/10 p-5">

        <div className="flex flex-wrap items-center justify-between gap-4">

          <div className="flex items-center gap-3">
            <Database className="text-cyan-400" size={21} />

            <div>
              <h3 className="font-semibold">
                Data Reliability
              </h3>

              <p className="mt-1 text-xs text-slate-500">
                Historical evidence supporting this estimate.
              </p>
            </div>
          </div>

          <div
            className={`rounded-full border px-4 py-2 text-sm font-semibold ${reliabilityStyle}`}
          >
            {reliabilityLevel}
          </div>

        </div>


        <div className="mt-5 grid gap-4 md:grid-cols-3">

          <ReliabilityMetric
            icon={<Database size={18} className="text-blue-400" />}
            title="Evidence Score"
            value={`${evidenceScore} / 10`}
          />

          <ReliabilityMetric
            icon={<History size={18} className="text-cyan-400" />}
            title="Historical Support"
            value={historicalSupport}
          />

          <ReliabilityMetric
            icon={<Gauge size={18} className="text-violet-400" />}
            title="Extrapolation"
            value={extrapolationLevel}
          />

        </div>


        {yearsBeyondTraining > 0 && (

          <p className="mt-4 text-xs leading-6 text-slate-500">
            Launch date is approximately{" "}
            <span className="font-semibold text-slate-300">
              {yearsBeyondTraining.toFixed(2)} years
            </span>{" "}
            beyond the historical training data.
          </p>

        )}


        {unseenFields.length > 0 && (

          <div className="mt-5 border-t border-white/10 pt-5">

            <div className="flex items-start gap-3">

              <EyeOff
                size={18}
                className="mt-0.5 shrink-0 text-amber-400"
              />

              <div>

                <p className="text-sm font-semibold">
                  Unseen Inputs
                </p>

                <p className="mt-2 text-sm leading-6 text-slate-400">
                  {unseenFields
                    .map(formatField)
                    .join(", ")}
                </p>

              </div>

            </div>

          </div>

        )}

      </div>


      {/* FOOTER */}

      <div className="mt-5 flex flex-wrap justify-between gap-3 text-xs text-slate-500">

        <span>
          Model: Random Forest
        </span>

        <span>
          Historical risk estimate — not a deterministic prediction.
        </span>

      </div>

    </div>
  );
}


function MetricCard({
  icon,
  title,
  value,
}: {
  icon: React.ReactNode;
  title: string;
  value: string;
}) {
  return (
    <div className="rounded-2xl border border-white/10 bg-black/10 p-5">

      <div className="flex items-center gap-3 text-sm text-slate-400">
        {icon}
        {title}
      </div>

      <p className="mt-4 text-3xl font-bold">
        {value}
      </p>

    </div>
  );
}


function ReliabilityMetric({
  icon,
  title,
  value,
}: {
  icon: React.ReactNode;
  title: string;
  value: string;
}) {
  return (
    <div className="rounded-xl border border-white/10 bg-white/[0.025] p-4">

      <div className="flex items-center gap-2 text-xs text-slate-500">
        {icon}
        {title}
      </div>

      <p className="mt-3 font-semibold">
        {value}
      </p>

    </div>
  );
}