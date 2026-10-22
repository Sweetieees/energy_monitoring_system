import { useState } from "react";
import axios from "axios";
import { Download, FileSpreadsheet } from "lucide-react";

import type { Building } from "../types";

interface Props {
  buildings: Building[];
}

const API_URL = import.meta.env.VITE_API_URL;

function todayUTC() {
  return new Date().toISOString().slice(0, 10);
}

function sevenDaysAgoUTC() {
  return new Date(Date.now() - 7 * 86400000)
    .toISOString()
    .slice(0, 10);
}

export default function ReportExport({ buildings }: Props) {
  const [buildingId, setBuildingId] = useState("all");
  const [startDate, setStartDate] = useState(sevenDaysAgoUTC());
  const [endDate, setEndDate] = useState(todayUTC());
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  async function generateReport() {
    setLoading(true);
    setMessage("");
    setError("");

    try {
      const params: Record<string, string> = {
        start_date: startDate,
        end_date: endDate,
      };

      if (buildingId !== "all") {
        params.building_id = buildingId;
      }

      const response = await axios.post(
        `${API_URL}/api/reports/export`,
        null,
        { params }
      );

      const filename: string = response.data.filename;

      const downloadResponse = await axios.get(
        `${API_URL}${response.data.download_path}`,
        { responseType: "blob" }
      );

      const url = URL.createObjectURL(downloadResponse.data);
      const link = document.createElement("a");

      link.href = url;
      link.download = filename;
      document.body.appendChild(link);
      link.click();
      link.remove();

      URL.revokeObjectURL(url);

      setMessage("Report saved to Azure and downloaded!");
    } catch (err) {
      console.error(err);
      setError("Failed to generate report. Check the backend.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="chart-card">
      <div className="report-heading">
        <FileSpreadsheet size={22} />
        <div>
          <h3>Export Energy Report</h3>
          <p className="card-description">
            Generate a CSV report stored in Azure Blob Storage
          </p>
        </div>
      </div>

      <div className="report-controls">
        <div>
          <label htmlFor="report-building">Building</label>
          <select
            id="report-building"
            value={buildingId}
            onChange={(e) => setBuildingId(e.target.value)}
          >
            <option value="all">All Buildings</option>
            {buildings.map((building) => (
              <option key={building.id} value={building.id}>
                {building.name}
              </option>
            ))}
          </select>
        </div>

        <div>
          <label htmlFor="start-date">Start date (UTC)</label>
          <input
            id="start-date"
            type="date"
            value={startDate}
            onChange={(e) => setStartDate(e.target.value)}
          />
        </div>

        <div>
          <label htmlFor="end-date">End date (UTC)</label>
          <input
            id="end-date"
            type="date"
            value={endDate}
            onChange={(e) => setEndDate(e.target.value)}
          />
        </div>
      </div>

      <button
        className="export-button"
        onClick={generateReport}
        disabled={
          loading ||
          !startDate ||
          !endDate ||
          startDate > endDate
        }
      >
        <Download size={18} />
        {loading ? "Generating..." : "Generate CSV Report"}
      </button>

      {message && <p className="success-message">{message}</p>}
      {error && <p className="error-message">{error}</p>}
    </div>
  );
}
