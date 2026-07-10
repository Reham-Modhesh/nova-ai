from fastapi import APIRouter
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.database.database import SessionLocal
from app.models.mission import Mission

router = APIRouter()


@router.get("/history")
def get_history():
    db: Session = SessionLocal()

    missions = db.query(Mission).all()

    result = []

    for mission in missions:
       result.append({
    "mission_name": mission.mission_name,
    "agency": mission.agency,
    "destination": mission.destination,
    "mission_category": mission.mission_category,
    "crew_type": mission.crew_type,
    "duration": mission.duration,
    "success_probability": mission.success_probability,
    "risk_score": mission.risk_score,
    "recommendation": mission.recommendation,
})

    db.close()
    return result


@router.get("/stats")
def get_stats():
    db: Session = SessionLocal()

    total = db.query(Mission).count()

    avg_success = db.query(
        func.avg(Mission.success_probability)
    ).scalar() or 0

    avg_risk = db.query(
        func.avg(Mission.risk_score)
    ).scalar() or 0

    db.close()

    return {
        "total_missions": total,
        "average_success": round(avg_success, 2),
        "average_risk": round(avg_risk, 2),
    }