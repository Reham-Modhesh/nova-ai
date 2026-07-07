import csv
import os

CSV_FILE = "missions.csv"


def save_mission(data, result):
    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "mission_name",
                "destination",
                "duration",
                "success_probability",
                "risk_score",
                "recommendation",
            ])

        writer.writerow([
            data.mission_name,
            data.destination,
            data.duration,
            result["success_probability"],
            result["risk_score"],
            result["recommendation"],
        ])