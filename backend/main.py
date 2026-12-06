import os
from datetime import datetime, date, time, timedelta, timezone
from dotenv import load_dotenv

from telemetry import configure_telemetry, instrument_database

load_dotenv()

# Initialize monitoring before creating the FastAPI application
configure_telemetry()

from fastapi import (
    FastAPI,
    Depends,
    HTTPException,
    Query,
    Header,
    status,
)
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse

from sqlalchemy import select, func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from uuid import uuid4

from azure.core.exceptions import (
    AzureError,
    ResourceNotFoundError,
)

from schemas import EnergyReadingCreate
from report_service import generate_energy_csv
from storage_service import upload_csv, download_csv

from database import get_db, engine
from models import Building, EnergyReading, Alert

# Instrument the existing SQLAlchemy engine
instrument_database(engine)

INGESTION_API_KEY = os.getenv("INGESTION_API_KEY")

app = FastAPI(
    title="Smart Building Energy API",
    version="1.0.0"
)


allowed_origins = [
    origin.strip()
    for origin in os.getenv(
        "FRONTEND_ORIGINS",
        "http://localhost:5173"
    ).split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Smart Building Energy API is running"}

@app.get("/api/health")
def health():
    return {"status": "healthy", "service": "smart-building-backend"}

@app.get("/api/buildings")
def get_buildings(db: Session = Depends(get_db)):
    buildings = db.scalars(select(Building)).all()
    return [
        {
            "id": b.id,
            "name": b.name,
            "building_type": b.building_type,
            "threshold_kwh": b.threshold_kwh
        }
        for b in buildings
    ]

@app.get("/api/readings")
def get_readings(
    building_id: int | None = None,
    limit: int = Query(default=100, ge=1, le=1000),
    db: Session = Depends(get_db)
):
    query = select(EnergyReading)

    if building_id is not None:
        query = query.where(
            EnergyReading.building_id == building_id
        )

    readings = db.scalars(
        query.order_by(EnergyReading.timestamp.desc())
        .limit(limit)
    ).all()

    return [
        {
            "id": r.id,
            "building_id": r.building_id,
            "timestamp": r.timestamp,
            "energy_kwh": r.energy_kwh,
            "temperature": r.temperature
        }
        for r in readings
    ]

@app.get("/api/summary")
def get_summary(db: Session = Depends(get_db)):
    building_count = db.scalar(
        select(func.count()).select_from(Building)
    )
    reading_count = db.scalar(
        select(func.count()).select_from(EnergyReading)
    )
    total_energy = db.scalar(
        select(func.sum(EnergyReading.energy_kwh))
    )
    alert_count = db.scalar(
        select(func.count()).select_from(Alert)
    )

    return {
        "total_buildings": building_count,
        "total_readings": reading_count,
        "total_energy_kwh": round(total_energy or 0, 2),
        "total_alerts": alert_count
    }

@app.get("/api/alerts")
def get_alerts(
    limit: int = Query(default=50, ge=1, le=500),
    db: Session = Depends(get_db)
):
    alerts = db.scalars(
        select(Alert)
        .order_by(Alert.created_at.desc())
        .limit(limit)
    ).all()

    return [
        {
            "id": a.id,
            "building_id": a.building_id,
            "reading_id": a.reading_id,
            "message": a.message,
            "severity": a.severity,
            "created_at": a.created_at
        }
        for a in alerts
    ]

@app.post("/api/readings", status_code=status.HTTP_201_CREATED)
def create_reading(
    reading: EnergyReadingCreate,
    x_api_key: str | None = Header(default=None),
    db: Session = Depends(get_db),
):
    # Protect ingestion from unauthorized requests
    if not INGESTION_API_KEY:
        raise HTTPException(
            status_code=503,
            detail="Ingestion API key is not configured"
        )

    if x_api_key != INGESTION_API_KEY:
        raise HTTPException(
            status_code=401,
            detail="Invalid API key"
        )

    # Require timezone-aware timestamps
    if reading.timestamp.tzinfo is None:
        raise HTTPException(
            status_code=422,
            detail="Timestamp must include a timezone"
        )

    timestamp = reading.timestamp.astimezone(timezone.utc)

    # Check that the building exists
    building = db.get(Building, reading.building_id)

    if building is None:
        raise HTTPException(
            status_code=404,
            detail="Building not found"
        )

    # Detect abnormal energy consumption
    is_anomaly = reading.energy_kwh > building.threshold_kwh

    new_reading = EnergyReading(
        building_id=reading.building_id,
        timestamp=timestamp,
        energy_kwh=reading.energy_kwh,
        temperature=reading.temperature,
    )

    try:
        db.add(new_reading)
        db.flush()

        if is_anomaly:
            new_alert = Alert(
                building_id=reading.building_id,
                reading_id=new_reading.id,
                message=(
                    f"High energy consumption: "
                    f"{reading.energy_kwh:.2f} kWh "
                    f"(threshold: {building.threshold_kwh:.2f} kWh)"
                ),
                severity="high",
                created_at=datetime.now(timezone.utc),
            )

            db.add(new_alert)

        db.commit()
        db.refresh(new_reading)

    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="A reading already exists for this building and timestamp"
        )

    return {
        "id": new_reading.id,
        "building_id": new_reading.building_id,
        "timestamp": new_reading.timestamp,
        "energy_kwh": new_reading.energy_kwh,
        "temperature": new_reading.temperature,
        "anomaly_detected": is_anomaly,
    }

@app.post("/api/reports/export")
def export_report(
    start_date: date,
    end_date: date,
    building_id: int | None = None,
    db: Session = Depends(get_db),
):
    if start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="Start date must be before end date"
        )

    if (end_date - start_date).days > 31:
        raise HTTPException(
            status_code=400,
            detail="Maximum report range is 31 days"
        )

    if building_id is not None:
        building = db.get(Building, building_id)

        if building is None:
            raise HTTPException(
                status_code=404,
                detail="Building not found"
            )

    start = datetime.combine(
        start_date, time.min, tzinfo=timezone.utc
    )

    end = datetime.combine(
        end_date + timedelta(days=1),
        time.min,
        tzinfo=timezone.utc
    )

    csv_content = generate_energy_csv(
        db, building_id, start, end
    )

    filename = (
        f"energy-report-"
        f"{start_date.isoformat()}-"
        f"{end_date.isoformat()}-"
        f"{uuid4().hex[:12]}.csv"
    )

    try:
        upload_csv(csv_content, filename)
    except AzureError:
        raise HTTPException(
            status_code=502,
            detail="Failed to upload report to Azure Storage"
        )

    return {
        "message": "Report generated successfully",
        "filename": filename,
        "download_path": f"/api/reports/download/{filename}"
    }

@app.get("/api/reports/download/{filename}")
def get_report(filename: str):
    if (
        not filename.startswith("energy-report-")
        or not filename.endswith(".csv")
        or "/" in filename
        or "\\" in filename
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid report filename"
        )

    try:
        file_stream = download_csv(filename)
    except ResourceNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )
    except AzureError:
        raise HTTPException(
            status_code=502,
            detail="Failed to retrieve report from Azure Storage"
        )

    return StreamingResponse(
        file_stream,
        media_type="text/csv",
        headers={
            "Content-Disposition":
                f'attachment; filename="{filename}"'
        }
    )


