"""Main FastAPI application."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.core.config import get_settings
from src.core.logger import setup_logger, get_logger
from src.api import (
    documents_router,
    rag_router,
    analytics_router,
    health_router,
)
from src.api.enhanced_rag import router as enhanced_rag_router

# Setup logging
setup_logger()
logger = get_logger()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events.

    Args:
        app (FastAPI): FastAPI application instance.

    Yields:
        None
    """
    # Startup
    logger.info("Application startup...")
    settings = get_settings()
    logger.info(f"App: {settings.app_name} v{settings.app_version}")
    logger.info(f"LLM Model: {settings.llm_model}")
    logger.info(f"Ollama URL: {settings.ollama_base_url}")

    yield

    # Shutdown
    logger.info("Application shutdown...")


def create_app() -> FastAPI:
    """Create and configure FastAPI application.

    Returns:
        FastAPI: Configured FastAPI application instance.
    """
    settings = get_settings()

    app = FastAPI(
        title=settings.app_name,
        description="Private RAG system for association document analysis and member insights",
        version=settings.app_version,
        lifespan=lifespan,
    )

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(health_router)
    app.include_router(documents_router)
    app.include_router(rag_router)
    app.include_router(analytics_router)
    app.include_router(enhanced_rag_router)

    # Root endpoint
    @app.get("/")
    async def root():
        """Root endpoint.

        Returns:
            dict: API information.
        """
        return {
            "message": "Association AI Intelligence Engine API",
            "version": settings.app_version,
            "docs": "/docs",
        }

    return app


# Create application instance
app = create_app()


if __name__ == "__main__":
    import uvicorn

    settings = get_settings()

    uvicorn.run(
        app,
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.api_reload,
        log_level=settings.log_level.lower(),
    )
