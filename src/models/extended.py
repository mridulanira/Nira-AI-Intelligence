"""Extended models for advanced features."""

from typing import Optional, List, Dict, Any
from datetime import datetime
from pydantic import BaseModel, Field


class DocumentStats(BaseModel):
    """Statistics about ingested documents.

    Attributes:
        total_documents (int): Total document count.
        total_chunks (int): Total text chunks.
        total_embeddings (int): Total embeddings in vector store.
        storage_size_mb (float): Total storage size in MB.
        oldest_document (Optional[datetime]): Oldest ingestion date.
        newest_document (Optional[datetime]): Newest ingestion date.
    """

    total_documents: int
    total_chunks: int
    total_embeddings: int
    storage_size_mb: float
    oldest_document: Optional[datetime] = None
    newest_document: Optional[datetime] = None


class QueryPerformanceMetrics(BaseModel):
    """Performance metrics for RAG queries.

    Attributes:
        query_id (str): Unique query identifier.
        query_text (str): The actual query.
        retrieval_time_ms (float): Time to retrieve documents.
        generation_time_ms (float): Time to generate response.
        total_time_ms (float): Total processing time.
        documents_retrieved (int): Number of documents used.
        completion_tokens (Optional[int]): Tokens in completion.
    """

    query_id: str
    query_text: str
    retrieval_time_ms: float
    generation_time_ms: float
    total_time_ms: float
    documents_retrieved: int
    completion_tokens: Optional[int] = None


class MemberProfile(BaseModel):
    """Extended member profile for analytics.

    Attributes:
        member_id (str): Unique member identifier.
        email (Optional[str]): Member email.
        join_date (Optional[datetime]): Membership join date.
        tenure_months (int): Months as member.
        last_activity_date (Optional[datetime]): Last activity date.
        total_interactions (int): Total interactions/logins.
    """

    member_id: str
    email: Optional[str] = None
    join_date: Optional[datetime] = None
    tenure_months: int
    last_activity_date: Optional[datetime] = None
    total_interactions: int = 0


class RiskTrendAnalysis(BaseModel):
    """Trend analysis for member retention risk.

    Attributes:
        member_id (str): Member identifier.
        previous_score (float): Risk score from last analysis.
        current_score (float): Current risk score.
        score_change (float): Change in risk score.
        trend (str): Trend direction (improving, stable, declining).
        analysis_dates (List[datetime]): Historical analysis dates.
        scores_history (List[float]): Historical scores.
    """

    member_id: str
    previous_score: float
    current_score: float
    score_change: float
    trend: str = Field(..., pattern="^(improving|stable|declining)$")
    analysis_dates: List[datetime]
    scores_history: List[float]


class BulkOperationResponse(BaseModel):
    """Response for bulk operations.

    Attributes:
        total_items (int): Total items processed.
        successful (int): Successfully processed.
        failed (int): Failed items.
        errors (Optional[List[str]]): Error messages.
        processing_time_ms (float): Total processing time.
    """

    total_items: int
    successful: int
    failed: int
    errors: Optional[List[str]] = None
    processing_time_ms: float


class SystemStatus(BaseModel):
    """System status and resource information.

    Attributes:
        app_version (str): Application version.
        uptime_seconds (float): System uptime in seconds.
        vector_store_status (str): Vector store status.
        ollama_status (str): Ollama service status.
        memory_usage_mb (float): Memory usage.
        cpu_usage_percent (float): CPU usage percentage.
    """

    app_version: str
    uptime_seconds: float
    vector_store_status: str
    ollama_status: str
    memory_usage_mb: float
    cpu_usage_percent: float


class CustomLLMRequest(BaseModel):
    """Custom request to LLM without RAG retrieval.

    Attributes:
        prompt (str): Direct prompt for LLM.
        temperature (Optional[float]): Temperature for generation (0-1).
        max_tokens (Optional[int]): Maximum tokens to generate.
        stop_sequences (Optional[List[str]]): Stop sequences.
    """

    prompt: str = Field(..., min_length=1, max_length=5000)
    temperature: Optional[float] = Field(None, ge=0.0, le=1.0)
    max_tokens: Optional[int] = Field(None, ge=1, le=4096)
    stop_sequences: Optional[List[str]] = None


class DocumentSearchFilters(BaseModel):
    """Advanced filters for document search.

    Attributes:
        query (str): Search query.
        document_type (Optional[str]): Filter by document type.
        date_from (Optional[datetime]): Filter by start date.
        date_to (Optional[datetime]): Filter by end date.
        source (Optional[str]): Filter by source.
        min_similarity (Optional[float]): Minimum similarity score.
    """

    query: str
    document_type: Optional[str] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None
    source: Optional[str] = None
    min_similarity: Optional[float] = None
