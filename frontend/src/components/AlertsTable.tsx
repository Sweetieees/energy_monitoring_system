import { AlertTriangle } from "lucide-react";
import type { Alert, Building } from "../types";

interface Props {
  alerts: Alert[];
  buildings: Building[];
}

export default function AlertsTable({
  alerts,
  buildings,
}: Props) {
  const buildingNames = new Map(
    buildings.map((building) => [
      building.id,
      building.name,
    ])
  );

  return (
    <div className="chart-card">
      <h3>Recent Anomaly Alerts</h3>
      <p className="card-description">
        High energy consumption events
      </p>

      {alerts.length === 0 ? (
        <p>No alerts found.</p>
      ) : (
        <div className="table-wrapper">
          <table className="alerts-table">
            <thead>
              <tr>
                <th>Building</th>
                <th>Alert</th>
                <th>Severity</th>
                <th>Date</th>
              </tr>
            </thead>

            <tbody>
              {alerts.map((alert) => (
                <tr key={alert.id}>
                  <td>
                    {buildingNames.get(alert.building_id) ??
                      "Unknown"}
                  </td>
                  <td>
                    <span className="alert-message">
                      <AlertTriangle size={15} />
                      {alert.message}
                    </span>
                  </td>
                  <td>
                    <span className="severity-badge">
                      {alert.severity}
                    </span>
                  </td>
                  <td>
                    {new Date(
                      alert.created_at
                    ).toLocaleString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
