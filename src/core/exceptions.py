"""Custom exception classes for the Intelligence Engine."""


class IntelligenceEngineException(Exception):
    """Base exception for all Intelligence Engine errors."""

    def __init__(self, message: str, code: str = "INTERNAL_ERROR") -> None:
        """Initialize exception.

        Args:
            message (str): Error message.
            code (str): Error code for categorization. Defaults to "INTERNAL_ERROR".
        """
        self.message = message
        self.code = code
        super().__init__(self.message)

    def to_dict(self) -> dict:
        """Convert exception to dictionary.

        Returns:
            dict: Exception details as dictionary.
        """
        return {"code": self.code, "message": self.message}


class PDFIngestionException(IntelligenceEngineException):
    """Exception raised during PDF ingestion process."""

    def __init__(self, message: str) -> None:
        """Initialize PDF ingestion exception.

        Args:
            message (str): Error message.
        """
        super().__init__(message, code="PDF_INGESTION_ERROR")


class VectorDBException(IntelligenceEngineException):
    """Exception raised during Vector Database operations."""

    def __init__(self, message: str) -> None:
        """Initialize Vector DB exception.

        Args:
            message (str): Error message.
        """
        super().__init__(message, code="VECTOR_DB_ERROR")


class RAGException(IntelligenceEngineException):
    """Exception raised during RAG operation."""

    def __init__(self, message: str) -> None:
        """Initialize RAG exception.

        Args:
            message (str): Error message.
        """
        super().__init__(message, code="RAG_ERROR")


class OllamaConnectionException(IntelligenceEngineException):
    """Exception raised when Ollama connection fails."""

    def __init__(self, message: str) -> None:
        """Initialize Ollama connection exception.

        Args:
            message (str): Error message.
        """
        super().__init__(message, code="OLLAMA_CONNECTION_ERROR")
