from pydantic import BaseModel


class MissionRequest(BaseModel):
    mission_name: str
    destination: str
    duration: int


class MissionResponse(BaseModel):
    success_probability: float
    risk_score: float
    recommendation: str