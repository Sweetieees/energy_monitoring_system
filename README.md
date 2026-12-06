# EnergyCloud — Smart Building Energy Monitoring System

EnergyCloud is a cloud-native energy monitoring platform designed to collect, process, visualize and analyze energy consumption across multiple buildings. The platform integrates automated sensor data ingestion, anomaly detection, interactive dashboards and cloud-based reporting using Microsoft Azure.

Developed as part of the Cloud Computing project at **JUNIA ISEN Lille — Team 11**.

## 1. Project Objectives

- Monitor building energy consumption through a centralized platform.
- Automate the collection and ingestion of simulated sensor data.
- Detect abnormal energy consumption using building-specific thresholds.
- Provide interactive dashboards and downloadable CSV reports.
- Deploy a secure, containerized and observable cloud application.
- Manage cloud infrastructure using Infrastructure as Code.

## 2. Application Architecture

```mermaid
flowchart TD
    U[Users] --> F[React Frontend]
    F -->|HTTPS REST API| B[FastAPI Backend]
    S[Azure Functions] -->|Authenticated sensor ingestion| B
    B -->|Private Endpoint| DB[(Azure PostgreSQL)]
    B -->|Managed Identity| ST[Azure Blob Storage]
    KV[Azure Key Vault] -. Secure configuration .-> B
    KV -. Ingestion API key .-> S
    ACR[Azure Container Registry] -. Container image .-> B
    ACR -. Container image .-> F
    B --> AI[Application Insights]
    S --> AI
    AI --> LA[Log Analytics Workspace]
    DB --> LA
    B --> LA
    F --> LA
    S --> LA
```

## 3. Main Features

### Energy Monitoring

- Centralized monitoring of multiple buildings.
- Energy consumption and temperature measurements.
- Building-specific filtering.
- Historical energy consumption visualization.
- Aggregated energy consumption indicators.

### Automated Data Ingestion

An Azure Function executes every five minutes and generates simulated sensor measurements for the monitored buildings.

Measurements are transmitted to the backend through an authenticated REST API, validated and stored in PostgreSQL.

### Anomaly Detection

Energy consumption is evaluated against building-specific thresholds.

| Building | Type | Threshold |
|---|---|---:|
| Library | Education | 15 kWh |
| Gymnasium | Sports | 20 kWh |
| Classroom Block | Education | 12 kWh |

Measurements exceeding the configured threshold generate anomaly alerts.

### Reporting

- CSV report generation.
- Cloud-based report storage using Azure Blob Storage.
- Report downloads through the backend API.
- Managed identity authentication for storage access.

## 4. Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite |
| Backend | Python 3.12, FastAPI, Uvicorn |
| Database | PostgreSQL, SQLAlchemy |
| Data ingestion | Azure Functions |
| Cloud storage | Azure Blob Storage |
| Containerization | Docker, Docker Compose |
| Container registry | Azure Container Registry |
| Hosting | Azure App Service |
| Security | Azure Key Vault, Managed Identities, RBAC |
| Monitoring | Azure Monitor, Application Insights, OpenTelemetry |
| Infrastructure | Terraform |
| Version control | Git, GitHub |

## 5. Repository Structure

```text
energy_monitoring_system/
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── simulator.py
│   ├── seed.py
│   ├── report_service.py
│   ├── storage_service.py
│   ├── telemetry.py
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
├── functions/
│   ├── function_app.py
│   ├── host.json
│   └── requirements.txt
├── docs/
├── docker-compose.yml
├── .env.example
├── .gitignore
└── README.md
```

## 6. Getting Started

### Prerequisites

- Git
- Python 3.12
- Node.js and npm
- Docker and Docker Compose
- PostgreSQL for non-containerized local development

### Clone the Repository

```bash
git clone https://github.com/Sweetieees/energy_monitoring_system.git
cd energy_monitoring_system
```

### Environment Configuration

Use `.env.example` as a reference to configure the required environment variables for local development.

Depending on the execution environment, configuration includes:

- `DATABASE_URL`
- `INGESTION_API_KEY`
- `FRONTEND_ORIGINS`
- `AZURE_STORAGE_ACCOUNT_URL`
- `AZURE_STORAGE_CONTAINER`
- `APPLICATIONINSIGHTS_CONNECTION_STRING`
- `OTEL_SERVICE_NAME`

Application Insights configuration is optional for local development.

Never commit credentials, API keys, database passwords or environment files containing secrets.

### Run with Docker Compose

After configuring the environment variables required by the Compose file:

```bash
docker compose up --build
```

### Run the Backend Locally

```bash
cd backend
python -m venv .venv
```

Activate the virtual environment.

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

Install dependencies and start the API:

```bash
pip install -r requirements.txt
python -m uvicorn main:app --host 127.0.0.1 --port 8000
```

Interactive API documentation:

http://localhost:8000/docs

### Run the Frontend Locally

```bash
cd frontend
npm install
npm run dev
```

Configure `VITE_API_URL` to point to the running backend.

## 7. REST API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Backend health status |
| GET | `/api/buildings` | Retrieve monitored buildings |
| GET | `/api/readings` | Retrieve energy measurements |
| GET | `/api/summary` | Retrieve aggregated energy indicators |
| GET | `/api/alerts` | Retrieve anomaly alerts |

Additional ingestion and reporting endpoints are documented through FastAPI's interactive OpenAPI documentation.

## 8. Azure Deployment

The production application is deployed using containerized Azure App Services.

- Backend container: `energycloud-backend:v3`
- Frontend container: `energycloud-frontend:v2`
- Automated ingestion: Azure Functions
- Database: Azure Database for PostgreSQL Flexible Server
- Report storage: Azure Blob Storage

Infrastructure provisioning and configuration are maintained in the separate `energy_monitoring_infrastructure` repository.

### Live Application

Frontend:

https://web-energy-6875cf3d9a.azurewebsites.net

Backend API:

https://api-energy-6875cf3d9a.azurewebsites.net

Health endpoint:

https://api-energy-6875cf3d9a.azurewebsites.net/api/health

The availability of these endpoints depends on the Azure resources remaining active.

## 9. Security

The application implements the following security mechanisms:

- HTTPS communication.
- API key authentication for sensor ingestion.
- Azure Key Vault references for sensitive configuration.
- User-assigned managed identities.
- Role-based access control.
- Private PostgreSQL connectivity.
- Managed identity authentication for Azure Container Registry and Blob Storage.
- Non-root backend container execution.
- Restricted deployment authentication.

## 10. Monitoring and Observability

EnergyCloud integrates Azure Monitor for centralized operational monitoring.

- Application Insights integration.
- OpenTelemetry instrumentation for the backend.
- HTTP request and error logging.
- Azure Functions execution logs.
- PostgreSQL diagnostic logs.
- Centralized Log Analytics Workspace.
- Backend HTTP server error alert.
- SQLAlchemy dependency instrumentation.
- Cost-conscious trace sampling.

## 11. Validation Results

The deployed application was successfully tested for:

- Backend health and availability.
- Building retrieval.
- Energy reading retrieval.
- Aggregated energy indicators.
- Authenticated sensor ingestion.
- Anomaly detection.
- Automated periodic data ingestion.
- CSV report generation and download.
- Centralized diagnostic log collection.

A production validation snapshot recorded:

| Indicator | Result |
|---|---:|
| Monitored buildings | 3 |
| Energy readings | 2,424 |
| Total recorded energy | 19,745.86 kWh |
| Anomaly alerts | 47 |

These values evolve as additional sensor measurements are generated.

## 12. Continuous Integration and Continuous Deployment (CI/CD)

EnergyCloud implements an automated CI/CD pipeline using GitHub Actions to ensure application quality, reproducibility, and secure cloud deployment.

### Continuous Integration

The CI pipeline runs automatically on feature branch pushes, pushes to `main`, and pull requests targeting `main`.

It performs:

- Python dependency installation and syntax validation.
- Automated FastAPI tests.
- React and TypeScript production builds.
- Backend and frontend Docker image builds.

### Continuous Deployment

Following successful CI checks, pushes to the `main` branch trigger the production deployment workflow.

The deployment pipeline is configured to:

1. Authenticate to Microsoft Azure using OpenID Connect (OIDC).
2. Build production-ready backend and frontend Docker images.
3. Tag images using the Git commit SHA for version traceability.
4. Push container images to Azure Container Registry.
5. Update the Azure App Service container configurations.
6. Verify backend health, database connectivity, and frontend availability.

Authentication uses a federated user-assigned managed identity with scoped Azure RBAC permissions, eliminating the need for long-lived Azure deployment credentials in GitHub.

**Validation status:** Automated CI checks have passed successfully. 

## 13. Known Limitations and Future Improvements

- Sensor measurements are currently simulated.
- Anomaly detection uses configurable thresholds rather than predictive machine learning.
- Advanced distributed tracing and Application Insights telemetry delivery require further validation.
- Key Vault audit log delivery has not yet been confirmed.
- Future versions could integrate physical IoT sensors, predictive analytics and automated energy optimization.

## 14. Project Team

**JUNIA ISEN Lille — Team 11**
1. Gifty Naa Teki AKUETTEH
2. Nisy Adjei ACHEAMPONG
3. Gabriel Nii Attoh QUAYE
4. Derrick MARFO

Cloud Computing Project — Academic Year 2026–2027

Developed for academic and educational purposes.
