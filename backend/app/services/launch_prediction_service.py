import json
import os

import joblib


from app.services.launch_feature_service import (
    build_launch_features,
    get_launch_input_reliability,
)


# ============================================================
# PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "launch_model.pkl",
)

METADATA_PATH = os.path.join(
    BASE_DIR,
    "models",
    "launch_metadata.json",
)


# ============================================================
# LOAD MODEL
# ============================================================

model = joblib.load(
    MODEL_PATH
)


# ============================================================
# LOAD METADATA
# ============================================================

with open(
    METADATA_PATH,
    "r",
    encoding="utf-8",
) as file:
    metadata = json.load(file)


SUCCESS_THRESHOLD = float(
    metadata["success_threshold"]
)

SUCCESS_CLASS = metadata[
    "success_class"
]


# ============================================================
# SUCCESS CLASS INDEX
# ============================================================

classifier = model.named_steps[
    "classifier"
]

classes = list(
    classifier.classes_
)


if SUCCESS_CLASS not in classes:
    raise ValueError(
        f"Success class {SUCCESS_CLASS} "
        f"not found in model classes: {classes}"
    )


SUCCESS_CLASS_INDEX = classes.index(
    SUCCESS_CLASS
)


# ============================================================
# RISK LEVEL
# ============================================================

def get_risk_level(
    success_probability: float,
):
    if success_probability >= 0.85:
        return "Low"

    if success_probability >= 0.70:
        return "Moderate"

    if success_probability >= SUCCESS_THRESHOLD:
        return "Elevated"

    return "High"


# ============================================================
# RECOMMENDATION
# ============================================================

def get_recommendation(
    success_probability: float,
    risk_level: str,
    reliability: dict,
):
    reliability_level = reliability[
        "reliability_level"
    ]

    extrapolation_level = reliability[
        "extrapolation_level"
    ]


    if risk_level == "Low":
        recommendation = (
            "Historical launch patterns indicate "
            "a relatively low level of launch risk."
        )

    elif risk_level == "Moderate":
        recommendation = (
            "Historical launch patterns indicate "
            "moderate launch risk. Additional review "
            "of launch conditions is advised."
        )

    elif risk_level == "Elevated":
        recommendation = (
            "The estimated launch success probability "
            "is above the model decision threshold, "
            "but historical patterns indicate elevated "
            "risk. Further technical review is recommended."
        )

    else:
        recommendation = (
            "Historical launch patterns indicate a high "
            "level of launch risk. Detailed technical "
            "review and additional risk assessment are "
            "strongly recommended."
        )


    if reliability_level == "Low":
        recommendation += (
            " Historical support for this launch "
            "configuration is limited, so the estimate "
            "should be interpreted with additional caution."
        )


    if extrapolation_level == "Moderate":
        recommendation += (
            " The launch date is several years beyond "
            "the historical data range used by NOVA AI."
        )


    elif extrapolation_level == "High":
        recommendation += (
            " The launch date is far beyond the historical "
            "data range used by NOVA AI, which substantially "
            "limits the reliability of this estimate."
        )


    return recommendation


# ============================================================
# PREDICTION
# ============================================================

def predict_launch(
    organisation: str,
    rocket_name: str,
    location: str,
    launch_date,
    price=None,
):

    # ========================================================
    # BUILD MODEL FEATURES
    # ========================================================

    features = build_launch_features(
        organisation=organisation,
        rocket_name=rocket_name,
        location=location,
        launch_date=launch_date,
        price=price,
    )


    # ========================================================
    # INPUT RELIABILITY
    # ========================================================

    reliability = get_launch_input_reliability(
        organisation=organisation,
        rocket_name=rocket_name,
        location=location,
        launch_date=launch_date,
    )


    # ========================================================
    # KEEP EXACT TRAINING FEATURES
    # ========================================================

    selected_features = metadata[
        "selected_features"
    ]


    missing_features = [
        feature
        for feature in selected_features
        if feature not in features.columns
    ]


    if missing_features:
        raise ValueError(
            "Missing production features: "
            f"{missing_features}"
        )


    features = features[
        selected_features
    ]


    # ========================================================
    # PREDICT PROBABILITY
    # ========================================================

    probabilities = model.predict_proba(
        features
    )[0]


    success_probability = float(
        probabilities[
            SUCCESS_CLASS_INDEX
        ]
    )


    risk_probability = (
        1.0
        - success_probability
    )


    # ========================================================
    # MODEL DECISION
    # ========================================================

    predicted_success = (
        success_probability
        >= SUCCESS_THRESHOLD
    )


    # ========================================================
    # RISK LEVEL
    # ========================================================

    risk_level = get_risk_level(
        success_probability
    )


    # ========================================================
    # RECOMMENDATION
    # ========================================================

    recommendation = get_recommendation(
        success_probability=success_probability,
        risk_level=risk_level,
        reliability=reliability,
    )


    # ========================================================
    # RESPONSE
    # ========================================================

    return {
        "success_probability": round(
            success_probability * 100,
            2,
        ),

        "risk_score": round(
            risk_probability * 100,
            2,
        ),

        "risk_level":
            risk_level,

        "predicted_outcome": (
            "Success"
            if predicted_success
            else "Non-Success"
        ),

        "decision_threshold": round(
            SUCCESS_THRESHOLD * 100,
            2,
        ),

        "recommendation":
            recommendation,

        "model_name":
            metadata["model_name"],

        "model_purpose":
            metadata["model_purpose"],


        # ====================================================
        # DATA RELIABILITY
        # ====================================================

        "data_reliability":
            reliability[
                "reliability_level"
            ],

        "evidence_score":
            reliability[
                "evidence_score"
            ],

        "unseen_fields":
            reliability[
                "unseen_fields"
            ],


        # ====================================================
        # HISTORICAL SUPPORT
        # ====================================================

        "historical_support": {
            "organisation":
                reliability[
                    "agency_history_count"
                ],

            "rocket":
                reliability[
                    "rocket_history_count"
                ],

            "launch_site":
                reliability[
                    "site_history_count"
                ],

            "launch_center":
                reliability[
                    "center_history_count"
                ],

            "country":
                reliability[
                    "country_history_count"
                ],
        },


        # ====================================================
        # EXTRAPOLATION
        # ====================================================

        "extrapolation": {
            "level":
                reliability[
                    "extrapolation_level"
                ],

            "years_beyond_training":
                reliability[
                    "years_beyond_training"
                ],

            "training_end_date":
                reliability[
                    "training_end_date"
                ],
        },
    }