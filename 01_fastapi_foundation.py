from fastapi import FastAPI
import uvicorn
from fastapi import Request

app = FastAPI(
    title="Swiggy order services",
    description=(
       "Internal API for managing orders" ' '
              "Handle creation, tracking of delivery systems"
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)

@app.get("/")
def read_root():
    """Root endpoint - Health check"""
    # FastAPI converts this dict into JSON
    return {"message": "Welcome to swiggy Order service", "status": "healthy"}

@app.get("/about")
def about():
    """Returns API metadata"""
    return {
        "service": "order-service",
        "team":"backend platform",
        "region": "ap-south-1",
        "version": "1.2.2"
    }


@app.get("/orders")
def list_orders():
    """List recent orders"""
    return {
        "orders": [
            {"id": 1, "item": "Butter Chicken", "status":"delivered" },
            {"id": 2, "item": "Masala Dosa", "status":"preparing" },
            {"id": 3, "item": "Paneer Tikka", "status":"delivered" },
        ]
    }

@app.get("/orders/status")
def order_status():
    """Get order status"""
    return {
        "total_today": 2_340_23,
        "top_city": "Bengaluru"
    }

@app.get("/debug/request-info")
async def request_info(request: Request):
    """Inspect the raw request object"""
    return {
        "method":request.method,
        "url": str(request.url),
        "headers": dict(request.headers),
        "path_params": request.path_params,
        "query_params": dict(request.query_params),
    }
