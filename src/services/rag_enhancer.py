"""Advanced RAG features and utilities."""

from typing import List, Dict, Any

from src.core.logger import get_logger
from src.models import RAGQuery, RAGResponse

logger = get_logger()


class RAGEnhancer:
    """Enhancement utilities for RAG operations."""

    @staticmethod
    def expand_query(query: str) -> List[str]:
        """Generate query variations for better retrieval.

        Args:
            query (str): Original query.

        Returns:
            List[str]: Query variations.
        """
        # Simple query expansion - can be enhanced with NLP
        expanded = [query]

        # Add common variations
        variations = [
            f"Tell me about {query}",
            f"Explain {query}",
            f"What is {query}",
            f"How does {query} work",
        ]

        expanded.extend([v for v in variations if len(v) < 200])

        return expanded

    @staticmethod
    def rerank_results(
        results: List[Dict[str, Any]], query: str, top_k: int = 5
    ) -> List[Dict[str, Any]]:
        """Rerank search results for relevance.

        Args:
            results (List[Dict[str, Any]]): Retrieved results.
            query (str): Original query.
            top_k (int): Number of top results to return.

        Returns:
            List[Dict[str, Any]]: Reranked results.
        """
        # Sort by similarity score
        sorted_results = sorted(
            results, key=lambda x: x.get("similarity_score", 0), reverse=True
        )

        return sorted_results[:top_k]

    @staticmethod
    def calculate_confidence(
        context_count: int, avg_similarity: float
    ) -> float:
        """Calculate confidence score for answer.

        Args:
            context_count (int): Number of context documents.
            avg_similarity (float): Average similarity score.

        Returns:
            float: Confidence score (0-1).
        """
        # Weighted combination
        context_score = min(1.0, context_count / 5)  # Normalized to 5 docs
        confidence = (context_score * 0.3 + avg_similarity * 0.7)

        return min(1.0, max(0.0, confidence))
