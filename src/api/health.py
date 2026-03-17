"""Health check and status API routes."""

from fastapi import APIRouter
from src.core.config import get_settings
from src.core.logger import get_logger
from src.db.vector_store import VectorStore
from src.models import HealthCheck

logger = get_logger()
router = APIRouter(prefix="/api/v1", tags=["Health"])


@router.get("/health", response_model=HealthCheck)
async def health_check() -> HealthCheck:
    """API health check endpoint.

    Returns:
        HealthCheck: Health status and service information.
    """
    settings = get_settings()

    # Check Vector Store
    vector_store_status = "healthy"
    try:
        vector_store = VectorStore()
        vector_store.initialize()
        doc_count = vector_store.get_collection_count()
        vector_store_status = f"healthy ({doc_count} documents)"
    except Exception as e:
        logger.warning(f"Vector Store health check failed: {str(e)}")
        vector_store_status = "unhealthy"

    services = {
        "vector_store": vector_store_status,
        "ollama": "check manually",  # Would require actual Ollama ping
    }

    return HealthCheck(
        status="healthy",
        version=settings.app_version,
        services=services,
    )
