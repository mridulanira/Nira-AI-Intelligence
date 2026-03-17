"""Pydantic models for API requests and responses."""

from datetime import datetime
from typing import Optional, List
from enum import Enum

from pydantic import BaseModel, Field


class DocumentSourceType(str, Enum):
    """Document source types."""

    PDF = "pdf"
    TEXT = "text"
    URL = "url"


class PDFDocumentMetadata(BaseModel):
    """Metadata for uploaded PDF document.

    Attributes:
        file_name (str): Original PDF file name.
        file_size_bytes (int): File size in bytes.
        pages_count (int): Total pages in PDF.
        upload_timestamp (datetime): When the PDF was uploaded.
    """

    file_name: str
    file_size_bytes: int
    pages_count: int
    upload_timestamp: datetime


class DocumentChunk(BaseModel):
    """A chunk of document content.

    Attributes:
        chunk_id (str): Unique chunk identifier.
        document_id (str): Parent document ID.
        content (str): Chunk text content.
        page_number (Optional[int]): Page number if from PDF.
        metadata (dict): Additional metadata.
    """

    chunk_id: str
    document_id: str
    content: str
    page_number: Optional[int] = None
    metadata: dict = Field(default_factory=dict)


class IngestedDocument(BaseModel):
    """Response model for ingested document.

    Attributes:
        document_id (str): Unique document identifier.
        document_name (str): Name of the document.
        document_type (DocumentSourceType): Type of document.
        chunks_count (int): Number of chunks created.
        metadata (PDFDocumentMetadata): Document metadata.
        ingestion_timestamp (datetime): When document was ingested.
    """

    document_id: str
    document_name: str
    document_type: DocumentSourceType
    chunks_count: int
    metadata: PDFDocumentMetadata
    ingestion_timestamp: datetime


class RAGQuery(BaseModel):
    """Request model for RAG query.

    Attributes:
        query (str): The user's question.
        max_context_docs (Optional[int]): Maximum context documents to retrieve.
        similarity_threshold (Optional[float]): Similarity threshold for retrieval.
        include_sources (bool): Include source documents in response.
    """

    query: str = Field(..., min_length=3, max_length=1000)
    max_context_docs: Optional[int] = 5
    similarity_threshold: Optional[float] = 0.7
    include_sources: bool = True


class ContextDocument(BaseModel):
    """A context document retrieved during RAG.

    Attributes:
        document_id (str): Document ID.
        document_name (str): Document name.
        chunk_content (str): Text content of chunk.
        page_number (Optional[int]): Page number if PDF.
        similarity_score (float): Similarity score to query.
    """

    document_id: str
    document_name: str
    chunk_content: str
    page_number: Optional[int] = None
    similarity_score: float = Field(..., ge=0.0, le=1.0)


class RAGResponse(BaseModel):
    """Response model for RAG query.

    Attributes:
        answer (str): Generated answer from LLM.
        context_documents (List[ContextDocument]): Retrieved context.
        confidence_score (float): Confidence of the answer (0-1).
        processing_time_ms (float): Time taken to process query.
    """

    answer: str
    context_documents: List[ContextDocument]
    confidence_score: float = Field(..., ge=0.0, le=1.0)
    processing_time_ms: float


class RetentionRiskAnalysis(BaseModel):
    """Retention risk analysis for a member.

    Attributes:
        member_id (str): Member identifier.
        risk_level (str): Risk level (LOW, MEDIUM, HIGH).
        risk_score (float): Risk score 0-100.
        contributing_factors (List[str]): Key factors contributing to risk.
        recommendations (List[str]): Retention recommendations.
        analysis_timestamp (datetime): When analysis was performed.
    """

    member_id: str
    risk_level: str = Field(..., pattern="^(LOW|MEDIUM|HIGH)$")
    risk_score: float = Field(..., ge=0.0, le=100.0)
    contributing_factors: List[str]
    recommendations: List[str]
    analysis_timestamp: datetime


class HealthCheck(BaseModel):
    """API health check response.

    Attributes:
        status (str): Service status (healthy/unhealthy).
        version (str): Application version.
        services (dict): Status of dependent services.
    """

    status: str
    version: str
    services: dict = Field(default_factory=dict)


class ErrorResponse(BaseModel):
    """Standard error response model.

    Attributes:
        code (str): Error code.
        message (str): Error message.
        detail (Optional[str]): Additional error details.
    """

    code: str
    message: str
    detail: Optional[str] = None
