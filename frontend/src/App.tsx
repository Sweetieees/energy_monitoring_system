import { useEffect, useMemo, useState } from "react";
import {
  Activity,
  Building2,
  Zap,
  AlertTriangle,
  Thermometer,
  RefreshCw,
} from "lucide-react";

import StatCard from "./components/StatCard";
import EnergyChart from "./components/EnergyChart";
import AlertsTable from "./components/AlertsTable";

import {
  fetchBuildings,
  fetchReadings,
  fetchAlerts,
  fetchSummary,
} from "./services/api";

import type {
  Building,
  EnergyReading,
  Alert,
  Summary,
} from "./types";

import "./App.css";

import ReportExport from "./components/ReportExport";

export default function App() {
  const [buildings, setBuildings] = useState<Building[]>([]);
  const [readings, setReadings] = useState<EnergyReading[]>([]);
  const [alerts, setAlerts] = useState<Alert[]>([]);
  const [summary, setSummary] = useState<Summary | null>(null);

  const [selectedBuilding, setSelectedBuilding] =
    useState<number>(0);

  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function loadDashboard() {
    setLoading(true);
    setError("");

    try {
      const [
        buildingsData,
        readingsData,
        alertsData,
        summaryData,
      ] = await Promise.all([
        fetchBuildings(),
        fetchReadings(),
        fetchAlerts(),
        fetchSummary(),
      ]);

      setBuildings(buildingsData);
      setReadings(readingsData);
      setAlerts(alertsData);
      setSummary(summaryData);
    } catch (err) {
      console.error(err);
      setError(
        "Unable to load dashboard data. Check your FastAPI server."
      );
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    void loadDashboard();

    const interval = setInterval(() => {
      void loadDashboard();
    }, 15000);

    return () => clearInterval(interval);

  }, []);

  const filteredReadings = useMemo(
    () =>
      selectedBuilding === 0
        ? readings
        : readings.filter(
            (reading) =>
              reading.building_id === selectedBuilding
          ),
    [readings, selectedBuilding]
  );

  const filteredAlerts = useMemo(
    () =>
      selectedBuilding === 0
        ? alerts
        : alerts.filter(
            (alert) =>
              alert.building_id === selectedBuilding
          ),
    [alerts, selectedBuilding]
  );

  const averageTemperature =
    filteredReadings.length > 0
      ? (
          filteredReadings.reduce(
            (sum, reading) => sum + reading.temperature,
            0
          ) / filteredReadings.length
        ).toFixed(1)
      : "—";

  const selectedEnergy = filteredReadings.reduce(
    (sum, reading) => sum + reading.energy_kwh,
    0
  );

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <Zap size={26} />
          <span>EnergyCloud</span>
        </div>

        <div className="sidebar-label">MONITORING</div>

        <div className="nav-item active">
          <Activity size={18} />
          <span>Dashboard</span>
        </div>

        <div className="sidebar-footer">
          <span className="status-dot" />
          Azure Cloud Project
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <h1>Energy Monitoring Dashboard</h1>
            <p>
              Smart building electricity consumption analytics
            </p>
            <p>Simulated sensor data · Auto-refresh every 15 seconds</p>
          </div>

          <button
            className="refresh-button"
            onClick={() => void loadDashboard()}
            disabled={loading}
          >
            <RefreshCw size={17} />
            {loading ? "Refreshing..." : "Refresh"}
          </button>
        </header>

        {error && <div className="error-banner">{error}</div>}

        <div className="filter-row">
          <label htmlFor="building-select">Building</label>

          <select
            id="building-select"
            value={selectedBuilding}
            onChange={(event) =>
              setSelectedBuilding(Number(event.target.value))
            }
          >
            <option value={0}>All Buildings</option>

            {buildings.map((building) => (
              <option key={building.id} value={building.id}>
                {building.name}
              </option>
            ))}
          </select>
        </div>

        {loading && !summary ? (
          <div className="loading-message">
            Loading dashboard...
          </div>
        ) : (
          <>
            <section className="stats-grid">
              <StatCard
                title="Energy in displayed readings"
                value={`${selectedEnergy.toFixed(1)} kWh`}
                icon={<Zap size={20} />}
                subtitle="Most recent readings returned by API"
              />

              <StatCard
                title="Buildings"
                value={
                  selectedBuilding === 0
                    ? summary?.total_buildings ?? 0
                    : 1
                }
                icon={<Building2 size={20} />}
                subtitle="Monitored buildings"
              />

              <StatCard
                title="Average Temperature"
                value={`${averageTemperature} °C`}
                icon={<Thermometer size={20} />}
                subtitle="Average of displayed readings"
              />

              <StatCard
                title="Recent Alerts"
                value={filteredAlerts.length}
                icon={<AlertTriangle size={20} />}
                subtitle="Up to 50 recent alerts"
              />
            </section>

            <section className="dashboard-section">
              <EnergyChart readings={filteredReadings} />
            </section>

            <section className="dashboard-section">
              <AlertsTable
                alerts={filteredAlerts}
                buildings={buildings}
              />
            </section>
            <section className="dashboard-section">
              <ReportExport buildings={buildings} />
            </section>
          </>
        )}
      </main>
    </div>
  );
}
