#  EnergyCloud — Smart Building Energy Monitoring System

##  Project Overview

EnergyCloud is an end-to-end, cloud-based energy monitoring platform designed to collect, process, store and visualize energy consumption data from smart buildings.

The platform simulates IoT sensor measurements, processes incoming data through a REST API, detects abnormal energy consumption and provides an interactive dashboard for monitoring building performance.

Developed as part of my Master's in Big Data at JUNIA ISEN, this project demonstrates the practical integration of data engineering, full-stack development and Microsoft Azure cloud services.

##  Project Objectives

- Design an end-to-end data ingestion and processing pipeline.
- Monitor energy consumption across multiple buildings.
- Detect abnormal consumption using threshold-based anomaly detection.
- Provide interactive dashboards for energy performance analysis.
- Automate sensor data generation using serverless computing.
- Generate and store CSV reports in cloud storage.
- Deploy a complete application on Microsoft Azure.

##  Key Features

### Energy Monitoring Dashboard

- Interactive visualization of electricity consumption.
- Automatic dashboard refresh every 15 seconds.
- Building-specific filtering.
- Energy consumption and temperature KPIs.
- Recent anomaly alerts.

### Data Engineering Pipeline

- Simulated IoT sensor data generation.
- Data ingestion through REST API endpoints.
- Data validation and processing.
- Centralized relational data storage.
- Historical data retrieval and aggregation.

### Anomaly Detection

- Building-specific energy consumption thresholds.
- Automatic identification of abnormal energy consumption.
- Storage and visualization of anomaly alerts.

### Cloud Reporting

- CSV report generation.
- Report storage using Azure Blob Storage.
- Downloadable energy consumption reports.

### Cloud Deployment

- Independently hosted frontend and backend applications.
- Managed PostgreSQL database.
- Serverless sensor simulation using Azure Functions.
- Environment-based application configuration.

## System Architecture

The application follows a layered architecture that separates data ingestion, processing, storage and visualization.

```mermaid
flowchart TD
    A[Simulated IoT Sensors] --> B[Azure Functions]
    B -->|HTTP Requests| C[FastAPI Backend]
    C --> D[Data Validation and Processing]
    D --> E[Anomaly Detection]
    D --> F[(Azure PostgreSQL)]
    E --> F
    F --> C
    C -->|REST API| G[React Dashboard]
    C --> H[CSV Report Generation]
    H --> I[Azure Blob Storage]
    G --> J[End User]
```

##  Technology Stack

| Layer                | Technologies                             |
| -------------------- | ---------------------------------------- |
| Frontend             | React, TypeScript, Vite, Recharts, Axios |
| Backend              | Python, FastAPI, SQLAlchemy, Pydantic    |
| Database             | PostgreSQL                               |
| Data Processing      | Python, SQL                              |
| Cloud Computing      | Microsoft Azure                          |
| Application Hosting  | Azure App Service                        |
| Serverless Computing | Azure Functions                          |
| Object Storage       | Azure Blob Storage                       |
| Containerization     | Docker                                   |
| Version Control      | Git, GitHub                              |

##  Dataset

The platform uses simulated IoT sensor data representing energy consumption across three buildings.

| Building        | Category  | Energy Alert Threshold |
| --------------- | --------- | ---------------------- |
| Library         | Education | 15 kWh                 |
| Gymnasium       | Sports    | 20 kWh                 |
| Classroom Block | Education | 12 kWh                 |

The initial dataset contains 2,016 simulated energy readings, representing measurements collected at 15-minute intervals.

The system supports additional data ingestion to simulate continuous building monitoring.

##  Database Design

The PostgreSQL database is organized around three main entities:

- **buildings:** Building information and energy consumption thresholds.
- **energy_readings:** Historical and incoming sensor measurements.
- **alerts:** Detected energy consumption anomalies.

```mermaid
erDiagram
    BUILDINGS ||--o{ ENERGY_READINGS : contains
    BUILDINGS ||--o{ ALERTS : generates
```

##  REST API

The backend exposes REST API endpoints for data retrieval, monitoring and reporting.

| Method | Endpoint                           | Description                               |
| ------ | ---------------------------------- | ----------------------------------------- |
| GET    | `/api/health`                      | Check API availability                    |
| GET    | `/api/buildings`                   | Retrieve monitored buildings              |
| GET    | `/api/readings`                    | Retrieve energy readings                  |
| GET    | `/api/summary`                     | Retrieve aggregated monitoring statistics |
| GET    | `/api/alerts`                      | Retrieve anomaly alerts                   |
| GET    | `/api/reports/download/{filename}` | Download a generated report               |

Additional API functionality supports sensor data ingestion and CSV report generation.

FastAPI also provides interactive API documentation through the `/docs` endpoint.

##  Azure Cloud Infrastructure

| Azure Service                 | Purpose                          |
| ----------------------------- | -------------------------------- |
| Azure App Service             | Hosting the React frontend       |
| Azure App Service             | Hosting the FastAPI backend      |
| Azure Database for PostgreSQL | Managed relational data storage  |
| Azure Blob Storage            | Persistent CSV report storage    |
| Azure Functions               | Automated sensor data generation |

The cloud architecture separates application hosting, database management, object storage and serverless computing into dedicated services.

##  Getting Started

### Prerequisites

- Python
- Node.js and npm
- PostgreSQL
- Docker
- Git
- Azure account for cloud deployment

### 1. Clone the Repository

```bash
git clone <repository-url>
cd <repository-directory>
```

### 2. Configure the Backend

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a backend `.env` file with the appropriate configuration:

```env
DATABASE_URL=your_postgresql_connection_string
INGESTION_API_KEY=your_api_key
AZURE_STORAGE_CONNECTION_STRING=your_storage_connection_string
AZURE_STORAGE_CONTAINER=energy-reports
FRONTEND_ORIGINS=http://localhost:5173
```

Ensure that the PostgreSQL database is running and initialized before starting the backend.

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The backend will be available at:

```text
http://localhost:8000
```

### 4. Configure the Frontend

Open a new terminal:

```bash
cd frontend
npm install
```

Create a `.env` file:

```env
VITE_API_URL=http://localhost:8000
```

Start the development server:

```bash
npm run dev
```

Access the dashboard at:

```text
http://localhost:5173
```

##  Security and Configuration

The application uses environment variables to manage database credentials, API keys and cloud storage connection strings.

Security considerations include:

- API key authentication for sensor data ingestion.
- CORS configuration for authorized frontend origins.
- PostgreSQL firewall rules.
- Encrypted PostgreSQL connections in Azure.
- Separation of application code and sensitive configuration.

Sensitive credentials and environment files are excluded from version control.

##  Application Screenshots

### Energy Monitoring Dashboard
<img width="1807" height="908" alt="image" src="https://github.com/user-attachments/assets/87469045-4dae-4f8a-9ac8-4b92564db47c" />


### Anomaly Detection
<img width="1562" height="780" alt="image" src="https://github.com/user-attachments/assets/4ebb8ae3-cf94-41f9-8f1c-31eb04573665" />


##  Live Deployment

Frontend: [https://energy-frontend-g11.azurewebsites.net](https://energy-frontend-g11.azurewebsites.net)

**Note:** Cloud resources may be temporarily stopped when the application is not in use to optimize Azure costs.

##  Technical Challenges and Solutions

| Challenge                                           | Solution                                                             |
| --------------------------------------------------- | -------------------------------------------------------------------- |
| PostgreSQL connectivity issues                      | Configured database networking and firewall access                   |
| Frontend API requests returning HTML                | Corrected the production API base URL and rebuilt the frontend       |
| Cross-origin API requests blocked                   | Configured authorized frontend origins through environment variables |
| Windows-to-Linux deployment archive incompatibility | Generated deployment archives using Unix-compatible file paths       |
| Secure cloud configuration                          | Managed credentials through environment variables                    |
| Continuous sensor data generation                   | Designed a timer-triggered serverless ingestion mechanism            |

##  Key Learning Outcomes

Through this project, I gained practical experience in:

- Designing end-to-end data engineering pipelines.
- Developing REST APIs with FastAPI.
- Relational database design and SQL-based data processing.
- Building interactive monitoring dashboards.
- Deploying full-stack applications on Microsoft Azure.
- Integrating managed databases and cloud storage.
- Implementing serverless computing.
- Troubleshooting cloud networking, deployment and application configuration.
- Managing cloud resource consumption and deployment costs.

##  Future Improvements

- Integrate real IoT devices using MQTT or LoRaWAN.
- Implement machine learning-based anomaly detection.
- Develop energy consumption forecasting models.
- Introduce event-driven ingestion using Azure Event Hubs.
- Implement automated CI/CD pipelines with GitHub Actions.
- Integrate Azure Monitor and Application Insights.
- Add user authentication and role-based access control.
- Implement infrastructure as code using Terraform or Bicep.

##  Author

**Gifty Akuetteh**

Master's Student in Big Data — JUNIA ISEN, Lille, France

Interests: Data Engineering, Big Data, Artificial Intelligence and Cloud Computing.

##  Academic Context

This project was developed as part of the Cloud Computing module of the Master's in Big Data programme at JUNIA ISEN.

---

 If you find this project interesting, feel free to star the repository!
