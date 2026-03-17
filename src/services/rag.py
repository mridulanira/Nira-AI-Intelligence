"""RAG (Retrieval-Augmented Generation) service using LangChain and Ollama."""

import time
from typing import List, Dict, Any

from langchain_ollama import OllamaLLM, OllamaEmbeddings

from src.core.config import get_settings
from src.core.exceptions import RAGException, OllamaConnectionException
from src.core.logger import get_logger
from src.db.vector_store import VectorStore
from src.models import RAGQuery, RAGResponse, ContextDocument

logger = get_logger()


class RAGService:
    """Service for Retrieval-Augmented Generation using local LLM."""

    def __init__(self, vector_store: VectorStore) -> None:
        """Initialize RAG service.

        Args:
            vector_store (VectorStore): Vector store for document retrieval.
        """
        self.vector_store = vector_store
        self.settings = get_settings()
        self._llm: Any = None
        self._embeddings: Any = None

    def initialize(self) -> None:
        """Initialize LLM and embeddings from Ollama.

        Raises:
            OllamaConnectionException: If Ollama connection fails.
        """
        try:
            # Initialize LLM
            self._llm = OllamaLLM(
                base_url=self.settings.ollama_base_url,
                model=self.settings.llm_model,
                temperature=self.settings.rag_temperature,
            )

            # Initialize embeddings
            self._embeddings = OllamaEmbeddings(
                base_url=self.settings.ollama_base_url,
                model=self.settings.embedding_model,
            )

            # Test connection
            self._test_ollama_connection()

            logger.info(
                f"RAG Service initialized - LLM: {self.settings.llm_model}, "
                f"Embeddings: {self.settings.embedding_model}"
            )

        except Exception as e:
            logger.error(f"Failed to initialize RAG Service: {str(e)}")
            raise OllamaConnectionException(
                f"Failed to connect to Ollama: {str(e)}"
            )

    def _test_ollama_connection(self) -> None:
        """Test connection to Ollama server.

        Raises:
            OllamaConnectionException: If connection test fails.
        """
        try:
            # Try to generate a simple response
            self._llm.invoke("test")
            logger.info("Ollama connection test successful")
        except Exception as e:
            raise OllamaConnectionException(
                f"Ollama connection test failed: {str(e)}"
            )

    def retrieve_context(
        self, query: str, max_docs: int, threshold: float
    ) -> List[Dict[str, Any]]:
        """Retrieve relevant documents from vector store.

        Args:
            query (str): User query.
            max_docs (int): Maximum documents to retrieve.
            threshold (float): Similarity threshold.

        Returns:
            List[Dict[str, Any]]: Retrieved documents with scores.

        Raises:
            RAGException: If retrieval fails.
        """
        try:
            results = self.vector_store.query(query, n_results=max_docs)

            if not results or not results.get("documents"):
                logger.warning(f"No documents found for query: {query}")
                return []

            # Prepare context documents
            context = []
            for i, doc in enumerate(results["documents"][0]):
                distance = results["distances"][0][i]
                # Convert distance to similarity score (1 - distance for cosine)
                similarity_score = 1 - distance

                if similarity_score >= threshold:
                    metadata = results["metadatas"][0][i]
                    context.append(
                        {
                            "content": doc,
                            "similarity_score": similarity_score,
                            "metadata": metadata,
                        }
                    )

            logger.info(f"Retrieved {len(context)} relevant documents")
            return context

        except Exception as e:
            logger.error(f"Document retrieval failed: {str(e)}")
            raise RAGException(f"Document retrieval failed: {str(e)}")

    def build_prompt(self, query: str, context_docs: List[Dict[str, Any]]) -> str:
        """Build prompt for LLM with context.

        Args:
            query (str): User query.
            context_docs (List[Dict[str, Any]]): Retrieved context documents.

        Returns:
            str: Formatted prompt.
        """
        context_text = "\n\n".join(
            [doc["content"] for doc in context_docs]
        )

        prompt = f"""You are an expert assistant for association member support. 
Use the following documents to answer the question accurately and helpfully.

Context from documents:
{context_text}

Question: {query}

Answer: """

        return prompt

    def generate_answer(self, prompt: str) -> str:
        """Generate answer using LLM.

        Args:
            prompt (str): Formatted prompt.

        Returns:
            str: Generated answer.

        Raises:
            RAGException: If generation fails.
        """
        try:
            if not self._llm:
                raise RAGException("LLM not initialized")

            answer = self._llm.invoke(prompt)
            return answer

        except Exception as e:
            logger.error(f"Answer generation failed: {str(e)}")
            raise RAGException(f"Answer generation failed: {str(e)}")

    def process_query(self, rag_query: RAGQuery) -> RAGResponse:
        """Process RAG query and generate answer.

        Args:
            rag_query (RAGQuery): User query with options.

        Returns:
            RAGResponse: Generated response with sources.

        Raises:
            RAGException: If processing fails.
        """
        start_time = time.time()

        try:
            # Retrieve relevant documents
            context_docs = self.retrieve_context(
                query=rag_query.query,
                max_docs=rag_query.max_context_docs or self.settings.max_context_docs,
                threshold=rag_query.similarity_threshold
                or self.settings.similarity_threshold,
            )

            if not context_docs:
                logger.warning(f"No relevant documents found for: {rag_query.query}")


            # Build prompt and generate answer
            prompt = self.build_prompt(rag_query.query, context_docs)
            answer = self.generate_answer(prompt)

            # Prepare context documents for response
            response_context = []
            if rag_query.include_sources:
                for doc in context_docs:
                    context_doc = ContextDocument(
                        document_id=doc["metadata"].get("document_id", "unknown"),
                        document_name=doc["metadata"].get("document_name", "unknown"),
                        chunk_content=doc["content"][:500],  # Limit to 500 chars
                        similarity_score=doc["similarity_score"],
                    )
                    response_context.append(context_doc)

            # Calculate processing time
            processing_time = (time.time() - start_time) * 1000  # Convert to ms

            # Create response
            response = RAGResponse(
                answer=answer,
                context_documents=response_context,
                confidence_score=min(
                    1.0, (len(context_docs) / self.settings.max_context_docs)
                ),
                processing_time_ms=processing_time,
            )

            logger.info(f"Query processed successfully in {processing_time:.2f}ms")
            return response

        except RAGException:
            raise
        except Exception as e:
            logger.error(f"Query processing failed: {str(e)}")
            raise RAGException(f"Query processing failed: {str(e)}")
