import csv
import io

from sqlalchemy import select
from sqlalchemy.orm import Session

from models import Building, EnergyReading


def generate_energy_csv(
    db: Session,
    building_id: int | None,
    start_date,
    end_date,
) -> bytes:

    query = (
        select(
            EnergyReading,
            Building.name
        )
        .join(
            Building,
            EnergyReading.building_id == Building.id
        )
        .where(
            EnergyReading.timestamp >= start_date,
            EnergyReading.timestamp < end_date
        )
        .order_by(
            EnergyReading.timestamp,
            EnergyReading.building_id
        )
    )

    if building_id is not None:
        query = query.where(
            EnergyReading.building_id == building_id
        )

    results = db.execute(query).all()

    output = io.StringIO(newline="")
    writer = csv.writer(output)

    writer.writerow([
        "Reading ID",
        "Building",
        "Timestamp UTC",
        "Energy (kWh)",
        "Temperature (C)"
    ])

    for reading, building_name in results:
        writer.writerow([
            reading.id,
            building_name,
            reading.timestamp.isoformat(),
            reading.energy_kwh,
            reading.temperature
        ])

    return output.getvalue().encode("utf-8-sig")
