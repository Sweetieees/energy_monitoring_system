from datetime import datetime
from pydantic import BaseModel, Field


class EnergyReadingCreate(BaseModel):
    building_id: int = Field(gt=0)
    timestamp: datetime
    energy_kwh: float = Field(ge=0, le=10000)
    temperature: float = Field(ge=-50, le=80)


class EnergyReadingResponse(BaseModel):
    id: int
    building_id: int
    timestamp: datetime
    energy_kwh: float
    temperature: float
    anomaly_detected: bool
