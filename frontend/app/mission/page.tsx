"use client";

import { useState } from "react";

import {
  analyzeLaunch,
  LaunchAnalysisResult,
} from "@/lib/api";

import MissionForm from "@/components/mission/MissionForm";
import ResultCard from "@/components/mission/ResultCard";

export default function MissionPage() {
  const [organisation, setOrganisation] = useState("");
  const [rocketName, setRocketName] = useState("");
  const [location, setLocation] = useState("");
  const [launchDate, setLaunchDate] = useState("");
  const [price, setPrice] = useState("");

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [result, setResult] =
    useState<LaunchAnalysisResult | null>(null);

  async function handleAnalyze() {
    setError("");
    setResult(null);

    if (
      !organisation.trim() ||
      !rocketName.trim() ||
      !location.trim() ||
      !launchDate
    ) {
      setError(
        "Please complete all required launch information."
      );

      return;
    }

    const numericPrice =
      price.trim() === ""
        ? null
        : Number(price);

    if (
      numericPrice !== null &&
      (!Number.isFinite(numericPrice) || numericPrice < 0)
    ) {
      setError(
        "Please enter a valid non-negative launch price."
      );

      return;
    }

    try {
      setLoading(true);

      const data = await analyzeLaunch({
        organisation: organisation.trim(),
        rocket_name: rocketName.trim(),
        location: location.trim(),
        launch_date: launchDate,
        price: numericPrice,
      });

      setResult(data);
    } catch (error) {
      console.error(error);

      setError(
        error instanceof Error
          ? error.message
          : "Launch analysis failed."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="mx-auto max-w-5xl px-6 py-12">
      <div className="mx-auto max-w-3xl text-center">
        <p className="text-sm font-medium uppercase tracking-[0.3em] text-blue-400">
          Historical Launch Intelligence
        </p>

        <h1 className="mt-4 text-4xl font-bold tracking-tight md:text-5xl">
          Launch Risk Analysis
        </h1>

        <p className="mx-auto mt-4 max-w-2xl leading-7 text-slate-400">
          Analyze historical launch patterns using machine
          learning to estimate launch success probability
          and identify elevated launch risk.
        </p>
      </div>

      <div className="mx-auto mt-12 max-w-3xl">
        <MissionForm
          organisation={organisation}
          rocketName={rocketName}
          location={location}
          launchDate={launchDate}
          price={price}
          loading={loading}
          setOrganisation={setOrganisation}
          setRocketName={setRocketName}
          setLocation={setLocation}
          setLaunchDate={setLaunchDate}
          setPrice={setPrice}
          onAnalyze={handleAnalyze}
        />

        {error && (
          <div className="mt-6 rounded-xl border border-red-500/20 bg-red-500/10 px-5 py-4 text-sm text-red-300">
            {error}
          </div>
        )}

        {result && (
          <div className="mt-8">
            <ResultCard
  successProbability={result.success_probability}
  riskScore={result.risk_score}
  riskLevel={result.risk_level}
  predictedOutcome={result.predicted_outcome}
  decisionThreshold={result.decision_threshold}
  recommendation={result.recommendation}

  reliabilityLevel={result.data_reliability}

  evidenceScore={result.evidence_score}

  unseenFields={result.unseen_fields}

  extrapolationLevel={result.extrapolation.level}

  yearsBeyondTraining={
    result.extrapolation.years_beyond_training
  }
/>
          </div>
        )}
      </div>
    </div>
  );
}