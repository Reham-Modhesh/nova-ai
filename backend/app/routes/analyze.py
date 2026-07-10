from fastapi import APIRouter

from app.schemas.mission import MissionRequest
from app.services.prediction_service import predict
from app.services.storage_service import save_mission

router = APIRouter()


@router.post("/analyze")
def analyze(data: MissionRequest):

    result = predict(
        mission_name=data.mission_name,
        agency=data.agency,
        destination=data.destination,
        mission_category=data.mission_category,
        crew_type=data.crew_type,
        duration=data.duration,
    )

    save_mission(data, result)

    return result