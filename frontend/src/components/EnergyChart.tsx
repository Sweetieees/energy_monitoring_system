import {
  ResponsiveContainer,
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
} from "recharts";

import type { EnergyReading } from "../types";

interface Props {
  readings: EnergyReading[];
}

export default function EnergyChart({ readings }: Props) {
  const chartData = [...readings]
    .sort(
      (a, b) =>
        new Date(a.timestamp).getTime() -
        new Date(b.timestamp).getTime()
    )
    .map((reading) => ({
      time: new Date(reading.timestamp).toLocaleString(),
      energy: reading.energy_kwh,
    }));

  return (
    <div className="chart-card">
      <h3>Energy Consumption</h3>
      <p className="card-description">
        Energy consumed per 15-minute interval
      </p>

      {chartData.length === 0 ? (
        <p>No readings available.</p>
      ) : (
        <div className="chart-container">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={chartData}>
              <CartesianGrid
                strokeDasharray="3 3"
                stroke="#e2e8f0"
              />
              <XAxis
                dataKey="time"
                tick={{ fontSize: 11 }}
                minTickGap={45}
              />
              <YAxis tick={{ fontSize: 12 }} />
              <Tooltip />
              <Line
                type="monotone"
                dataKey="energy"
                stroke="#2563eb"
                strokeWidth={2}
                dot={false}
                name="Energy (kWh)"
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
}
