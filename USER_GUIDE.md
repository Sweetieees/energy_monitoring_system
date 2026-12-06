# EnergyCloud — User Guide

JUNIA ISEN Lille | Cloud Computing Project | Team 11 | December 2026

## 1. Introduction

EnergyCloud is a smart building energy monitoring application that visualizes simulated sensor measurements, identifies abnormal energy consumption and exports historical data as CSV reports. The demonstration monitors the Library, Gymnasium and Classroom Block.

## 2. Accessing the application

Open the [EnergyCloud dashboard](https://web-energy-6875cf3d9a.azurewebsites.net) in a modern browser with an internet connection. No local software installation is required. The dashboard retrieves data from the [backend API](https://api-energy-6875cf3d9a.azurewebsites.net). The [API health endpoint](https://api-energy-6875cf3d9a.azurewebsites.net/api/health) can be used to check backend availability.

## 3. Dashboard overview

The dashboard provides an overview of building energy consumption, historical sensor measurements and anomaly alerts. Summary indicators include the total number of readings, cumulative recorded energy consumption in kWh and the number of detected alerts. These indicators describe the recorded dataset, not necessarily a building's current instantaneous power demand.

### 3.1 Building filters

1. Open the dashboard and locate the building selector.
2. Select the Library, Gymnasium or Classroom Block to focus on that building.
3. Review the displayed readings and charts for the selected building.
4. Return to the all-buildings view when a global overview is required.

### 3.2 Energy readings

Historical charts allow users to observe consumption patterns and identify unusual values. Readings are timestamped and associated with a building. Energy consumption is expressed in kWh. Compare measurements over time and use the building filter to investigate a particular location.

The deployed Azure Function generates three simulated readings every five minutes (one per building). The dashboard refreshes its data automatically; refresh the page if the displayed information appears stale. The data is simulated and must not be interpreted as actual municipal meter readings.

## 4. Anomaly alerts

The backend compares incoming energy readings against building-specific thresholds.

| Building | Energy threshold |
|---|---:|
| Library | 15 kWh |
| Gymnasium | 20 kWh |
| Classroom Block | 12 kWh |

A reading exceeding its configured threshold is classified as anomalous. For example, a Library reading of 8.5 kWh is normal, while a reading of 25.5 kWh triggers an alert. Both cases were tested during deployment validation.

To investigate an alert, identify the affected building and timestamp, inspect the associated reading and compare it with historical measurements. An alert indicates a threshold violation, not a confirmed equipment failure. EnergyCloud does not automatically control heating equipment.

## 5. CSV reports

1. Open the dashboard and locate the report export control.
2. Request a CSV report and wait for generation to complete.
3. Use the available download control to retrieve the report.
4. Open the downloaded file in Excel, LibreOffice Calc or another CSV-compatible tool.

The backend generates reports from PostgreSQL data and stores them in Azure Blob Storage. Users do not need Azure credentials to use the application's report interface. A production export containing 2,293 readings (123,503 bytes) was successfully generated and downloaded during testing. Do not assume the selected dashboard filter restricts the export unless the interface explicitly indicates this.

Reports are eligible for transition to Cool storage after more than 30 days without modification and deletion after more than 365 days without modification. These policies apply to generated files, not the underlying database readings.

## 6. Troubleshooting

| Problem | Suggested action |
|---|---|
| Dashboard does not load | Check internet connectivity, reload the page and verify the backend health endpoint. |
| Charts or readings are empty | Check the selected building, refresh the dashboard and verify backend availability. |
| New readings do not appear | Allow at least one five-minute ingestion interval; ask the project administrator to inspect Function execution logs if the issue persists. |
| CSV generation or download fails | Retry once and contact the administrator if the error persists. |
| Unexpected anomaly | Compare the reading with the building threshold and historical data. |

## 7. Limitations and responsible use

The application is an academic demonstration using simulated data. Threshold-based anomaly detection is not a predictive maintenance model. The deployment uses shared single-instance compute capacity and is not designed for mission-critical operation. Do not submit confidential information to the demonstration or attempt to access protected ingestion endpoints.

## 8. Project resources

- [Application repository](https://github.com/Sweetieees/energy_monitoring_system)
- [Infrastructure repository](https://github.com/Sweetieees/energy_monitoring_infrastructure)
- [API documentation](https://api-energy-6875cf3d9a.azurewebsites.net/docs) (if enabled in the deployed configuration)

Configuration and functionality are based on project validation in December 2026. Screenshots of the dashboard, building selector, alerts and CSV controls may be added after checking the live interface.
