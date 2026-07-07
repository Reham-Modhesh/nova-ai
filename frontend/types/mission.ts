export interface MissionResult {
  success_probability: number;
  risk_score: number;
  recommendation: string;
}

export interface MissionRequest {
  mission_name: string;
  destination: string;
  duration: number;
}