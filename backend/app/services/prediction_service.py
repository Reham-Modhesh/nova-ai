import os
import joblib
import pandas as pd
from app.database.database import SessionLocal
from app.models.mission import Mission

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

model = joblib.load(
    os.path.join(BASE_DIR, "models", "mission_model.pkl")
)

encoder = joblib.load(
    os.path.join(BASE_DIR, "models", "label_encoder.pkl")
)


def predict(mission_name: str, destination: str, duration: int):

    if destination not in encoder.classes_:
        return {
            "success_probability": 50,
            "risk_score": 0.5,
            "recommendation": "Unknown destination."
        }

    destination_encoded = encoder.transform([destination])[0]

    X = pd.DataFrame([{
        "destination": destination_encoded,
        "duration": duration
    }])

    prediction = model.predict(X)[0]
    probability = model.predict_proba(X)[0][1]

    risk = round(1 - probability, 2)

    recommendation = (
        "Mission looks promising."
        if prediction == 1
        else "Mission is considered risky."
    )

    

    success = round(probability * 100, 2)

    db = SessionLocal()

    mission = Mission(
    mission_name=mission_name,
    destination=destination,
    duration=duration,
    success_probability=success,
    risk_score=risk,
    recommendation=recommendation,
)
    
    db.add(mission)
    db.commit()
    db.close()

    return {
    "success_probability": success,
    "risk_score": risk,
    "recommendation": recommendation,
}

    



