# -*- coding: utf-8 -*-
"""
FastAPI Main Application Server — CareerTwinAI REST API
Entrypoint for microservice REST backend API with OpenAPI Swagger documentation.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

from backend.database.session import init_db
from backend.api.routers import health, resume, auth_router

app = FastAPI(
    title="CareerTwinAI REST API",
    description="Enterprise AI-Powered Resume Intelligence, Semantic Job Matching & Salary Prediction Microservice API.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Enable Cross-Origin Resource Sharing (CORS) for frontend clients
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    """Initialize database tables on FastAPI server startup."""
    init_db()


@app.get("/", include_in_schema=False)
def root_redirect():
    """Redirect root path to interactive Swagger OpenAPI documentation."""
    return RedirectResponse(url="/docs")


# Include API v1 Routers
app.include_router(health.router, prefix="/api/v1")
app.include_router(resume.router, prefix="/api/v1")
app.include_router(auth_router.router, prefix="/api/v1")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.api.main:app", host="0.0.0.0", port=8000, reload=True)
