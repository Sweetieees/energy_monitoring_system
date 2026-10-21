from datetime import datetime
from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from database import get_db
from models import Building, EnergyReading, Alert

app = FastAPI(
    title="Smart Building Energy API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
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
