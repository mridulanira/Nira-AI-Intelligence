"""Tests for vector store."""

import pytest
from src.db.vector_store import VectorStore
from src.core.exceptions import VectorDBException


def test_vector_store_initialization():
    """Test vector store initialization."""
    store = VectorStore()
    store.initialize()

    assert store._client is not None
    assert store._collection is not None


def test_vector_store_add_documents():
    """Test adding documents to vector store."""
    store = VectorStore()
    store.initialize()

    docs = ["Test document 1", "Test document 2"]
    metadatas = [
        {"source": "test", "type": "text"},
        {"source": "test", "type": "text"},
    ]

    ids = store.add_documents(docs, metadatas)

    assert len(ids) == 2
    assert all(isinstance(id, str) for id in ids)


def test_vector_store_collection_count():
    """Test getting collection count."""
    store = VectorStore()
    store.initialize()

    count = store.get_collection_count()
    assert isinstance(count, int)
    assert count >= 0
