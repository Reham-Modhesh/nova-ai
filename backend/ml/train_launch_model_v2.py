import os
import numpy as np
import pandas as pd
import json
import joblib

from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier

from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    roc_auc_score,
    average_precision_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report,
)


# ============================================================
# PATHS / SETTINGS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATASET_PATH = os.path.join(
    BASE_DIR,
    "ml",
    "mission_launches.csv",
)

MODEL_DIR = os.path.join(
    BASE_DIR,
    "models",
)

MODEL_PATH = os.path.join(
    MODEL_DIR,
    "launch_model.pkl",
)

METADATA_PATH = os.path.join(
    MODEL_DIR,
    "launch_metadata.json",
)

HISTORY_PATH = os.path.join(
    MODEL_DIR,
    "launch_history.csv",
)

os.makedirs(
    MODEL_DIR,
    exist_ok=True,
)

RANDOM_STATE = 42
TEST_SIZE = 0.20

THRESHOLDS = np.arange(0.10, 0.91, 0.05)


# ============================================================
# HELPERS
# ============================================================

def print_separator(title):
    print("\n")
    print("=" * 78)
    print(title)
    print("=" * 78)


def clean_price(value):
    if pd.isna(value):
        return np.nan

    text = str(value).strip().replace(",", "")

    if text == "":
        return np.nan

    try:
        return float(text)
    except (ValueError, TypeError):
        return np.nan


def extract_rocket_name(detail):
    if pd.isna(detail):
        return "Unknown"

    return str(detail).split("|")[0].strip()


def extract_rocket_family(rocket_name):
    """
    Create a less-specific rocket family.

    Examples:
    Falcon 9 Block 5 -> Falcon 9
    Atlas V 541      -> Atlas V
    Long March 2D    -> Long March 2D

    This is a heuristic, not a perfect aerospace taxonomy.
    """

    if pd.isna(rocket_name):
        return "Unknown"

    name = str(rocket_name).strip()

    tokens = name.split()

    if len(tokens) <= 2:
        return name

    # Common special families
    if name.startswith("Falcon 9"):
        return "Falcon 9"

    if name.startswith("Falcon Heavy"):
        return "Falcon Heavy"

    if name.startswith("Atlas V"):
        return "Atlas V"

    if name.startswith("Delta IV"):
        return "Delta IV"

    if name.startswith("Long March"):
        return " ".join(tokens[:3])

    if name.startswith("Soyuz"):
        return "Soyuz"

    if name.startswith("Proton"):
        return "Proton"

    if name.startswith("Ariane"):
        return " ".join(tokens[:2])

    if name.startswith("Titan"):
        return " ".join(tokens[:2])

    if name.startswith("Cosmos"):
        return " ".join(tokens[:2])

    return " ".join(tokens[:2])


def extract_launch_site(location):
    if pd.isna(location):
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    return parts[0] if parts else "Unknown"


def extract_launch_center(location):
    if pd.isna(location):
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    if len(parts) >= 2:
        return parts[1]

    return parts[0] if parts else "Unknown"


def extract_country(location):
    if pd.isna(location):
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    return parts[-1] if parts else "Unknown"


# ============================================================
# HISTORICAL FEATURES
# ============================================================

def add_historical_features(data):
    """
    IMPORTANT:
    Each row receives statistics from PREVIOUS launches only.

    shift() ensures the current launch result is not used
    in its own historical features.
    """

    data = data.sort_values(
        ["Launch_Date"]
    ).reset_index(drop=True).copy()

    # Global historical statistics
    data["Global_Previous_Launches"] = np.arange(len(data))

    global_previous_successes = (
        data["Target"]
        .cumsum()
        .shift(1)
        .fillna(0)
    )

    data["Global_Previous_Success_Rate"] = np.where(
        data["Global_Previous_Launches"] > 0,
        global_previous_successes
        / data["Global_Previous_Launches"],
        np.nan,
    )

    historical_groups = {
        "Agency": "Organisation",
        "Rocket": "Rocket_Family",
        "Site": "Launch_Site",
        "Center": "Launch_Center",
        "Country": "Country",
    }

    for prefix, column in historical_groups.items():

        # Number of previous launches for the group
        previous_launches = (
            data.groupby(column)
            .cumcount()
        )

        # Previous successes only
        previous_successes = (
            data.groupby(column)["Target"]
            .transform(
                lambda series:
                series.cumsum().shift(1)
            )
        )

        data[
            f"{prefix}_Previous_Launches"
        ] = previous_launches

        data[
            f"{prefix}_Previous_Success_Rate"
        ] = np.where(
            previous_launches > 0,
            previous_successes / previous_launches,
            np.nan,
        )

    # Agency experience in years
    first_launch_date = (
        data.groupby("Organisation")["Launch_Date"]
        .transform("min")
    )

    data["Agency_Experience_Years"] = (
        (
            data["Launch_Date"]
            - first_launch_date
        ).dt.days / 365.25
    )

    return data


# ============================================================
# LOAD / CLEAN DATA
# ============================================================

print_separator(
    "NOVA AI - LAUNCH MODEL V2"
)

df = pd.read_csv(DATASET_PATH)

print("\nOriginal Shape:")
print(df.shape)


index_columns = [
    column
    for column in df.columns
    if column.lower().startswith("unnamed")
]

if index_columns:
    df = df.drop(columns=index_columns)


df = df.drop_duplicates().copy()


# ============================================================
# DATE / TARGET
# ============================================================

df["Launch_Date"] = pd.to_datetime(
    df["Date"],
    errors="coerce",
    utc=True,
)

df = df.dropna(
    subset=["Launch_Date"]
).copy()


df["Target"] = (
    df["Mission_Status"] == "Success"
).astype(int)


# ============================================================
# BASE FEATURES
# ============================================================

df["Rocket_Name"] = (
    df["Detail"]
    .apply(extract_rocket_name)
)

df["Rocket_Family"] = (
    df["Rocket_Name"]
    .apply(extract_rocket_family)
)

df["Launch_Site"] = (
    df["Location"]
    .apply(extract_launch_site)
)

df["Launch_Center"] = (
    df["Location"]
    .apply(extract_launch_center)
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

df["Price_Missing"] = (
    df["Price_Numeric"]
    .isna()
    .astype(int)
)


# ============================================================
# SORT BEFORE HISTORICAL FEATURES
# ============================================================

df = df.sort_values(
    "Launch_Date"
).reset_index(drop=True)


# ============================================================
# ADD HISTORICAL FEATURES
# ============================================================

df = add_historical_features(df)


print("\nClean Shape:")
print(df.shape)

print("\nDate Range:")
print(df["Launch_Date"].min())
print(df["Launch_Date"].max())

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


# ============================================================
# FEATURES
# ============================================================

categorical_features = [
    "Organisation",
    "Rocket_Family",
    "Launch_Site",
    "Launch_Center",
    "Country",
]

numeric_features = [
    "Launch_Year",
    "Launch_Month",

    "Price_Numeric",
    "Price_Missing",

    "Global_Previous_Launches",
    "Global_Previous_Success_Rate",

    "Agency_Previous_Launches",
    "Agency_Previous_Success_Rate",

    "Rocket_Previous_Launches",
    "Rocket_Previous_Success_Rate",

    "Site_Previous_Launches",
    "Site_Previous_Success_Rate",

    "Center_Previous_Launches",
    "Center_Previous_Success_Rate",

    "Country_Previous_Launches",
    "Country_Previous_Success_Rate",

    "Agency_Experience_Years",
]

selected_features = (
    categorical_features
    + numeric_features
)


# ============================================================
# TEMPORAL HOLDOUT
# ============================================================

split_index = int(
    len(df) * (1 - TEST_SIZE)
)

development_df = (
    df.iloc[:split_index]
    .copy()
)

test_df = (
    df.iloc[split_index:]
    .copy()
)


print_separator("TEMPORAL HOLDOUT")

print("\nDevelopment Shape:")
print(development_df.shape)

print("\nTest Shape:")
print(test_df.shape)

print("\nDevelopment Date Range:")
print(development_df["Launch_Date"].min())
print(development_df["Launch_Date"].max())

print("\nTest Date Range:")
print(test_df["Launch_Date"].min())
print(test_df["Launch_Date"].max())

print("\nTest Distribution:")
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
# PREPROCESSOR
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
    handle_unknown="ignore",
    sparse_output=False,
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
# MODELS
# ============================================================

models = {
    "Random Forest":

        RandomForestClassifier(
            n_estimators=600,
            min_samples_split=5,
            min_samples_leaf=2,
            max_features="sqrt",
            class_weight="balanced",
            random_state=RANDOM_STATE,
            n_jobs=-1,
        ),

    "Hist Gradient Boosting":

        HistGradientBoostingClassifier(
            learning_rate=0.05,
            max_iter=300,
            max_leaf_nodes=31,
            min_samples_leaf=20,
            l2_regularization=1.0,
            random_state=RANDOM_STATE,
        ),
}


# ============================================================
# WALK-FORWARD VALIDATION SETTINGS
# ============================================================

# Use expanding-window validation on development data.
# Each fold trains on the past and validates on the future.

MIN_TRAIN_FRACTION = 0.50
N_WALK_FORWARD_FOLDS = 4


def create_walk_forward_splits(
    data_length,
    min_train_fraction=MIN_TRAIN_FRACTION,
    n_folds=N_WALK_FORWARD_FOLDS,
):
    min_train_size = int(
        data_length * min_train_fraction
    )

    remaining_size = (
        data_length - min_train_size
    )

    validation_size = (
        remaining_size // n_folds
    )

    splits = []

    for fold in range(n_folds):

        train_end = (
            min_train_size
            + fold * validation_size
        )

        validation_start = train_end

        if fold == n_folds - 1:
            validation_end = data_length
        else:
            validation_end = (
                validation_start
                + validation_size
            )

        train_indices = np.arange(
            0,
            train_end,
        )

        validation_indices = np.arange(
            validation_start,
            validation_end,
        )

        splits.append(
            (
                train_indices,
                validation_indices,
            )
        )

    return splits


walk_forward_splits = (
    create_walk_forward_splits(
        len(development_df)
    )
)


# ============================================================
# THRESHOLD METRICS
# ============================================================

def evaluate_risk_threshold(
    y_true,
    success_probabilities,
    success_threshold,
):
    """
    predict Success if success probability >= threshold.
    Otherwise predict Non-Success.
    """

    predictions = (
        success_probabilities
        >= success_threshold
    ).astype(int)

    balanced_accuracy = (
        balanced_accuracy_score(
            y_true,
            predictions,
        )
    )

    non_success_precision = (
        precision_score(
            y_true,
            predictions,
            pos_label=0,
            zero_division=0,
        )
    )

    non_success_recall = (
        recall_score(
            y_true,
            predictions,
            pos_label=0,
            zero_division=0,
        )
    )

    non_success_f1 = (
        f1_score(
            y_true,
            predictions,
            pos_label=0,
            zero_division=0,
        )
    )

    return {
        "threshold":
            success_threshold,

        "balanced_accuracy":
            balanced_accuracy,

        "non_success_precision":
            non_success_precision,

        "non_success_recall":
            non_success_recall,

        "non_success_f1":
            non_success_f1,
    }


# ============================================================
# WALK-FORWARD VALIDATION
# ============================================================

model_validation_results = []

best_thresholds = {}


for model_name, classifier in models.items():

    print_separator(
        f"WALK-FORWARD: {model_name}"
    )

    out_of_fold_true = []

    out_of_fold_probabilities = []


    for fold_number, (
        train_indices,
        validation_indices,
    ) in enumerate(
        walk_forward_splits,
        start=1,
    ):

        fold_train = (
            development_df.iloc[
                train_indices
            ]
        )

        fold_validation = (
            development_df.iloc[
                validation_indices
            ]
        )


        X_fold_train = (
            fold_train[
                selected_features
            ]
        )

        y_fold_train = (
            fold_train["Target"]
        )


        X_fold_validation = (
            fold_validation[
                selected_features
            ]
        )

        y_fold_validation = (
            fold_validation["Target"]
        )


        pipeline = Pipeline(
            steps=[
                (
                    "preprocessor",
                    clone(preprocessor),
                ),
                (
                    "classifier",
                    clone(classifier),
                ),
            ]
        )


        pipeline.fit(
            X_fold_train,
            y_fold_train,
        )


        probabilities = (
            pipeline.predict_proba(
                X_fold_validation
            )[:, 1]
        )


        fold_roc_auc = roc_auc_score(
            y_fold_validation,
            probabilities,
        )


        # PR-AUC for Non-Success.
        # Invert target and probabilities.

        fold_non_success_pr_auc = (
            average_precision_score(
                1 - y_fold_validation,
                1 - probabilities,
            )
        )


        print(
            f"\nFold {fold_number}"
        )

        print(
            "Train Dates:",
            fold_train["Launch_Date"].min(),
            "->",
            fold_train["Launch_Date"].max(),
        )

        print(
            "Validation Dates:",
            fold_validation["Launch_Date"].min(),
            "->",
            fold_validation["Launch_Date"].max(),
        )

        print(
            "ROC-AUC:",
            round(fold_roc_auc, 4),
        )

        print(
            "Non-Success PR-AUC:",
            round(
                fold_non_success_pr_auc,
                4,
            ),
        )


        out_of_fold_true.extend(
            y_fold_validation.tolist()
        )

        out_of_fold_probabilities.extend(
            probabilities.tolist()
        )


    out_of_fold_true = np.array(
        out_of_fold_true
    )

    out_of_fold_probabilities = np.array(
        out_of_fold_probabilities
    )


    overall_roc_auc = roc_auc_score(
        out_of_fold_true,
        out_of_fold_probabilities,
    )


    overall_non_success_pr_auc = (
        average_precision_score(
            1 - out_of_fold_true,
            1 - out_of_fold_probabilities,
        )
    )


    # ========================================================
    # THRESHOLD TUNING USING VALIDATION PREDICTIONS ONLY
    # ========================================================

    threshold_results = []

    for threshold in THRESHOLDS:

        threshold_results.append(
            evaluate_risk_threshold(
                out_of_fold_true,
                out_of_fold_probabilities,
                threshold,
            )
        )


    threshold_df = pd.DataFrame(
        threshold_results
    )


    # Choose threshold primarily by Non-Success F1,
    # then Balanced Accuracy.

    threshold_df = (
        threshold_df
        .sort_values(
            by=[
                "non_success_f1",
                "balanced_accuracy",
                "non_success_recall",
            ],
            ascending=False,
        )
        .reset_index(drop=True)
    )


    best_threshold_row = (
        threshold_df.iloc[0]
    )

    best_threshold = float(
        best_threshold_row[
            "threshold"
        ]
    )

    best_thresholds[
        model_name
    ] = best_threshold


    print("\nOverall Walk-Forward ROC-AUC:")
    print(round(overall_roc_auc, 4))

    print("\nOverall Non-Success PR-AUC:")
    print(
        round(
            overall_non_success_pr_auc,
            4,
        )
    )

    print("\nTop Thresholds:")

    print(
        threshold_df
        .head(10)
        .round(4)
        .to_string(index=False)
    )

    print("\nSelected Success Threshold:")
    print(round(best_threshold, 4))


    model_validation_results.append(
        {
            "model":
                model_name,

            "walk_forward_roc_auc":
                overall_roc_auc,

            "walk_forward_non_success_pr_auc":
                overall_non_success_pr_auc,

            "selected_threshold":
                best_threshold,

            "validation_balanced_accuracy":
                best_threshold_row[
                    "balanced_accuracy"
                ],

            "validation_non_success_precision":
                best_threshold_row[
                    "non_success_precision"
                ],

            "validation_non_success_recall":
                best_threshold_row[
                    "non_success_recall"
                ],

            "validation_non_success_f1":
                best_threshold_row[
                    "non_success_f1"
                ],
        }
    )


# ============================================================
# SELECT BEST MODEL USING VALIDATION ONLY
# ============================================================

validation_results_df = pd.DataFrame(
    model_validation_results
)


validation_results_df = (
    validation_results_df
    .sort_values(
        by=[
            "walk_forward_non_success_pr_auc",
            "validation_non_success_f1",
            "walk_forward_roc_auc",
        ],
        ascending=False,
    )
    .reset_index(drop=True)
)


print_separator(
    "WALK-FORWARD MODEL COMPARISON"
)


print(
    validation_results_df
    .round(4)
    .to_string(index=False)
)


best_model_name = (
    validation_results_df
    .iloc[0]["model"]
)

selected_threshold = (
    best_thresholds[
        best_model_name
    ]
)

best_classifier = (
    models[
        best_model_name
    ]
)


# ============================================================
# TRAIN SELECTED MODEL ON ALL DEVELOPMENT DATA
# ============================================================

final_pipeline = Pipeline(
    steps=[
        (
            "preprocessor",
            clone(preprocessor),
        ),
        (
            "classifier",
            clone(best_classifier),
        ),
    ]
)


X_development = (
    development_df[
        selected_features
    ]
)

y_development = (
    development_df[
        "Target"
    ]
)


final_pipeline.fit(
    X_development,
    y_development,
)


# ============================================================
# FINAL TEMPORAL TEST
# ============================================================

X_test = test_df[
    selected_features
]

y_test = test_df[
    "Target"
]


test_success_probabilities = (
    final_pipeline.predict_proba(
        X_test
    )[:, 1]
)


test_predictions = (
    test_success_probabilities
    >= selected_threshold
).astype(int)


# ============================================================
# FINAL METRICS
# ============================================================

test_accuracy = accuracy_score(
    y_test,
    test_predictions,
)

test_balanced_accuracy = (
    balanced_accuracy_score(
        y_test,
        test_predictions,
    )
)

test_roc_auc = roc_auc_score(
    y_test,
    test_success_probabilities,
)

test_non_success_pr_auc = (
    average_precision_score(
        1 - y_test,
        1 - test_success_probabilities,
    )
)

test_non_success_precision = (
    precision_score(
        y_test,
        test_predictions,
        pos_label=0,
        zero_division=0,
    )
)

test_non_success_recall = (
    recall_score(
        y_test,
        test_predictions,
        pos_label=0,
        zero_division=0,
    )
)

test_non_success_f1 = (
    f1_score(
        y_test,
        test_predictions,
        pos_label=0,
        zero_division=0,
    )
)


# ============================================================
# FINAL OUTPUT
# ============================================================

print_separator(
    "FINAL TEMPORAL TEST"
)


print("\nSelected Model:")
print(best_model_name)

print("\nSelected Success Threshold:")
print(round(selected_threshold, 4))

print("\nTest Accuracy:")
print(round(test_accuracy, 4))

print("\nTest Balanced Accuracy:")
print(round(test_balanced_accuracy, 4))

print("\nTest ROC-AUC:")
print(round(test_roc_auc, 4))

print("\nTest Non-Success PR-AUC:")
print(
    round(
        test_non_success_pr_auc,
        4,
    )
)

print("\nNon-Success Precision:")
print(
    round(
        test_non_success_precision,
        4,
    )
)

print("\nNon-Success Recall:")
print(
    round(
        test_non_success_recall,
        4,
    )
)

print("\nNon-Success F1:")
print(
    round(
        test_non_success_f1,
        4,
    )
)


print("\nConfusion Matrix:")

print(
    confusion_matrix(
        y_test,
        test_predictions,
    )
)


print("\nClassification Report:\n")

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


# ============================================================
# BASELINE COMPARISON
# ============================================================

test_non_success_rate = (
    (y_test == 0).mean()
)

test_success_rate = (
    (y_test == 1).mean()
)


print_separator(
    "BASELINE COMPARISON"
)


print("\nTest Success Rate:")
print(round(test_success_rate, 4))

print("\nAlways-Success Accuracy:")
print(round(test_success_rate, 4))

print("\nRandom Ranking ROC-AUC:")
print(0.5)

print("\nNon-Success Prevalence:")
print(round(test_non_success_rate, 4))

print("\nRandom Non-Success PR-AUC Baseline:")
print(round(test_non_success_rate, 4))

# ============================================================
# PRODUCTION TRAINING
# ============================================================

print_separator(
    "PRODUCTION MODEL TRAINING"
)

# IMPORTANT:
# The temporal test set has already been used exactly once
# for final evaluation.
#
# Now retrain the selected model on all available historical
# data for production deployment.

production_pipeline = Pipeline(
    steps=[
        (
            "preprocessor",
            clone(preprocessor),
        ),
        (
            "classifier",
            clone(best_classifier),
        ),
    ]
)


X_all = df[
    selected_features
]

y_all = df[
    "Target"
]


production_pipeline.fit(
    X_all,
    y_all,
)


print("\nProduction Model Trained On:")
print(len(df), "historical launches")


# ============================================================
# SAVE PRODUCTION MODEL
# ============================================================

joblib.dump(
    production_pipeline,
    MODEL_PATH,
)


# ============================================================
# SAVE HISTORICAL REFERENCE DATA
# ============================================================

history_columns = [
    "Organisation",
    "Location",
    "Launch_Date",
    "Rocket_Name",
    "Rocket_Family",
    "Launch_Site",
    "Launch_Center",
    "Country",
    "Price_Numeric",
    "Target",
]


history_df = (
    df[
        history_columns
    ]
    .sort_values(
        "Launch_Date"
    )
    .reset_index(drop=True)
)


history_df.to_csv(
    HISTORY_PATH,
    index=False,
)


# ============================================================
# SAVE METADATA
# ============================================================

metadata = {
    "project_name":
        "NOVA AI",

    "model_purpose":
        "Historical launch risk estimation",

    "model_name":
        best_model_name,

    "success_class":
        1,

    "non_success_class":
        0,

    "success_threshold":
        float(selected_threshold),

    "training_rows":
        int(len(df)),

    "training_start_date":
        df["Launch_Date"]
        .min()
        .isoformat(),

    "training_end_date":
        df["Launch_Date"]
        .max()
        .isoformat(),

    "categorical_features":
        categorical_features,

    "numeric_features":
        numeric_features,

    "selected_features":
        selected_features,

    "final_temporal_test": {
        "accuracy":
            round(
                float(test_accuracy),
                4,
            ),

        "balanced_accuracy":
            round(
                float(test_balanced_accuracy),
                4,
            ),

        "roc_auc":
            round(
                float(test_roc_auc),
                4,
            ),

        "non_success_pr_auc":
            round(
                float(test_non_success_pr_auc),
                4,
            ),

        "non_success_precision":
            round(
                float(test_non_success_precision),
                4,
            ),

        "non_success_recall":
            round(
                float(test_non_success_recall),
                4,
            ),

        "non_success_f1":
            round(
                float(test_non_success_f1),
                4,
            ),
    },

    "walk_forward_validation": {
        "roc_auc":
            round(
                float(
                    validation_results_df
                    .iloc[0][
                        "walk_forward_roc_auc"
                    ]
                ),
                4,
            ),

        "non_success_pr_auc":
            round(
                float(
                    validation_results_df
                    .iloc[0][
                        "walk_forward_non_success_pr_auc"
                    ]
                ),
                4,
            ),
    },

    "disclaimer":
        (
            "Model outputs are historical risk estimates "
            "and should not be interpreted as deterministic "
            "predictions of launch outcomes."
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
# VERIFY SAVED FILES
# ============================================================

print("\nSaved Production Model:")
print(MODEL_PATH)

print("\nSaved Model Metadata:")
print(METADATA_PATH)

print("\nSaved Historical Reference Data:")
print(HISTORY_PATH)


print("\nProduction Model Classes:")
print(
    production_pipeline
    .named_steps["classifier"]
    .classes_
)


print("\nProduction Model Ready.")


# ============================================================
# FINAL DECISION
# ============================================================
print_separator(
    "TRAINING COMPLETED"
)

print("\nProduction package created successfully.")

print("\nFiles:")

print("1. launch_model.pkl")

print("2. launch_metadata.json")

print("3. launch_history.csv")

print(
    "\nNext step: build the production feature service."
)