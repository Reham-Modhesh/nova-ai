from app.database.database import SessionLocal
from app.models.mission import Mission


def save_mission(data, result):
    db = SessionLocal()

    try:
        mission = Mission(
            mission_name=data.mission_name,
            agency=data.agency,
            destination=data.destination,
            mission_category=data.mission_category,
            crew_type=data.crew_type,
            duration=data.duration,
            success_probability=result["success_probability"],
            risk_score=result["risk_score"],
            recommendation=result["recommendation"],
        )

        db.add(mission)
        db.commit()
        db.refresh(mission)

        print(f"Mission saved successfully with ID: {mission.id}")

    except Exception as error:
        db.rollback()
        print(f"Error saving mission: {error}")
        raise

    finally:
        db.close()