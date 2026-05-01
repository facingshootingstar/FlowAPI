"""
FlowAPI — API Marketplace & Gateway
FastAPI backend application.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pathlib import Path

from app.routers import apis, keys, analytics, playground
from app.core.config import settings

app = FastAPI(
    title="FlowAPI",
    description="API Marketplace & Gateway — Create, publish, and manage APIs with built-in rate limiting, analytics, and documentation.",
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API routes
app.include_router(apis.router, prefix="/api/v1/apis", tags=["APIs"])
app.include_router(keys.router, prefix="/api/v1/keys", tags=["API Keys"])
app.include_router(analytics.router, prefix="/api/v1/analytics", tags=["Analytics"])
app.include_router(playground.router, prefix="/api/v1/playground", tags=["Playground"])

# Serve frontend
frontend_path = Path(__file__).parent.parent.parent / "frontend"
if frontend_path.exists():
    app.mount("/static", StaticFiles(directory=str(frontend_path)), name="static")

    @app.get("/", include_in_schema=False)
    async def serve_frontend():
        return FileResponse(str(frontend_path / "index.html"))


@app.get("/api/health", tags=["Health"])
async def health_check():
    return {"status": "healthy", "version": "0.1.0", "service": "FlowAPI"}
