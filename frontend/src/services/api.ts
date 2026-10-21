import axios from "axios";
import type {
  Building,
  EnergyReading,
  Alert,
  Summary,
} from "../types";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_URL,
  timeout: 10000,
});

export async function fetchBuildings(): Promise<Building[]> {
  const response = await api.get("/api/buildings");
  return response.data;
}

export async function fetchReadings(): Promise<EnergyReading[]> {
  const response = await api.get("/api/readings", {
    params: { limit: 1000 },
  });
  return response.data;
}

export async function fetchAlerts(): Promise<Alert[]> {
  const response = await api.get("/api/alerts", {
    params: { limit: 50 },
  });
  return response.data;
}

export async function fetchSummary(): Promise<Summary> {
  const response = await api.get("/api/summary");
  return response.data;
}
