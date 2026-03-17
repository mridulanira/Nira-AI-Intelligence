"""API package initialization."""

from src.api.documents import router as documents_router
from src.api.rag import router as rag_router
from src.api.analytics import router as analytics_router
from src.api.health import router as health_router

__all__ = [
    "documents_router",
    "rag_router",
    "analytics_router",
    "health_router",
]
