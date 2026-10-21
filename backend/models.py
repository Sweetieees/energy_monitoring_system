from datetime import datetime
from sqlalchemy import (
    String, Float, ForeignKey, DateTime,
    UniqueConstraint
)
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

class Building(Base):
    __tablename__ = "buildings"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(
        String(100), unique=True
    )
    building_type: Mapped[str] = mapped_column(String(50))
    threshold_kwh: Mapped[float] = mapped_column(Float)

class EnergyReading(Base):
    __tablename__ = "energy_readings"

    __table_args__ = (
        UniqueConstraint(
            "building_id", "timestamp",
            name="uq_building_timestamp"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    building_id: Mapped[int] = mapped_column(
        ForeignKey("buildings.id")
    )
    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), index=True
    )
    energy_kwh: Mapped[float] = mapped_column(Float)
    temperature: Mapped[float] = mapped_column(Float)

class Alert(Base):
    __tablename__ = "alerts"

    id: Mapped[int] = mapped_column(primary_key=True)
    building_id: Mapped[int] = mapped_column(
        ForeignKey("buildings.id")
    )
    reading_id: Mapped[int] = mapped_column(
        ForeignKey("energy_readings.id"), unique=True
    )
    message: Mapped[str] = mapped_column(String(255))
    severity: Mapped[str] = mapped_column(String(20))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True)
    )
