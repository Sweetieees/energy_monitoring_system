import os
import time
import random
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv

load_dotenv()

API_URL = os.getenv(
    "API_URL",
    "http://127.0.0.1:8000"
)

API_KEY = os.getenv("INGESTION_API_KEY")

if not API_KEY:
    raise RuntimeError("INGESTION_API_KEY is missing")

BUILDINGS = [
    {"id": 1, "name": "Library", "baseline": 8},
    {"id": 2, "name": "Gymnasium", "baseline": 12},
    {"id": 3, "name": "Classroom Block", "baseline": 6},
]


def generate_reading(building):
    hour = datetime.now(timezone.utc).hour

    activity_factor = 1.3 if 8 <= hour < 18 else 0.65

    energy = (
        building["baseline"] * activity_factor
        + random.uniform(-1.5, 1.5)
    )

    # 15% chance of generating an abnormal reading
    if random.random() < 0.15:
        energy *= 2.5

    return {
        "building_id": building["id"],
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat(),
        "energy_kwh": round(max(0.1, energy), 2),
        "temperature": round(
            21 + random.uniform(-3, 3), 1
        ),
    }


def send_reading(reading):
    try:
        response = requests.post(
            f"{API_URL}/api/readings",
            json=reading,
            headers={"x-api-key": API_KEY},
            timeout=10,
        )

        response.raise_for_status()
        result = response.json()

        print(
            f"Building {reading['building_id']} | "
            f"Energy: {reading['energy_kwh']} kWh | "
            f"Anomaly: {result['anomaly_detected']}"
        )

    except requests.RequestException as error:
        print(f"Failed to send reading: {error}")


def main():
    print("Starting Smart Building Sensor Simulator...")

    try:
        while True:
            for building in BUILDINGS:
                reading = generate_reading(building)
                send_reading(reading)

            print("Waiting 15 seconds...\n")
            time.sleep(15)

    except KeyboardInterrupt:
        print("\nSimulator stopped.")


if __name__ == "__main__":
    main()
