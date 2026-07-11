import os
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    roc_auc_score,
    average_precision_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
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
    "mission_launches.csv",
)


# ============================================================
# Settings
# ============================================================

TEST_SIZE = 0.20

RANDOM_STATE = 42


# ============================================================
# Helper Functions
# ============================================================

def clean_price(value):
    """
    Convert Price values to numeric.

    Examples:
    50.0     -> 50.0
    "1,160"  -> 1160.0
    NaN      -> NaN
    """

    if pd.isna(value):
        return np.nan

    text = str(value).strip()

    if text == "":
        return np.nan

    text = text.replace(",", "")

    try:
        return float(text)

    except (ValueError, TypeError):
        return np.nan


def extract_rocket_name(detail):
    """
    Extract rocket name from Detail.

    Example:

    Falcon 9 Block 5 | Starlink
    ->
    Falcon 9 Block 5
    """

    if pd.isna(detail):
        return "Unknown"

    return str(detail).split("|")[0].strip()


def extract_launch_site(location):
    """
    Extract first part of Location.

    Example:

    LC-39A, Kennedy Space Center, Florida, USA
    ->
    LC-39A
    """

    if pd.isna(location):
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    if not parts:
        return "Unknown"

    return parts[0]


def extract_country(location):
    """
    Extract last part of Location.

    Example:

    LC-39A, Kennedy Space Center, Florida, USA
    ->
    USA
    """

    if pd.isna(location):
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    if not parts:
        return "Unknown"

    return parts[-1]


def print_separator(title):
    print("\n")
    print("=" * 75)
    print(title)
    print("=" * 75)


# ============================================================
# Load Dataset
# ============================================================

df = pd.read_csv(DATASET_PATH)


print_separator(
    "NOVA AI - LAUNCH SUCCESS MODEL TRAINING"
)

print("\nOriginal Dataset Shape:")
print(df.shape)


# ============================================================
# Remove Index Columns
# ============================================================

index_columns = [
    column
    for column in df.columns
    if column.lower().startswith("unnamed")
]

if index_columns:
    df = df.drop(columns=index_columns)


# ============================================================
# Validate Required Columns
# ============================================================

required_columns = [
    "Organisation",
    "Location",
    "Date",
    "Detail",
    "Price",
    "Mission_Status",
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


# ============================================================
# Remove Exact Duplicates
# ============================================================

before_duplicates = len(df)

df = df.drop_duplicates().copy()

removed_duplicates = (
    before_duplicates - len(df)
)

print("\nRemoved Exact Duplicates:")
print(removed_duplicates)


# ============================================================
# Parse Date
# ============================================================

df["Launch_Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce",
    utc=True,
)


invalid_dates = df["Launch_Date"].isna().sum()

print("\nInvalid Dates:")
print(invalid_dates)


# Remove rows without valid dates.
# Temporal evaluation requires reliable dates.

df = df.dropna(
    subset=["Launch_Date"]
).copy()


# ============================================================
# Create Binary Target
# ============================================================

df["Target"] = (
    df["Mission_Status"] == "Success"
).astype(int)


# ============================================================
# Feature Engineering
# ============================================================

df["Rocket_Name"] = (
    df["Detail"]
    .apply(extract_rocket_name)
)

df["Launch_Site"] = (
    df["Location"]
    .apply(extract_launch_site)
)

df["Country"] = (
    df["Location"]
    .apply(extract_country)
)

df["Launch_Year"] = (
    df["Launch_Date"].dt.year
)

df["Launch_Month"] = (
    df["Launch_Date"].dt.month
)

df["Price_Numeric"] = (
    df["Price"]
    .apply(clean_price)
)


# ============================================================
# Sort Chronologically
# ============================================================

df = df.sort_values(
    "Launch_Date"
).reset_index(drop=True)


# ============================================================
# Dataset Diagnostics
# ============================================================

print("\nClean Dataset Shape:")
print(df.shape)


print("\nTarget Distribution:")

print(
    df["Target"]
    .value_counts()
    .rename(
        index={
            0: "Non-Success",
            1: "Success",
        }
    )
)


print("\nTarget Distribution (%):")

print(
    (
        df["Target"]
        .value_counts(normalize=True)
        .sort_index()
        * 100
    ).round(2)
)


print("\nDate Range:")

print(
    df["Launch_Date"].min()
)

print(
    df["Launch_Date"].max()
)


print("\nUnique Organisations:")
print(df["Organisation"].nunique())


print("\nUnique Rockets:")
print(df["Rocket_Name"].nunique())


print("\nUnique Launch Sites:")
print(df["Launch_Site"].nunique())


print("\nUnique Countries:")
print(df["Country"].nunique())


print("\nMissing Price Values:")
print(df["Price_Numeric"].isna().sum())


# ============================================================
# Temporal Train / Test Split
# ============================================================

split_index = int(
    len(df) * (1 - TEST_SIZE)
)

train_df = (
    df.iloc[:split_index]
    .copy()
)

test_df = (
    df.iloc[split_index:]
    .copy()
)


print_separator(
    "TEMPORAL SPLIT"
)


print("\nTrain Shape:")
print(train_df.shape)


print("\nTest Shape:")
print(test_df.shape)


print("\nTrain Date Range:")

print(train_df["Launch_Date"].min())

print(train_df["Launch_Date"].max())


print("\nTest Date Range:")

print(test_df["Launch_Date"].min())

print(test_df["Launch_Date"].max())


print("\nTrain Target Distribution:")

print(
    train_df["Target"]
    .value_counts()
    .rename(
        index={
            0: "Non-Success",
            1: "Success",
        }
    )
)


print("\nTest Target Distribution:")

print(
    test_df["Target"]
    .value_counts()
    .rename(
        index={
            0: "Non-Success",
            1: "Success",
        }
    )
)


# ============================================================
# Test Baseline
# ============================================================

test_baseline_accuracy = (
    test_df["Target"]
    .value_counts(normalize=True)
    .max()
)


print("\nTest Majority Baseline Accuracy:")

print(
    round(
        test_baseline_accuracy,
        4,
    )
)


# ============================================================
# Feature Sets
# ============================================================

feature_sets = {

    "Without Price": {

        "categorical": [
            "Organisation",
            "Rocket_Name",
            "Launch_Site",
            "Country",
        ],

        "numeric": [
            "Launch_Year",
            "Launch_Month",
        ],
    },


    "With Price": {

        "categorical": [
            "Organisation",
            "Rocket_Name",
            "Launch_Site",
            "Country",
        ],

        "numeric": [
            "Launch_Year",
            "Launch_Month",
            "Price_Numeric",
        ],
    },
}


# ============================================================
# Models
# ============================================================

models = {

    "Logistic Regression":

        LogisticRegression(
            max_iter=3000,
            class_weight="balanced",
            random_state=RANDOM_STATE,
        ),


    "Random Forest":

        RandomForestClassifier(
            n_estimators=500,
            min_samples_split=5,
            min_samples_leaf=2,
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),
}


# ============================================================
# Store Results
# ============================================================

results = []


# ============================================================
# Train and Evaluate
# ============================================================

for feature_set_name, feature_config in feature_sets.items():

    print_separator(
        f"FEATURE SET: {feature_set_name}"
    )


    categorical_features = (
        feature_config["categorical"]
    )

    numeric_features = (
        feature_config["numeric"]
    )

    selected_features = (
        categorical_features
        +
        numeric_features
    )


    X_train = train_df[
        selected_features
    ]

    y_train = train_df[
        "Target"
    ]


    X_test = test_df[
        selected_features
    ]

    y_test = test_df[
        "Target"
    ]


    # ========================================================
    # Preprocessing
    # ========================================================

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


    # ========================================================
    # Models Loop
    # ========================================================

    for model_name, classifier in models.items():

        print("\n")
        print("-" * 75)

        print(
            f"{model_name} | {feature_set_name}"
        )

        print("-" * 75)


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


        # ====================================================
        # Train
        # ====================================================

        pipeline.fit(
            X_train,
            y_train,
        )


        # ====================================================
        # Predictions
        # ====================================================

        train_predictions = (
            pipeline.predict(
                X_train
            )
        )

        test_predictions = (
            pipeline.predict(
                X_test
            )
        )

        test_probabilities = (
            pipeline.predict_proba(
                X_test
            )[:, 1]
        )


        # ====================================================
        # Metrics
        # ====================================================

        train_accuracy = accuracy_score(
            y_train,
            train_predictions,
        )

        test_accuracy = accuracy_score(
            y_test,
            test_predictions,
        )

        balanced_accuracy = (
            balanced_accuracy_score(
                y_test,
                test_predictions,
            )
        )

        roc_auc = roc_auc_score(
            y_test,
            test_probabilities,
        )

        pr_auc = average_precision_score(
            y_test,
            test_probabilities,
        )


        # ----------------------------------------------------
        # SUCCESS METRICS
        # ----------------------------------------------------

        success_precision = precision_score(
            y_test,
            test_predictions,
            pos_label=1,
            zero_division=0,
        )

        success_recall = recall_score(
            y_test,
            test_predictions,
            pos_label=1,
            zero_division=0,
        )

        success_f1 = f1_score(
            y_test,
            test_predictions,
            pos_label=1,
            zero_division=0,
        )


        # ----------------------------------------------------
        # NON-SUCCESS METRICS
        # ----------------------------------------------------

        non_success_precision = precision_score(
            y_test,
            test_predictions,
            pos_label=0,
            zero_division=0,
        )

        non_success_recall = recall_score(
            y_test,
            test_predictions,
            pos_label=0,
            zero_division=0,
        )

        non_success_f1 = f1_score(
            y_test,
            test_predictions,
            pos_label=0,
            zero_division=0,
        )


        # ====================================================
        # Print Results
        # ====================================================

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
            "PR-AUC (Success):",
            round(pr_auc, 4),
        )


        print("\nSuccess Metrics:")

        print(
            "Precision:",
            round(success_precision, 4),
        )

        print(
            "Recall:",
            round(success_recall, 4),
        )

        print(
            "F1:",
            round(success_f1, 4),
        )


        print("\nNon-Success Metrics:")

        print(
            "Precision:",
            round(non_success_precision, 4),
        )

        print(
            "Recall:",
            round(non_success_recall, 4),
        )

        print(
            "F1:",
            round(non_success_f1, 4),
        )


        print("\nConfusion Matrix:")

        print(
            confusion_matrix(
                y_test,
                test_predictions,
            )
        )


        print(
            "\nClassification Report:\n"
        )

        print(
            classification_report(
                y_test,
                test_predictions,
                target_names=[
                    "Non-Success",
                    "Success",
                ],
                zero_division=0,
            )
        )


        # ====================================================
        # Store Results
        # ====================================================

        results.append(
            {
                "feature_set": feature_set_name,

                "model": model_name,

                "train_accuracy":
                    train_accuracy,

                "test_accuracy":
                    test_accuracy,

                "balanced_accuracy":
                    balanced_accuracy,

                "roc_auc":
                    roc_auc,

                "pr_auc_success":
                    pr_auc,

                "success_precision":
                    success_precision,

                "success_recall":
                    success_recall,

                "success_f1":
                    success_f1,

                "non_success_precision":
                    non_success_precision,

                "non_success_recall":
                    non_success_recall,

                "non_success_f1":
                    non_success_f1,
            }
        )


# ============================================================
# Model Comparison
# ============================================================

results_df = pd.DataFrame(
    results
)


results_df = results_df.sort_values(

    by=[
        "balanced_accuracy",
        "roc_auc",
        "non_success_recall",
    ],

    ascending=False,

).reset_index(drop=True)


print_separator(
    "FINAL MODEL COMPARISON"
)


print(
    results_df
    .round(4)
    .to_string(index=False)
)


# ============================================================
# Best Candidate
# ============================================================

best_candidate = (
    results_df.iloc[0]
)


print_separator(
    "BEST CANDIDATE"
)


print(
    "Feature Set:",
    best_candidate["feature_set"],
)

print(
    "Model:",
    best_candidate["model"],
)

print(
    "Test Accuracy:",
    round(
        best_candidate[
            "test_accuracy"
        ],
        4,
    ),
)

print(
    "Balanced Accuracy:",
    round(
        best_candidate[
            "balanced_accuracy"
        ],
        4,
    ),
)

print(
    "ROC-AUC:",
    round(
        best_candidate[
            "roc_auc"
        ],
        4,
    ),
)

print(
    "Non-Success Recall:",
    round(
        best_candidate[
            "non_success_recall"
        ],
        4,
    ),
)


# ============================================================
# Final Message
# ============================================================

print_separator(
    "EVALUATION COMPLETED"
)

print(
    "\nNo model was saved automatically."
)

print(
    "Review temporal test results before deployment."
)