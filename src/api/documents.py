"""API routes for document ingestion."""

from pathlib import Path

from fastapi import APIRouter, File, UploadFile, HTTPException, Depends, status
from fastapi.responses import JSONResponse

from src.core.logger import get_logger
from src.core.exceptions import PDFIngestionException
from src.db.vector_store import VectorStore
from src.services.pdf_ingestion import PDFIngestionService
from src.models import IngestedDocument

logger = get_logger()
router = APIRouter(prefix="/api/v1/documents", tags=["Documents"])


def get_vector_store() -> VectorStore:
    """Get vector store instance.

    Returns:
        VectorStore: Vector store instance.
    """
    store = VectorStore()
    store.initialize()
    return store


@router.post("/ingest", response_model=IngestedDocument, status_code=status.HTTP_201_CREATED)
async def ingest_pdf(
    file: UploadFile = File(...), vector_store: VectorStore = Depends(get_vector_store)
) -> IngestedDocument:
    """Ingest a PDF document.

    Args:
        file (UploadFile): PDF file to ingest.
        vector_store (VectorStore): Vector store dependency.

    Returns:
        IngestedDocument: Metadata of ingested document.

    Raises:
        HTTPException: If ingestion fails.
    """
    try:
        # Validate file is PDF
        if file.content_type != "application/pdf":
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="File must be a PDF",
            )

        # Read file content
        content = await file.read()

        # Ingest PDF
        ingestion_service = PDFIngestionService(vector_store)
        result = ingestion_service.ingest_pdf_from_upload(content, file.filename)

        return result

    except PDFIngestionException as e:
        logger.error(f"PDF ingestion error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e),
        )
    except Exception as e:
        logger.error(f"Unexpected error during PDF ingestion: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="PDF ingestion failed",
        )


@router.get("/count")
async def get_document_count(vector_store: VectorStore = Depends(get_vector_store)) -> dict:
    """Get total number of documents in vector store.

    Args:
        vector_store (VectorStore): Vector store dependency.

    Returns:
        dict: Document count.

    Raises:
        HTTPException: If operation fails.
    """
    try:
        count = vector_store.get_collection_count()
        return {"total_documents": count}

    except Exception as e:
        logger.error(f"Failed to get document count: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get document count",
        )
