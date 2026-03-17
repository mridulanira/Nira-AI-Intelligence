"""Quick start examples and usage patterns."""

# Example 1: Basic RAG Query
# ========================================

"""
>>> from src.models import RAGQuery
>>> from src.services.rag import RAGService
>>> from src.db.vector_store import VectorStore
>>>
>>> # Initialize services
>>> vector_store = VectorStore()
>>> vector_store.initialize()
>>> rag_service = RAGService(vector_store)
>>> rag_service.initialize()
>>>
>>> # Create and process query
>>> query = RAGQuery(query="What are the benefits?")
>>> response = rag_service.process_query(query)
>>> print(response.answer)
>>> print(f"Confidence: {response.confidence_score}")
"""

# Example 2: PDF Ingestion
# ========================================

"""
>>> from pathlib import Path
>>> from src.services.pdf_ingestion import PDFIngestionService
>>> from src.db.vector_store import VectorStore
>>>
>>> # Initialize services
>>> vector_store = VectorStore()
>>> vector_store.initialize()
>>> ingestion_service = PDFIngestionService(vector_store)
>>>
>>> # Ingest a PDF
>>> pdf_path = Path("member_handbook.pdf")
>>> result = ingestion_service.ingest_pdf(pdf_path)
>>> print(f"Ingested {result.chunks_count} chunks")
>>> print(f"Document ID: {result.document_id}")
"""

# Example 3: Member Risk Analysis
# ========================================

"""
>>> from src.services.analytics import AnalyticsService
>>>
>>> analytics = AnalyticsService()
>>>
>>> # Analyze single member
>>> factors = {
>>>     "inactivity": 70,
>>>     "engagement_decline": 60,
>>>     "complaint_history": 40,
>>>     "payment_issues": 30,
>>>     "support_tickets": 20
>>> }
>>> analysis = analytics.analyze_member_retention_risk("member_123", factors)
>>> print(f"Risk Level: {analysis.risk_level}")
>>> print(f"Risk Score: {analysis.risk_score}")
>>> for rec in analysis.recommendations:
>>>     print(f"  - {rec}")
"""

# Example 4: FastAPI Integration
# ========================================

"""
# In src/api/your_route.py
from fastapi import APIRouter, Depends
from src.services.rag import RAGService
from src.db.vector_store import VectorStore
from src.models import RAGQuery, RAGResponse

router = APIRouter()

def get_rag_service() -> RAGService:
    vector_store = VectorStore()
    vector_store.initialize()
    service = RAGService(vector_store)
    service.initialize()
    return service

@router.post("/query")
async def query(
    query: RAGQuery,
    rag_service: RAGService = Depends(get_rag_service)
) -> RAGResponse:
    return rag_service.process_query(query)
"""

# Example 5: Bulk Member Analysis
# ========================================

"""
>>> from src.services.analytics import AnalyticsService
>>>
>>> analytics = AnalyticsService()
>>>
>>> member_data = [
>>>     {
>>>         "member_id": "M001",
>>>         "factors": {"inactivity": 70, "engagement_decline": 60, ...}
>>>     },
>>>     {
>>>         "member_id": "M002",
>>>         "factors": {"inactivity": 20, "engagement_decline": 15, ...}
>>>     }
>>> ]
>>>
>>> analyses = analytics.bulk_analyze_members(member_data)
>>> for analysis in analyses:
>>>     print(f"{analysis.member_id}: {analysis.risk_level}")
"""

# Example 6: Vector Store Operations
# ========================================

"""
>>> from src.db.vector_store import VectorStore
>>>
>>> store = VectorStore()
>>> store.initialize()
>>>
>>> # Add documents
>>> docs = ["Document 1", "Document 2"]
>>> metadata = [{"type": "test"}, {"type": "test"}]
>>> ids = store.add_documents(docs, metadata)
>>>
>>> # Query documents
>>> results = store.query("Search term", n_results=5)
>>> for doc in results["documents"][0]:
>>>     print(doc)
>>>
>>> # Get collection count
>>> count = store.get_collection_count()
>>> print(f"Total documents: {count}")
>>>
>>> # Persist data
>>> store.persist()
"""

# Example 7: Configuration Access
# ========================================

"""
>>> from src.core.config import get_settings
>>> from src.core.logger import get_logger
>>>
>>> settings = get_settings()
>>> logger = get_logger()
>>>
>>> # Access settings
>>> print(f"App: {settings.app_name}")
>>> print(f"LLM: {settings.llm_model}")
>>> print(f"PDF dir: {settings.pdf_dir}")
>>>
>>> # Use logger
>>> logger.info("Starting application")
>>> logger.error("An error occurred")
"""

# Example 8: Error Handling
# ========================================

"""
>>> from src.core.exceptions import (
>>>     PDFIngestionException,
>>>     VectorDBException,
>>>     RAGException
>>> )
>>>
>>> try:
>>>     result = ingestion_service.ingest_pdf(pdf_path)
>>> except PDFIngestionException as e:
>>>     print(f"Ingestion error: {e.message}")
>>> except Exception as e:
>>>     print(f"Unexpected error: {str(e)}")
"""

# Example 9: Async API Endpoint
# ========================================

"""
# In src/api/your_route.py
from fastapi import APIRouter
import asyncio

router = APIRouter()

@router.post("/async-operation")
async def async_operation(data: dict):
    # Can await async operations
    result = await asyncio.gather(
        long_running_operation_1(),
        long_running_operation_2()
    )
    return {"result": result}

async def long_running_operation_1():
    await asyncio.sleep(1)
    return "Operation 1 complete"
"""

# Example 10: Testing
# ========================================

"""
# In tests/test_my_module.py
import pytest
from src.services.analytics import AnalyticsService

@pytest.fixture
def analytics_service():
    return AnalyticsService()

def test_risk_score_calculation(analytics_service):
    factors = {"inactivity": 50, "engagement_decline": 40, ...}
    score = analytics_service.calculate_risk_score(factors)
    assert 0 <= score <= 100

@pytest.mark.asyncio
async def test_async_endpoint():
    # Test async endpoints
    pass
"""

# Example 11: Custom Query Expansion
# ========================================

"""
>>> from src.services.rag_enhancer import RAGEnhancer
>>>
>>> query = "membership benefits"
>>> expanded_queries = RAGEnhancer.expand_query(query)
>>> print(expanded_queries)
>>> # ['membership benefits', 'Tell me about membership benefits', ...]
"""

# Example 12: Using Dev Helper
# ========================================

"""
>>> from dev_helper import DevHelper
>>>
>>> # Setup demo environment
>>> DevHelper.setup_demo_environment()
>>>
>>> # Verify all connections
>>> status = DevHelper.verify_connections()
>>> for service, info in status.items():
>>>     print(f"{service}: {info['status']}")
"""
