const API_URL = "http://127.0.0.1:8000";

import {
  MissionRequest,
  MissionResult,
} from "@/types/mission";


// ============================================================
// MISSION ANALYSIS
// ============================================================

export async function analyzeMission(
  data: MissionRequest
): Promise<MissionResult> {
  const response = await fetch(`${API_URL}/analyze`, {
    method: "POST",

    headers: {
      "Content-Type": "application/json",
    },

    body: JSON.stringify(data),
  });

  if (!response.ok) {
    throw new Error("Failed to analyze mission");
  }

  return response.json();
}


// ============================================================
// LAUNCH ANALYSIS REQUEST
// ============================================================

export type LaunchAnalysisRequest = {
  organisation: string;

  rocket_name: string;

  location: string;

  launch_date: string;

  price: number | null;
};


// ============================================================
// DATA RELIABILITY
// ============================================================

export type LaunchDataReliability = {
  evidence_score: number;

  unseen_fields: string[];

  historical_support?: {
    organisation: number;
    rocket: number;
    launch_site: number;
    launch_center: number;
    country: number;
  };

  extrapolation?: {
    level: string;
    years_beyond_training?: number;
    training_end_date?: string;
  };
};


// ============================================================
// LAUNCH ANALYSIS RESULT
// ============================================================

export type LaunchAnalysisResult = {
  success_probability: number;
  risk_score: number;
  risk_level: string;
  predicted_outcome: string;
  decision_threshold: number;
  recommendation: string;
  model_name: string;
  model_purpose: string;

  data_reliability: string;
  evidence_score: number;
  unseen_fields: string[];

  historical_support: {
    organisation: number;
    rocket: number;
    launch_site: number;
    launch_center: number;
    country: number;
  };

  extrapolation: {
    level: string;
    years_beyond_training: number;
    training_end_date: string;
  };
};

// ============================================================
// ANALYZE LAUNCH
// ============================================================

export async function analyzeLaunch(
  launch: LaunchAnalysisRequest
): Promise<LaunchAnalysisResult> {
  const response = await fetch(
    `${API_URL}/analyze-launch`,
    {
      method: "POST",

      headers: {
        "Content-Type": "application/json",
      },

      body: JSON.stringify(launch),
    }
  );

  if (!response.ok) {
    const errorData = await response
      .json()
      .catch(() => null);

    throw new Error(
      errorData?.detail ||
        "Launch analysis failed."
    );
  }

  const data: LaunchAnalysisResult =
    await response.json();

  return data;
}