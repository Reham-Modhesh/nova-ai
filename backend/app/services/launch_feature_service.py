import os

import numpy as np
import pandas as pd


# ============================================================
# PATHS
# ============================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

HISTORY_PATH = os.path.join(
    BASE_DIR,
    "models",
    "launch_history.csv",
)


# ============================================================
# LOAD HISTORICAL DATA
# ============================================================

history_df = pd.read_csv(HISTORY_PATH)

history_df["Launch_Date"] = pd.to_datetime(
    history_df["Launch_Date"],
    errors="coerce",
    utc=True,
)

history_df = (
    history_df
    .dropna(subset=["Launch_Date"])
    .sort_values("Launch_Date")
    .reset_index(drop=True)
)


# ============================================================
# HELPERS
# ============================================================

def clean_price(value):
    if value is None:
        return np.nan

    if pd.isna(value):
        return np.nan

    text = str(value).strip().replace(",", "")

    if text == "":
        return np.nan

    try:
        return float(text)

    except (ValueError, TypeError):
        return np.nan


def extract_rocket_family(rocket_name):
    if rocket_name is None:
        return "Unknown"

    name = str(rocket_name).strip()

    if not name:
        return "Unknown"

    tokens = name.split()

    if len(tokens) <= 2:
        return name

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
    if location is None:
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    return parts[0] if parts else "Unknown"


def extract_launch_center(location):
    if location is None:
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    if len(parts) >= 2:
        return parts[1]

    return parts[0] if parts else "Unknown"


def extract_country(location):
    if location is None:
        return "Unknown"

    parts = [
        part.strip()
        for part in str(location).split(",")
    ]

    return parts[-1] if parts else "Unknown"


def get_group_history(
    historical_data,
    column,
    value,
):
    group_data = historical_data[
        historical_data[column] == value
    ]

    previous_launches = len(group_data)

    if previous_launches == 0:
        previous_success_rate = np.nan

    else:
        previous_success_rate = (
            group_data["Target"].mean()
        )

    return (
        previous_launches,
        previous_success_rate,
    )


# ============================================================
# INPUT RELIABILITY
# ============================================================

def calculate_input_reliability(
    historical_data,
    organisation,
    rocket_family,
    launch_site,
    launch_center,
    country,
):
    agency_count = int(
        (
            historical_data["Organisation"]
            == organisation
        ).sum()
    )

    rocket_count = int(
        (
            historical_data["Rocket_Family"]
            == rocket_family
        ).sum()
    )

    site_count = int(
        (
            historical_data["Launch_Site"]
            == launch_site
        ).sum()
    )

    center_count = int(
        (
            historical_data["Launch_Center"]
            == launch_center
        ).sum()
    )

    country_count = int(
        (
            historical_data["Country"]
            == country
        ).sum()
    )


    # ========================================================
    # EVIDENCE SCORE
    # ========================================================

    evidence_score = 0


    # Organisation support

    if agency_count >= 20:
        evidence_score += 3

    elif agency_count >= 5:
        evidence_score += 2

    elif agency_count >= 1:
        evidence_score += 1


    # Rocket support

    if rocket_count >= 20:
        evidence_score += 3

    elif rocket_count >= 5:
        evidence_score += 2

    elif rocket_count >= 1:
        evidence_score += 1


    # Launch site support

    if site_count >= 10:
        evidence_score += 2

    elif site_count >= 1:
        evidence_score += 1


    # Launch center support

    if center_count >= 10:
        evidence_score += 1


    # Country support

    if country_count >= 20:
        evidence_score += 1


    # ========================================================
    # RELIABILITY LEVEL
    # ========================================================

    if evidence_score >= 8:
        reliability_level = "High"

    elif evidence_score >= 4:
        reliability_level = "Medium"

    else:
        reliability_level = "Low"


    # ========================================================
    # UNSEEN FIELDS
    # ========================================================

    unseen_fields = []

    if agency_count == 0:
        unseen_fields.append("organisation")

    if rocket_count == 0:
        unseen_fields.append("rocket")

    if site_count == 0:
        unseen_fields.append("launch_site")

    if center_count == 0:
        unseen_fields.append("launch_center")

    if country_count == 0:
        unseen_fields.append("country")


    return {
        "reliability_level":
            reliability_level,

        "evidence_score":
            evidence_score,

        "agency_history_count":
            agency_count,

        "rocket_history_count":
            rocket_count,

        "site_history_count":
            site_count,

        "center_history_count":
            center_count,

        "country_history_count":
            country_count,

        "unseen_fields":
            unseen_fields,
    }


# ============================================================
# BUILD MODEL FEATURES
# ============================================================

def build_launch_features(
    organisation: str,
    rocket_name: str,
    location: str,
    launch_date,
    price=None,
):
    """
    Build production features for a new launch.

    Only historical launches strictly before launch_date
    are used to calculate historical statistics.
    """

    launch_date = pd.to_datetime(
        launch_date,
        errors="coerce",
        utc=True,
    )

    if pd.isna(launch_date):
        raise ValueError(
            "Invalid launch date."
        )


    # ========================================================
    # FILTER HISTORY
    # ========================================================

    historical_data = history_df[
        history_df["Launch_Date"] < launch_date
    ].copy()


    # ========================================================
    # BASE FEATURES
    # ========================================================

    rocket_family = extract_rocket_family(
        rocket_name
    )

    launch_site = extract_launch_site(
        location
    )

    launch_center = extract_launch_center(
        location
    )

    country = extract_country(
        location
    )

    price_numeric = clean_price(
        price
    )

    price_missing = int(
        pd.isna(price_numeric)
    )


    # ========================================================
    # GLOBAL HISTORY
    # ========================================================

    global_previous_launches = len(
        historical_data
    )

    if global_previous_launches == 0:
        global_previous_success_rate = np.nan

    else:
        global_previous_success_rate = (
            historical_data["Target"].mean()
        )


    # ========================================================
    # AGENCY HISTORY
    # ========================================================

    (
        agency_previous_launches,
        agency_previous_success_rate,
    ) = get_group_history(
        historical_data,
        "Organisation",
        organisation,
    )


    # ========================================================
    # ROCKET HISTORY
    # ========================================================

    (
        rocket_previous_launches,
        rocket_previous_success_rate,
    ) = get_group_history(
        historical_data,
        "Rocket_Family",
        rocket_family,
    )


    # ========================================================
    # SITE HISTORY
    # ========================================================

    (
        site_previous_launches,
        site_previous_success_rate,
    ) = get_group_history(
        historical_data,
        "Launch_Site",
        launch_site,
    )


    # ========================================================
    # CENTER HISTORY
    # ========================================================

    (
        center_previous_launches,
        center_previous_success_rate,
    ) = get_group_history(
        historical_data,
        "Launch_Center",
        launch_center,
    )


    # ========================================================
    # COUNTRY HISTORY
    # ========================================================

    (
        country_previous_launches,
        country_previous_success_rate,
    ) = get_group_history(
        historical_data,
        "Country",
        country,
    )


    # ========================================================
    # AGENCY EXPERIENCE
    # ========================================================

    agency_history = historical_data[
        historical_data["Organisation"]
        == organisation
    ]

    if agency_history.empty:
        agency_experience_years = 0.0

    else:
        first_agency_launch = (
            agency_history[
                "Launch_Date"
            ].min()
        )

        agency_experience_years = (
            launch_date
            - first_agency_launch
        ).days / 365.25


    # ========================================================
    # FINAL DATAFRAME
    # ========================================================

    features = pd.DataFrame(
        [
            {
                "Organisation":
                    organisation,

                "Rocket_Family":
                    rocket_family,

                "Launch_Site":
                    launch_site,

                "Launch_Center":
                    launch_center,

                "Country":
                    country,

                "Launch_Year":
                    launch_date.year,

                "Launch_Month":
                    launch_date.month,

                "Price_Numeric":
                    price_numeric,

                "Price_Missing":
                    price_missing,

                "Global_Previous_Launches":
                    global_previous_launches,

                "Global_Previous_Success_Rate":
                    global_previous_success_rate,

                "Agency_Previous_Launches":
                    agency_previous_launches,

                "Agency_Previous_Success_Rate":
                    agency_previous_success_rate,

                "Rocket_Previous_Launches":
                    rocket_previous_launches,

                "Rocket_Previous_Success_Rate":
                    rocket_previous_success_rate,

                "Site_Previous_Launches":
                    site_previous_launches,

                "Site_Previous_Success_Rate":
                    site_previous_success_rate,

                "Center_Previous_Launches":
                    center_previous_launches,

                "Center_Previous_Success_Rate":
                    center_previous_success_rate,

                "Country_Previous_Launches":
                    country_previous_launches,

                "Country_Previous_Success_Rate":
                    country_previous_success_rate,

                "Agency_Experience_Years":
                    agency_experience_years,
            }
        ]
    )

    return features


# ============================================================
# GET INPUT RELIABILITY
# ============================================================

def get_launch_input_reliability(
    organisation: str,
    rocket_name: str,
    location: str,
    launch_date,
):
    launch_date = pd.to_datetime(
        launch_date,
        errors="coerce",
        utc=True,
    )

    if pd.isna(launch_date):
        raise ValueError(
            "Invalid launch date."
        )


    # ========================================================
    # FILTER HISTORY
    # ========================================================

    historical_data = history_df[
        history_df["Launch_Date"] < launch_date
    ].copy()


    # ========================================================
    # EXTRACT INPUT INFORMATION
    # ========================================================

    rocket_family = extract_rocket_family(
        rocket_name
    )

    launch_site = extract_launch_site(
        location
    )

    launch_center = extract_launch_center(
        location
    )

    country = extract_country(
        location
    )


    # ========================================================
    # CALCULATE RELIABILITY
    # ========================================================

    reliability = calculate_input_reliability(
        historical_data=historical_data,
        organisation=organisation,
        rocket_family=rocket_family,
        launch_site=launch_site,
        launch_center=launch_center,
        country=country,
    )


    # ========================================================
    # EXTRAPOLATION
    # ========================================================

    training_end_date = history_df[
        "Launch_Date"
    ].max()


    days_beyond_training = max(
        0,
        (
            launch_date
            - training_end_date
        ).days,
    )


    years_beyond_training = (
        days_beyond_training
        / 365.25
    )


    if years_beyond_training > 10:
        extrapolation_level = "High"

    elif years_beyond_training > 3:
        extrapolation_level = "Moderate"

    elif years_beyond_training > 0:
        extrapolation_level = "Low"

    else:
        extrapolation_level = "None"


    reliability[
        "training_end_date"
    ] = training_end_date.isoformat()


    reliability[
        "years_beyond_training"
    ] = round(
        years_beyond_training,
        2,
    )


    reliability[
        "extrapolation_level"
    ] = extrapolation_level


    return reliability