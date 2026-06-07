# zone_detector.py

import pandas as pd
from gps_engine import haversine
from config import GPS_THRESHOLD, ENABLE_LOGS
from datetime import datetime

data = pd.read_csv("accident_zones.csv")


def detect_zone(current_lat, current_lon):

    closest_zone = None
    min_distance = float("inf")

    # Find nearest zone
    for _, row in data.iterrows():

        dist = haversine(
            current_lat,
            current_lon,
            row["Latitude"],
            row["Longitude"]
        )

        if dist < min_distance:
            min_distance = dist
            closest_zone = row

    # Logging
    if ENABLE_LOGS:
        print("\n--- GPS DEBUG ---")
        print("Time:", datetime.now())
        print("Nearest Zone:", closest_zone["Location"])
        print(f"Distance: {min_distance:.3f} km")
        print("Risk Level:", closest_zone["RiskLevel"])

    # Smart decision logic
    risk = closest_zone["RiskLevel"]

    if min_distance <= GPS_THRESHOLD:

        if risk == "High":
            print("🚨 HIGH RISK ACCIDENT ZONE ALERT")
        elif risk == "Medium":
            print("⚠️ MEDIUM RISK ZONE ALERT")
        else:
            print("🟡 LOW RISK ZONE WARNING")

        return 1  # DANGER

    else:
        print("✅ SAFE ZONE")
        return 0