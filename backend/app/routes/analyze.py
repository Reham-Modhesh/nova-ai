from fastapi import APIRouter
from app.schemas.mission import MissionRequest, MissionResponse

router = APIRouter()


@router.post("/analyze", response_model=MissionResponse)
def analyze(data: MissionRequest):

    probability = 92.4
    risk = 0.17

    if risk < 0.3:
        recommendation = "Mission is considered low risk."
    else:
        recommendation = "Mission requires further analysis."

    return MissionResponse(
        success_probability=probability,
        risk_score=risk,
        recommendation=recommendation
    )