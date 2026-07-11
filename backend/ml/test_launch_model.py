import requests
import pandas as pd


API_URL = "http://127.0.0.1:8000/analyze-launch"


# ============================================================
# TEST CASES
# ============================================================

TEST_CASES = [

    # --------------------------------------------------------
    # 1. Known successful SpaceX configuration
    # --------------------------------------------------------

    {
        "test_name": "Known SpaceX Launch",
        "organisation": "SpaceX",
        "rocket_name": "Falcon 9 Block 5",
        "location": "SLC-40, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2021-01-01",
        "price": 50,
    },


    # --------------------------------------------------------
    # 2. Known NASA / Atlas configuration
    # --------------------------------------------------------

    {
        "test_name": "NASA Atlas Launch",
        "organisation": "NASA",
        "rocket_name": "Atlas V 541",
        "location": "SLC-41, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2021-06-15",
        "price": 145,
    },


    # --------------------------------------------------------
    # 3. Known Roscosmos launch
    # --------------------------------------------------------

    {
        "test_name": "Roscosmos Soyuz",
        "organisation": "Roscosmos",
        "rocket_name": "Soyuz 2.1a",
        "location": "Site 31/6, Baikonur Cosmodrome, Kazakhstan",
        "launch_date": "2022-03-10",
        "price": 48.5,
    },


    # --------------------------------------------------------
    # 4. Known CASC launch
    # --------------------------------------------------------

    {
        "test_name": "CASC Long March",
        "organisation": "CASC",
        "rocket_name": "Long March 2D",
        "location": "Site 9401 (SLS-2), Jiuquan Satellite Launch Center, China",
        "launch_date": "2023-05-20",
        "price": 29.75,
    },


    # --------------------------------------------------------
    # 5. Known Arianespace configuration
    # --------------------------------------------------------

    {
        "test_name": "Arianespace Ariane",
        "organisation": "Arianespace",
        "rocket_name": "Ariane 5",
        "location": "ELA-3, Guiana Space Centre, French Guiana, France",
        "launch_date": "2022-08-10",
        "price": 165,
    },


    # --------------------------------------------------------
    # 6. Unknown organisation
    # --------------------------------------------------------

    {
        "test_name": "Unknown Organisation",
        "organisation": "Nova Space Agency",
        "rocket_name": "Falcon 9 Block 5",
        "location": "SLC-40, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2026-01-01",
        "price": 50,
    },


    # --------------------------------------------------------
    # 7. Unknown rocket
    # --------------------------------------------------------

    {
        "test_name": "Unknown Rocket",
        "organisation": "SpaceX",
        "rocket_name": "Nova X1",
        "location": "SLC-40, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2026-02-01",
        "price": 50,
    },


    # --------------------------------------------------------
    # 8. Unknown location
    # --------------------------------------------------------

    {
        "test_name": "Unknown Location",
        "organisation": "SpaceX",
        "rocket_name": "Falcon 9 Block 5",
        "location": "Nova Launch Complex, Jeddah, Saudi Arabia",
        "launch_date": "2026-03-01",
        "price": 50,
    },


    # --------------------------------------------------------
    # 9. Completely unknown launch
    # --------------------------------------------------------

    {
        "test_name": "Completely Unknown Launch",
        "organisation": "Nova Space Agency",
        "rocket_name": "Nova X1",
        "location": "Nova Launch Complex, Jeddah, Saudi Arabia",
        "launch_date": "2026-12-01",
        "price": 80,
    },


    # --------------------------------------------------------
    # 10. Missing Price
    # --------------------------------------------------------

    {
        "test_name": "Missing Price",
        "organisation": "SpaceX",
        "rocket_name": "Falcon 9 Block 5",
        "location": "SLC-40, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2025-05-01",
        "price": None,
    },


    # --------------------------------------------------------
    # 11. Very Low Price
    # --------------------------------------------------------

    {
        "test_name": "Very Low Price",
        "organisation": "SpaceX",
        "rocket_name": "Falcon 9 Block 5",
        "location": "SLC-40, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2025-06-01",
        "price": 1,
    },


    # --------------------------------------------------------
    # 12. Very High Price
    # --------------------------------------------------------

    {
        "test_name": "Very High Price",
        "organisation": "SpaceX",
        "rocket_name": "Falcon 9 Block 5",
        "location": "SLC-40, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2025-07-01",
        "price": 1000,
    },


    # --------------------------------------------------------
    # 13. Historical Date
    # --------------------------------------------------------

    {
        "test_name": "Historical Launch",
        "organisation": "NASA",
        "rocket_name": "Atlas",
        "location": "Cape Canaveral AFS, Florida, USA",
        "launch_date": "1965-01-01",
        "price": 10,
    },


    # --------------------------------------------------------
    # 14. Far Future Date
    # --------------------------------------------------------

    {
        "test_name": "Far Future Launch",
        "organisation": "SpaceX",
        "rocket_name": "Falcon 9 Block 5",
        "location": "SLC-40, Cape Canaveral AFS, Florida, USA",
        "launch_date": "2050-01-01",
        "price": 50,
    },


    # --------------------------------------------------------
    # 15. Unknown Everything + Missing Price
    # --------------------------------------------------------

    {
        "test_name": "Unknown Everything Missing Price",
        "organisation": "Future Space Corporation",
        "rocket_name": "Quantum Rocket X",
        "location": "Future Lunar Launch Complex",
        "launch_date": "2040-01-01",
        "price": None,
    },

]


# ============================================================
# RUN TESTS
# ============================================================

results = []


print("=" * 100)

print("NOVA AI - LAUNCH MODEL TEST SUITE")

print("=" * 100)


for number, test in enumerate(TEST_CASES, start=1):

    print()

    print("-" * 100)

    print(f"TEST {number}: {test['test_name']}")

    print("-" * 100)


    payload = {

        "organisation": test["organisation"],

        "rocket_name": test["rocket_name"],

        "location": test["location"],

        "launch_date": test["launch_date"],

        "price": test["price"],

    }


    try:

        response = requests.post(

            API_URL,

            json=payload,

            timeout=30,

        )


        if response.status_code != 200:

            print("API ERROR")

            print("Status Code:", response.status_code)

            print("Response:", response.text)


            results.append({

                "Test": test["test_name"],

                "Status": "API ERROR",

            })


            continue


        data = response.json()


        success_probability = data.get(

            "success_probability"

        )


        risk_score = data.get(

            "risk_score"

        )


        risk_level = data.get(

            "risk_level"

        )


        predicted_outcome = data.get(

            "predicted_outcome"

        )


        print(

            "Success Probability:",

            success_probability,

        )


        print(

            "Risk Score:",

            risk_score,

        )


        print(

            "Risk Level:",

            risk_level,

        )


        print(

            "Predicted Outcome:",

            predicted_outcome,

        )


        results.append({

            "Test":

                test["test_name"],


            "Organisation":

                test["organisation"],


            "Rocket":

                test["rocket_name"],


            "Success Probability":

                success_probability,


            "Risk Score":

                risk_score,


            "Risk Level":

                risk_level,


            "Predicted Outcome":

                predicted_outcome,

        })


    except Exception as error:

        print("TEST FAILED")

        print(error)


        results.append({

            "Test": test["test_name"],

            "Status": "FAILED",

        })


# ============================================================
# RESULTS TABLE
# ============================================================


results_df = pd.DataFrame(results)


print()

print("=" * 100)

print("FINAL RESULTS")

print("=" * 100)

print()

print(

    results_df.to_string(

        index=False

    )

)


# ============================================================
# BASIC MODEL DIAGNOSTICS
# ============================================================


valid_results = results_df[

    results_df[

        "Success Probability"

    ].notna()

].copy()


if not valid_results.empty:

    print()

    print("=" * 100)

    print("MODEL DIAGNOSTICS")

    print("=" * 100)


    probabilities = valid_results[

        "Success Probability"

    ]


    print()

    print(

        "Minimum Success Probability:",

        probabilities.min(),

    )


    print(

        "Maximum Success Probability:",

        probabilities.max(),

    )


    print(

        "Average Success Probability:",

        round(

            probabilities.mean(),

            2,

        ),

    )


    print(

        "Probability Range:",

        round(

            probabilities.max()

            -

            probabilities.min(),

            2,

        ),

    )


    print()

    print(

        "Unique Probabilities:",

        probabilities.nunique(),

    )


    print()

    print(

        "Risk Level Distribution:"

    )


    print(

        valid_results[

            "Risk Level"

        ].value_counts()

    )


    print()

    print(

        "Predicted Outcome Distribution:"

    )


    print(

        valid_results[

            "Predicted Outcome"

        ].value_counts()

    )


print()

print("=" * 100)

print("TEST SUITE COMPLETED")

print("=" * 100)