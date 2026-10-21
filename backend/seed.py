import random
from datetime import datetime, timedelta, timezone

from sqlalchemy import select, func
from database import Base, engine, SessionLocal
from models import Building, EnergyReading, Alert

random.seed(42)

BUILDINGS = [
    ("Library", "Education", 15.0, 8.0),
    ("Gymnasium", "Sports", 20.0, 12.0),
    ("Classroom Block", "Education", 12.0, 6.0),
]

def seed_database():
    Base.metadata.create_all(bind=engine)

    with SessionLocal() as db:
        count = db.scalar(
            select(func.count()).select_from(EnergyReading)
        )

        if count > 0:
            print("Database already contains readings.")
            return

        buildings = []

        for name, building_type, threshold, baseline in BUILDINGS:
            building = db.scalar(
                select(Building).where(Building.name == name)
            )

            if building is None:
                building = Building(
                    name=name,
                    building_type=building_type,
                    threshold_kwh=threshold
                )
                db.add(building)
                db.flush()

            buildings.append((building, baseline))

        now = datetime.now(timezone.utc).replace(
            second=0, microsecond=0
        )
        now -= timedelta(minutes=now.minute % 15)

        start = now - timedelta(days=7)

        for step in range(672):
            timestamp = start + timedelta(minutes=15 * step)

            for building, baseline in buildings:
                hour = timestamp.hour

                # Buildings consume more energy during daytime
                activity_factor = (
                    1.3 if 8 <= hour < 18 else 0.65
                )

                energy = (
                    baseline * activity_factor
                    + random.uniform(-1.5, 1.5)
                )

                # Simulate occasional consumption spikes
                if random.random() < 0.03:
                    energy *= 2.5

                energy = round(max(0.1, energy), 2)
                temperature = round(
                    21 + random.uniform(-3, 3), 1
                )

                reading = EnergyReading(
                    building_id=building.id,
                    timestamp=timestamp,
                    energy_kwh=energy,
                    temperature=temperature
                )
                db.add(reading)
                db.flush()

                if energy > building.threshold_kwh:
                    db.add(Alert(
                        building_id=building.id,
                        reading_id=reading.id,
                        message="High energy consumption detected",
                        severity="high",
                        created_at=timestamp
                    ))

        db.commit()
        print("Successfully generated 2,016 readings!")

if __name__ == "__main__":
    seed_database()
