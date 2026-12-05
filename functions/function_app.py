import logging
import os
import random
from datetime import datetime, timezone

import azure.functions as func
import requests

app = func.FunctionApp()

BUILDINGS = [
    {"id": 1, "name": "Library", "baseline": 8},
    {"id": 2, "name": "Gymnasium", "baseline": 12},
    {"id": 3, "name": "Classroom Block", "baseline": 6},
]


@app.timer_trigger(
    schedule="0 */5 * * * *",
    arg_name="timer",
    run_on_startup=False,
    use_monitor=True,
)
def generate_sensor_data(timer: func.TimerRequest):
    api_url = os.environ["API_URL"].rstrip("/")
    api_key = os.environ["INGESTION_API_KEY"]

    timestamp = datetime.now(timezone.utc)
    hour = timestamp.hour

    activity_factor = 1.3 if 8 <= hour < 18 else 0.65

    for building in BUILDINGS:
        energy = (
            building["baseline"] * activity_factor
            + random.uniform(-1.5, 1.5)
        )

        if random.random() < 0.15:
            energy *= 2.5

        reading = {
            "building_id": building["id"],
            "timestamp": timestamp.isoformat(),
            "energy_kwh": round(max(0.1, energy), 2),
            "temperature": round(
                21 + random.uniform(-3, 3), 1
            ),
        }

        try:
            response = requests.post(
                f"{api_url}/api/readings",
                json=reading,
                headers={"x-api-key": api_key},
                timeout=20,
            )
            response.raise_for_status()

            logging.info(
                "Reading submitted for %s: %s",
                building["name"],
                response.json(),
            )

        except requests.RequestException:
            logging.exception(
                "Failed to submit reading for %s",
                building["name"],
            )
            raise
