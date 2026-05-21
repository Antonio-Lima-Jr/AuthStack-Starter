"""FastAPI application entrypoint placeholder."""

import logging
from math import log

logging.basicConfig(level=logging.INFO)

from fastapi import FastAPI

app = FastAPI(title="PDV Distribuidora API")

@app.get("/")
def health_check():
    """Health check endpoint."""
    logging.info("Health check requested")
    return {"status": "ok"}

from .core.config import settings  # noqa: E402

@app.get("/config")
def get_config():
    """Endpoint to retrieve current configuration settings."""
    logging.info("Retrieving configuration settings")
    data = settings.model_dump()
    data.pop("keycloak_client_secret", None)
    return data
