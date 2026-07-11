import os
import json
import joblib
import pandas as pd
import numpy as np

from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score,
)

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from sklearn.ensemble import (
    RandomForestClassifier,
    GradientBoostingClassifier,
)

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    classification_report,
    confusion_matrix,
    roc_auc_score,
    f1_score,
    precision_score,
    recall_score,
)


# ============================================================
# Paths
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATASET_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "Space_Missions_Dataset.csv",
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models",
)

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "mission_model.pkl",
)

METADATA_PATH = os.path.join(
    MODEL_DIR,
    "model_metadata.json",
)

os.makedirs(MODEL_DIR, exist_ok=True)


# ============================================================
# Duration Parser
# ============================================================

def duration_to_days(value):
    """
    Convert duration values to days.

    Examples:
    11.1 years -> approximately 4054 days
    2 years    -> 730 days
    120 days   -> 120 days
    Ongoing    -> NaN
    NaN        -> NaN
    """

    if pd.isna(value):
        return np.nan

    text = str(value).strip().lower()

    if text in {
        "",
        "nan",
        "none",
        "ongoing",
        "unknown",
        "n/a",
        "na",
        "tbd",
    }:
        return np.nan

    try:
        if "year" in text:
            number = (
                text
                .replace("years", "")
                .replace("year", "")
                .strip()
            )

            return float(number) * 365.25

        if "day" in text:
            number = (
                text
                .replace("days", "")
                .replace("day", "")
                .strip()
            )

            return float(number)

        # If no unit exists, keep numeric value as-is.
        # This assumes unitless values in the dataset are already days.
        return float(text)

    except (ValueError, TypeError):
        return np.nan


# ============================================================
# Load Dataset
# ============================================================

df = pd.read_csv(DATASET_PATH)

print("=" * 65)
print("NOVA AI - MODEL TRAINING & EVALUATION")
print("=" * 65)

print("\nOriginal Dataset Shape:")
print(df.shape)

print("\nOriginal Status Distribution:")
print(df["Status"].value_counts(dropna=False))


# ============================================================
# Keep Required Columns
# ============================================================

required_columns = [
    "Agency",
    "Destination",
    "Mission_Category",
    "Crew_Type",
    "Duration",
    "Status",
]

missing_columns = [
    column
    for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Missing required columns: {missing_columns}"
    )

df = df[required_columns].copy()


# ============================================================
# Keep Completed Binary Outcomes
# ============================================================

df = df[
    df["Status"].isin(
        [
            "Success",
            "Failed",
        ]
    )
].copy()


# ============================================================
# Convert Target
# ============================================================

df["Status"] = df["Status"].map(
    {
        "Failed": 0,
        "Success": 1,
    }
)


# ============================================================
# Convert Duration to Days
# ============================================================

df["Duration"] = df["Duration"].apply(duration_to_days)


# ============================================================
# Remove Exact Duplicate Rows
# ============================================================

before_duplicates = len(df)

df = df.drop_duplicates()

removed_duplicates = before_duplicates - len(df)

print("\nRemoved Exact Duplicates:")
print(removed_duplicates)


# ============================================================
# Dataset Diagnostics
# ============================================================

print("\nBinary Dataset Shape:")
print(df.shape)

print("\nTarget Distribution:")
print(df["Status"].value_counts())

print("\nTarget Distribution (%):")
print(
    (
        df["Status"]
        .value_counts(normalize=True)
        .sort_index()
        * 100
    ).round(2)
)


valid_duration = df["Duration"].dropna()

if valid_duration.empty:
    raise ValueError(
        "No valid Duration values remained after conversion."
    )


duration_min = float(valid_duration.min())
duration_max = float(valid_duration.max())
duration_median = float(valid_duration.median())
duration_mean = float(valid_duration.mean())

print("\nDuration Statistics (Days):")
print(valid_duration.describe())

print("\nMissing Values:")
print(df.isnull().sum())


# ============================================================
# Features / Target
# ============================================================

X = df.drop(columns=["Status"])

y = df["Status"]


# ============================================================
# Baseline
# ============================================================

majority_class_accuracy = y.value_counts(
    normalize=True
).max()

print("\nMajority-Class Baseline Accuracy:")
print(round(majority_class_accuracy, 4))


# ============================================================
# Feature Types
# ============================================================

categorical_features = [
    "Agency",
    "Destination",
    "Mission_Category",
    "Crew_Type",
]

numeric_features = [
    "Duration",
]


# ============================================================
# Preprocessing
# ============================================================

categorical_pipeline = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(
                strategy="most_frequent"
            ),
        ),
        (
            "onehot",
            OneHotEncoder(
                handle_unknown="ignore"
            ),
        ),
    ]
)


numeric_pipeline = Pipeline(
    steps=[
        (
            "imputer",
            SimpleImputer(
                strategy="median"
            ),
        ),
        (
            "scaler",
            StandardScaler(),
        ),
    ]
)


preprocessor = ColumnTransformer(
    transformers=[
        (
            "categorical",
            categorical_pipeline,
            categorical_features,
        ),
        (
            "numeric",
            numeric_pipeline,
            numeric_features,
        ),
    ]
)


# ============================================================
# Models
# ============================================================

models = {
    "Random Forest": RandomForestClassifier(
        n_estimators=500,
        max_depth=None,
        min_samples_split=5,
        min_samples_leaf=2,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1,
    ),

    "Logistic Regression": LogisticRegression(
        max_iter=3000,
        class_weight="balanced",
        random_state=42,
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=300,
        learning_rate=0.05,
        max_depth=3,
        random_state=42,
    ),
}


# ============================================================
# Train / Test Split
# ============================================================

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y,
)


print("\nTrain Shape:")
print(X_train.shape)

print("\nTest Shape:")
print(X_test.shape)


# ============================================================
# Cross Validation
# ============================================================

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42,
)


# ============================================================
# Train and Evaluate Models
# ============================================================

results = []

trained_models = {}


for model_name, classifier in models.items():

    print("\n")
    print("=" * 65)
    print(model_name.upper())
    print("=" * 65)

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",
                preprocessor,
            ),
            (
                "classifier",
                classifier,
            ),
        ]
    )


    # --------------------------------------------------------
    # Train
    # --------------------------------------------------------

    pipeline.fit(
        X_train,
        y_train,
    )


    # --------------------------------------------------------
    # Predictions
    # --------------------------------------------------------

    train_predictions = pipeline.predict(
        X_train
    )

    test_predictions = pipeline.predict(
        X_test
    )

    test_probabilities = pipeline.predict_proba(
        X_test
    )[:, 1]


    # --------------------------------------------------------
    # Metrics
    # --------------------------------------------------------

    train_accuracy = accuracy_score(
        y_train,
        train_predictions,
    )

    test_accuracy = accuracy_score(
        y_test,
        test_predictions,
    )

    balanced_accuracy = balanced_accuracy_score(
        y_test,
        test_predictions,
    )

    roc_auc = roc_auc_score(
        y_test,
        test_probabilities,
    )

    f1 = f1_score(
        y_test,
        test_predictions,
    )

    precision = precision_score(
        y_test,
        test_predictions,
        zero_division=0,
    )

    recall = recall_score(
        y_test,
        test_predictions,
        zero_division=0,
    )


    # --------------------------------------------------------
    # Cross Validation
    # --------------------------------------------------------

    cv_scores = cross_val_score(
        pipeline,
        X,
        y,
        cv=cv,
        scoring="roc_auc",
        n_jobs=-1,
    )


    # --------------------------------------------------------
    # Print Metrics
    # --------------------------------------------------------

    print(
        "\nTrain Accuracy:",
        round(train_accuracy, 4),
    )

    print(
        "Test Accuracy:",
        round(test_accuracy, 4),
    )

    print(
        "Balanced Accuracy:",
        round(balanced_accuracy, 4),
    )

    print(
        "ROC-AUC:",
        round(roc_auc, 4),
    )

    print(
        "Precision (Success):",
        round(precision, 4),
    )

    print(
        "Recall (Success):",
        round(recall, 4),
    )

    print(
        "F1 Score (Success):",
        round(f1, 4),
    )

    print(
        "Cross Validation ROC-AUC:",
        np.round(cv_scores, 4),
    )

    print(
        "Mean CV ROC-AUC:",
        round(cv_scores.mean(), 4),
    )

    print(
        "CV Standard Deviation:",
        round(cv_scores.std(), 4),
    )


    # --------------------------------------------------------
    # Confusion Matrix
    # --------------------------------------------------------

    print("\nConfusion Matrix:")
    print(
        confusion_matrix(
            y_test,
            test_predictions,
        )
    )


    # --------------------------------------------------------
    # Classification Report
    # --------------------------------------------------------

    print("\nClassification Report:\n")

    print(
        classification_report(
            y_test,
            test_predictions,
            target_names=[
                "Failed",
                "Success",
            ],
            zero_division=0,
        )
    )


    # --------------------------------------------------------
    # Save Results
    # --------------------------------------------------------

    results.append(
        {
            "model": model_name,
            "train_accuracy": train_accuracy,
            "test_accuracy": test_accuracy,
            "balanced_accuracy": balanced_accuracy,
            "roc_auc": roc_auc,
            "precision": precision,
            "recall": recall,
            "f1_score": f1,
            "cv_roc_auc_mean": cv_scores.mean(),
            "cv_roc_auc_std": cv_scores.std(),
        }
    )

    trained_models[model_name] = pipeline


# ============================================================
# Compare Models
# ============================================================

results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by=[
        "roc_auc",
        "balanced_accuracy",
    ],
    ascending=False,
).reset_index(drop=True)


print("\n")
print("=" * 65)
print("MODEL COMPARISON")
print("=" * 65)

print(
    results_df.round(4).to_string(
        index=False
    )
)


# ============================================================
# Select Best Model
# ============================================================

best_model_name = results_df.iloc[0]["model"]

best_model = trained_models[
    best_model_name
]


print("\nBest Model:")
print(best_model_name)


# ============================================================
# Determine Positive-Class Probability Index
# ============================================================

classifier = best_model.named_steps[
    "classifier"
]

class_list = [
    int(value)
    for value in classifier.classes_.tolist()
]

if 1 not in class_list:
    raise ValueError(
        "Success class (1) is missing from model.classes_."
    )

success_class_index = class_list.index(1)


# ============================================================
# Save Model
# ============================================================

joblib.dump(
    best_model,
    MODEL_PATH,
)


# ============================================================
# Save Metadata
# ============================================================

best_row = results_df.iloc[0]

metadata = {
    "model_name": best_model_name,

    "classes": class_list,

    "success_class_label": 1,

    "success_class_index": success_class_index,

    "duration_unit": "days",

    "duration_min_days": round(
        duration_min,
        2,
    ),

    "duration_max_days": round(
        duration_max,
        2,
    ),

    "duration_median_days": round(
        duration_median,
        2,
    ),

    "duration_mean_days": round(
        duration_mean,
        2,
    ),

    "majority_baseline_accuracy": round(
        float(majority_class_accuracy),
        4,
    ),

    "test_accuracy": round(
        float(best_row["test_accuracy"]),
        4,
    ),

    "balanced_accuracy": round(
        float(best_row["balanced_accuracy"]),
        4,
    ),

    "roc_auc": round(
        float(best_row["roc_auc"]),
        4,
    ),

    "precision": round(
        float(best_row["precision"]),
        4,
    ),

    "recall": round(
        float(best_row["recall"]),
        4,
    ),

    "f1_score": round(
        float(best_row["f1_score"]),
        4,
    ),

    "cv_roc_auc_mean": round(
        float(best_row["cv_roc_auc_mean"]),
        4,
    ),

    "cv_roc_auc_std": round(
        float(best_row["cv_roc_auc_std"]),
        4,
    ),
}


with open(
    METADATA_PATH,
    "w",
    encoding="utf-8",
) as file:

    json.dump(
        metadata,
        file,
        indent=4,
    )


# ============================================================
# Final Output
# ============================================================

print("\n")
print("=" * 65)
print("TRAINING COMPLETED")
print("=" * 65)

print("\nSaved Model:")
print(MODEL_PATH)

print("\nSaved Metadata:")
print(METADATA_PATH)

print("\nSelected Model:")
print(best_model_name)

print("\nSuccess Class Index:")
print(success_class_index)

print("\nDuration Training Range:")
print(
    f"{duration_min:.2f} - {duration_max:.2f} days"
)