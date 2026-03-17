"""Development utilities and helpers."""

import asyncio
from pathlib import Path
from typing import Optional

from src.core.config import get_settings
from src.core.logger import get_logger
from src.db.vector_store import VectorStore
from src.services.pdf_ingestion import PDFIngestionService
from src.services.rag import RAGService
from src.services.analytics import AnalyticsService

logger = get_logger()


class DevHelper:
    """Development helper utilities."""

    @staticmethod
    def setup_demo_environment() -> None:
        """Setup demo environment with sample data."""
        settings = get_settings()

        logger.info("Setting up demo environment...")

        # Initialize vector store
        vector_store = VectorStore()
        vector_store.initialize()

        # Create sample data
        sample_docs = [
            "Member benefits include access to exclusive events and networking opportunities.",
            "Annual membership fee is due on January 1st each year.",
            "Members can access the member portal for resources and support.",
            "Retention policies offer discounts for multi-year commitments.",
            "Member feedback is important to improve our services.",
        ]

        metadatas = [
            {"source": "member_handbook", "type": "benefits"},
            {"source": "member_handbook", "type": "fees"},
            {"source": "member_handbook", "type": "resources"},
            {"source": "member_handbook", "type": "retention"},
            {"source": "member_handbook", "type": "feedback"},
        ]

        # Add sample documents
        ids = vector_store.add_documents(sample_docs, metadatas)

        logger.info(f"Added {len(ids)} sample documents to vector store")

        # Persist
        vector_store.persist()

        logger.info("Demo environment setup complete!")

    @staticmethod
    def verify_connections() -> dict:
        """Verify all service connections.

        Returns:
            dict: Connection status for each service.
        """
        status = {}

        # Check Vector Store
        try:
            vector_store = VectorStore()
            vector_store.initialize()
            count = vector_store.get_collection_count()
            status["vector_store"] = {
                "status": "OK",
                "documents": count,
            }
        except Exception as e:
            status["vector_store"] = {
                "status": "ERROR",
                "error": str(e),
            }

        # Check LLM/Ollama
        try:
            rag_service = RAGService(vector_store)
            rag_service.initialize()
            status["ollama"] = {"status": "OK"}
        except Exception as e:
            status["ollama"] = {
                "status": "ERROR",
                "error": str(e),
            }

        # Check Analytics
        try:
            analytics = AnalyticsService()
            status["analytics"] = {"status": "OK"}
        except Exception as e:
            status["analytics"] = {
                "status": "ERROR",
                "error": str(e),
            }

        return status


if __name__ == "__main__":
    # Setup demo
    DevHelper.setup_demo_environment()

    # Verify connections
    print("\nVerifying connections...")
    status = DevHelper.verify_connections()

    for service, info in status.items():
        print(f"\n{service}:")
        for key, value in info.items():
            print(f"  {key}: {value}")
