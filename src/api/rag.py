"""API routes for RAG queries."""

import time

from fastapi import APIRouter, HTTPException, Depends, status

from src.core.logger import get_logger
from src.core.exceptions import RAGException, OllamaConnectionException
from src.db.vector_store import VectorStore
from src.services.rag import RAGService
from src.models import RAGQuery, RAGResponse

logger = get_logger()
router = APIRouter(prefix="/api/v1/rag", tags=["RAG"])


def get_rag_service(vector_store: VectorStore = None) -> RAGService:
    """Get RAG service instance.

    Args:
        vector_store (VectorStore): Vector store instance.

    Returns:
        RAGService: RAG service instance.
    """
    if vector_store is None:
        vector_store = VectorStore()
        vector_store.initialize()

    service = RAGService(vector_store)
    service.initialize()
    return service


@router.post("/query", response_model=RAGResponse)
async def query_rag(rag_query: RAGQuery) -> RAGResponse:
    """Process a RAG query.

    Args:
        rag_query (RAGQuery): User query with options.

    Returns:
        RAGResponse: Generated response with sources.

    Raises:
        HTTPException: If query processing fails.
    """
    try:
        # Initialize services
        vector_store = VectorStore()
        vector_store.initialize()

        rag_service = get_rag_service(vector_store)

        # Process query
        response = rag_service.process_query(rag_query)

        return response

    except OllamaConnectionException as e:
        logger.error(f"Ollama connection error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="LLM service unavailable. Please ensure Ollama is running.",
        )
    except RAGException as e:
        logger.error(f"RAG processing error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except Exception as e:
        logger.error(f"Unexpected error during RAG query: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Query processing failed",
        )
