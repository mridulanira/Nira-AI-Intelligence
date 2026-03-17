"""ChromaDB Vector Store integration."""

from pathlib import Path
from typing import List, Dict, Any, Optional
import uuid

import chromadb

from src.core.config import get_settings
from src.core.exceptions import VectorDBException
from src.core.logger import get_logger


logger = get_logger()


class VectorStore:
    """Wrapper for ChromaDB vector store operations."""

    def __init__(self) -> None:
        """Initialize ChromaDB connection."""
        self.settings = get_settings()
        self._client: Optional[chromadb.Client] = None
        self._collection: Optional[chromadb.Collection] = None

    def initialize(self) -> None:
        """Initialize ChromaDB client and collection.

        Raises:
            VectorDBException: If initialization fails.
        """
        try:
            # Create persist directory
            persist_dir = Path(self.settings.chroma_persist_directory)
            persist_dir.mkdir(parents=True, exist_ok=True)

            # Initialize ChromaDB with new API
            self._client = chromadb.PersistentClient(path=str(persist_dir))

            # Get or create collection
            self._collection = self._client.get_or_create_collection(
                name="association_documents",
                metadata={"hnsw:space": "cosine"},
            )

            logger.info("Vector Store initialized successfully")

        except Exception as e:
            logger.error(f"Failed to initialize Vector Store: {str(e)}")
            raise VectorDBException(f"Vector Store initialization failed: {str(e)}")

    def add_documents(
        self,
        documents: List[str],
        metadatas: List[Dict[str, Any]],
        ids: Optional[List[str]] = None,
    ) -> List[str]:
        """Add documents to vector store.

        Args:
            documents (List[str]): Document contents.
            metadatas (List[Dict[str, Any]]): Metadata for each document.
            ids (Optional[List[str]]): Custom IDs. Generated if not provided.

        Returns:
            List[str]: Document IDs.

        Raises:
            VectorDBException: If adding documents fails.
        """
        if not self._collection:
            raise VectorDBException("Vector Store not initialized")

        try:
            if not ids:
                ids = [str(uuid.uuid4()) for _ in documents]

            self._collection.add(documents=documents, metadatas=metadatas, ids=ids)

            logger.info(f"Added {len(documents)} documents to vector store")
            return ids

        except Exception as e:
            logger.error(f"Failed to add documents: {str(e)}")
            raise VectorDBException(f"Failed to add documents: {str(e)}")

    def query(
        self,
        query_text: str,
        n_results: int = 5,
        where: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """Query the vector store.

        Args:
            query_text (str): Query text.
            n_results (int): Number of results to return. Defaults to 5.
            where (Optional[Dict[str, Any]]): Metadata filter conditions.

        Returns:
            Dict[str, Any]: Query results with documents and scores.

        Raises:
            VectorDBException: If query fails.
        """
        if not self._collection:
            raise VectorDBException("Vector Store not initialized")

        try:
            results = self._collection.query(
                query_texts=[query_text], n_results=n_results, where=where
            )

            return results

        except Exception as e:
            logger.error(f"Query failed: {str(e)}")
            raise VectorDBException(f"Query failed: {str(e)}")

    def delete(self, ids: List[str]) -> None:
        """Delete documents from vector store.

        Args:
            ids (List[str]): Document IDs to delete.

        Raises:
            VectorDBException: If deletion fails.
        """
        if not self._collection:
            raise VectorDBException("Vector Store not initialized")

        try:
            self._collection.delete(ids=ids)
            logger.info(f"Deleted {len(ids)} documents from vector store")

        except Exception as e:
            logger.error(f"Failed to delete documents: {str(e)}")
            raise VectorDBException(f"Failed to delete documents: {str(e)}")

    def get_collection_count(self) -> int:
        """Get total document count in collection.

        Returns:
            int: Number of documents in collection.

        Raises:
            VectorDBException: If operation fails.
        """
        if not self._collection:
            raise VectorDBException("Vector Store not initialized")

        try:
            return self._collection.count()
        except Exception as e:
            logger.error(f"Failed to get collection count: {str(e)}")
            raise VectorDBException(f"Failed to get collection count: {str(e)}")

    def persist(self) -> None:
        """Persist data to disk.

        Raises:
            VectorDBException: If persistence fails.
        """
        if not self._client:
            raise VectorDBException("Vector Store not initialized")

        try:
            self._client.persist()
            logger.info("Vector Store persisted to disk")

        except Exception as e:
            logger.error(f"Failed to persist Vector Store: {str(e)}")
            raise VectorDBException(f"Failed to persist Vector Store: {str(e)}")
