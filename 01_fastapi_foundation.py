from fastapi import FastAPI
import uvicorn
from fastapi import requests

app = FastAPI(
    title="Swiggy order services",
    description=(
        'Internal API for managing orders'
        'Handle creation, tracking of delivery system'
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

@app.get("/")
def read_root():
    """Root endpoint - health check"""
    return {"message": "Welcome to the FastAPI application!", "satus": "healthy"}

@app.get('/about')
def about():
    """About endpoint - returns information about the API"""
    return {
        "name": "Swiggy Order Services",
        "version": "1.0.0",
        "description": "Internal API for managing orders and tracking delivery system."
    }
