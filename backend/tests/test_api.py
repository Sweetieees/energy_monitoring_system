import os
import unittest

os.environ["DATABASE_URL"] = "sqlite:///:memory:"
os.environ["INGESTION_API_KEY"] = "ci-test-key"
os.environ["FRONTEND_ORIGINS"] = "http://localhost:5173"
os.environ["APPLICATIONINSIGHTS_CONNECTION_STRING"] = ""

from fastapi.testclient import TestClient
from main import app


class TestEnergyCloudAPI(unittest.TestCase):

    def setUp(self):
        self.client = TestClient(app)

    def test_health_endpoint(self):
        response = self.client.get("/api/health")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "healthy")

    def test_openapi_schema(self):
        response = self.client.get("/openapi.json")

        self.assertEqual(response.status_code, 200)
        self.assertIn("paths", response.json())

    def test_required_endpoints(self):
        response = self.client.get("/openapi.json")
        paths = response.json()["paths"]

        required_paths = [
            "/api/health",
            "/api/buildings",
            "/api/readings",
            "/api/summary",
            "/api/alerts",
        ]

        for path in required_paths:
            with self.subTest(path=path):
                self.assertIn(path, paths)

    def test_unknown_endpoint(self):
        response = self.client.get("/api/nonexistent")

        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()