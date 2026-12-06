import logging
import os

from dotenv import load_dotenv

load_dotenv()

logger = logging.getLogger(__name__)

_telemetry_enabled = False


def configure_telemetry() -> bool:
    global _telemetry_enabled

    if _telemetry_enabled:
        return True

    connection_string = os.getenv(
        "APPLICATIONINSIGHTS_CONNECTION_STRING"
    )

    if not connection_string:
        logger.info(
            "Application Insights is not configured. "
            "Telemetry is disabled."
        )
        return False

    from azure.monitor.opentelemetry import configure_azure_monitor
    from opentelemetry.sdk.resources import Resource

    configure_azure_monitor(
        connection_string=connection_string,
        resource=Resource.create({
            "service.name": os.getenv(
                "OTEL_SERVICE_NAME",
                "energycloud-backend"
            )
        }),
        sampling_ratio=0.1,
        enable_live_metrics=False,
        instrumentation_options={
            "azure_sdk": {"enabled": True},
            "fastapi": {"enabled": True},
            "requests": {"enabled": True},
            "psycopg2": {"enabled": False},
            "django": {"enabled": False},
            "flask": {"enabled": False},
        },
    )

    _telemetry_enabled = True

    logger.info("Azure Monitor telemetry initialized.")

    return True


def instrument_database(engine) -> None:
    if not _telemetry_enabled:
        return

    from opentelemetry.instrumentation.sqlalchemy import (
        SQLAlchemyInstrumentor,
    )

    SQLAlchemyInstrumentor().instrument(
        engine=engine,
        enable_commenter=False,
    )

    logger.info("SQLAlchemy instrumentation initialized.")
