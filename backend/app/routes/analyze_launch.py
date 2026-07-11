from fastapi import APIRouter, HTTPException

from app.schemas.launch import LaunchAnalysisRequest
from app.services.launch_prediction_service import predict_launch


router = APIRouter(
    prefix="/analyze-launch",
    tags=["Launch Analysis"],
)


@router.post("")
def analyze_launch(
    data: LaunchAnalysisRequest,
):
    try:
        result = predict_launch(
            organisation=data.organisation,
            rocket_name=data.rocket_name,
            location=data.location,
            launch_date=data.launch_date,
            price=data.price,
        )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error),
        )

    except Exception as error:
        print(
            "Launch analysis error:",
            repr(error),
        )

        raise HTTPException(
            status_code=500,
            detail="Launch analysis failed.",
        )