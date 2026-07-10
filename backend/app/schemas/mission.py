from pydantic import BaseModel


class MissionRequest(BaseModel):
    mission_name: str
    agency: str
    destination: str
    mission_category: str
    crew_type: str
    duration: int


class MissionResponse(BaseModel):
    success_probability: float
    risk_score: float
    recommendation: str