import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))

model = joblib.load(
    os.path.join(BASE_DIR, "models", "mission_model.pkl")
)


def predict(
    mission_name: str,
    agency: str,
    destination: str,
    mission_category: str,
    crew_type: str,
    duration: int,
):

    X = pd.DataFrame(
        [{
            
            "Agency": agency,
            "Destination": destination,
            "Mission_Category": mission_category,
            "Crew_Type": crew_type,
            "Duration": duration,
        }]
    )

    prediction = model.predict(X)[0]

    probability = model.predict_proba(X)[0][1]

    success = round(probability * 100, 2)

    risk = round(1 - probability, 2)

    if prediction == 1:
        recommendation = "Mission has a high probability of success."
    else:
        recommendation = "Mission has a high risk of failure."

    return {
        "success_probability": success,
        "risk_score": risk,
        "recommendation": recommendation,
    } 



