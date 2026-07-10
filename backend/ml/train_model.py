import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# ======================================
# Load Dataset
# ======================================

df = pd.read_csv("ml/Space_Missions_Dataset.csv")

print("Dataset Shape:", df.shape)

# ======================================
# Keep only needed columns
# ======================================

df = df[
    [
        "Agency",
        "Destination",
        "Mission_Category",
        "Crew_Type",
        "Duration",
        "Status",
    ]
]

# ======================================
# Keep only Success & Failed missions
# ======================================

df = df[df["Status"].isin(["Success", "Failed"])]

# ======================================
# Convert target to binary
# Success = 1
# Failed = 0
# ======================================

df["Status"] = df["Status"].map({
    "Failed": 0,
    "Success": 1
})

# ======================================
# Clean Duration
# ======================================

df["Duration"] = (
    df["Duration"]
    .astype(str)
    .str.replace("years", "", regex=False)
    .str.replace("year", "", regex=False)
    .str.replace("days", "", regex=False)
    .str.replace("day", "", regex=False)
    .str.strip()
)

df["Duration"] = pd.to_numeric(
    df["Duration"],
    errors="coerce"
)

# ======================================
# Split Features / Target
# ======================================

X = df.drop(columns=["Status"])
y = df["Status"]

# ======================================
# Feature Types
# ======================================

categorical_features = [
    "Agency",
    "Destination",
    "Mission_Category",
    "Crew_Type",
]

numeric_features = [
    "Duration",
]

# ======================================
# Preprocessing
# ======================================

preprocessor = ColumnTransformer(
    transformers=[
        (
            "cat",
            Pipeline(
                steps=[
                    (
                        "imputer",
                        SimpleImputer(strategy="most_frequent"),
                    ),
                    (
                        "onehot",
                        OneHotEncoder(handle_unknown="ignore"),
                    ),
                ]
            ),
            categorical_features,
        ),
        (
            "num",
            Pipeline(
                steps=[
                    (
                        "imputer",
                        SimpleImputer(strategy="median"),
                    )
                ]
            ),
            numeric_features,
        ),
    ]
)

# ======================================
# Model
# ======================================

model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "classifier",
            RandomForestClassifier(
                n_estimators=300,
                random_state=42,
            ),
        ),
    ]
)

# ======================================
# Train / Test Split
# ======================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# ======================================
# Train
# ======================================

model.fit(X_train, y_train)

# ======================================
# Evaluate
# ======================================

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("\nAccuracy:", round(accuracy, 4))

print("\nClassification Report:\n")
print(classification_report(y_test, predictions))

# ======================================
# Save Model
# ======================================

joblib.dump(model, "models/mission_model.pkl")

print("\n✅ Model saved successfully.")