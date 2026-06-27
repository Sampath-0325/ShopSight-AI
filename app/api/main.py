"""
ShopSight AI
FastAPI Backend Entry Point
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.db import (
    initialize_database,
    check_database_health
)

from app.api.routes.products import router as products_router
from app.api.routes.analytics import router as analytics_router
from app.api.routes.export import router as export_router


# ==========================================================
# APPLICATION LIFECYCLE
# ==========================================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    print("\nInitializing ShopSight AI...")

    initialize_database()

    print(
        "Database Status:",
        check_database_health()
    )

    yield

    print("\nShutting Down ShopSight AI...")


# ==========================================================
# FASTAPI APP
# ==========================================================

app = FastAPI(

    title="ShopSight AI",

    description="""
    Product Intelligence &
    Market Analytics Platform
    """,

    version="1.0.0",

    lifespan=lifespan
)


# ==========================================================
# CORS
# ==========================================================

app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]
)


# ==========================================================
# ROUTERS
# ==========================================================

app.include_router(

    products_router,

    prefix="/api/products",

    tags=["Products"]
)

app.include_router(

    analytics_router,

    prefix="/api/analytics",

    tags=["Analytics"]
)

app.include_router(

    export_router,

    prefix="/api/export",

    tags=["Exports"]
)


# ==========================================================
# ROOT
# ==========================================================

@app.get("/")
async def root():

    return {

        "application":
            "ShopSight AI",

        "version":
            "1.0.0",

        "status":
            "running"
    }


# ==========================================================
# HEALTH CHECK
# ==========================================================

@app.get("/health")
async def health_check():

    return {

        "database":
            check_database_health(),

        "api":
            True
    }


# ==========================================================
# DASHBOARD STATS
# ==========================================================

@app.get("/stats")
async def stats():

    return {

        "application":
            "ShopSight AI",

        "modules": [

            "Scraper",

            "Analytics",

            "Exports",

            "Dashboard",

            "API"
        ]
    }


# ==========================================================
# RUN SERVER
# ==========================================================

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(

        "app.api.main:app",

        host="0.0.0.0",

        port=8000,

        reload=True
    )