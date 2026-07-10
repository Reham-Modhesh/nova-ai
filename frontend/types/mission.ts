export interface MissionRequest {
  mission_name: string;
  agency: string;
  destination: string;
  mission_category: string;
  crew_type: string;
  duration: number;
}

export interface MissionResult {
  success_probability: number;
  risk_score: number;
  recommendation: string;
}