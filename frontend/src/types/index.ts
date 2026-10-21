export interface Building {
  id: number;
  name: string;
  building_type: string;
  threshold_kwh: number;
}

export interface EnergyReading {
  id: number;
  building_id: number;
  timestamp: string;
  energy_kwh: number;
  temperature: number;
}

export interface Alert {
  id: number;
  building_id: number;
  reading_id: number;
  message: string;
  severity: string;
  created_at: string;
}

export interface Summary {
  total_buildings: number;
  total_readings: number;
  total_energy_kwh: number;
  total_alerts: number;
}
