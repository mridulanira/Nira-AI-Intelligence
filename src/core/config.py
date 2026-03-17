"""Configuration management using Pydantic Settings."""

from functools import lru_cache
from pathlib import Path
from typing import Optional

from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # Application
    app_name: str = "Association AI Intelligence Engine"
    app_version: str = "0.1.0"
    debug: bool = True
    log_level: str = "INFO"

    # API Server
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    api_reload: bool = True
    workers: int = 1

    # Ollama LLM Configuration
    ollama_base_url: str = "http://localhost:11434"
    llm_model: str = "llama2"
    embedding_model: str = "nomic-embed-text"

    # Vector Database
    chroma_db_path: str = "./data/chromadb"
    chroma_persist_directory: str = "./data/chromadb"

    # Security
    secret_key: str = "your-super-secret-key-change-in-production"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30

    # PDF Processing
    max_pdf_size_mb: int = 50
    allowed_pdf_extensions: str = ".pdf"
    pdf_chunk_size: int = 512
    pdf_chunk_overlap: int = 50

    # RAG Settings
    similarity_threshold: float = 0.7
    max_context_docs: int = 5
    rag_temperature: float = 0.7

    class Config:
        """Pydantic config."""

        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False

    @property
    def project_root(self) -> Path:
        """Get the project root path.

        Returns:
            Path: The project root directory.
        """
        return Path(__file__).parent.parent.parent

    @property
    def data_dir(self) -> Path:
        """Get the data directory path.

        Returns:
            Path: The data directory.
        """
        data_path = self.project_root / "data"
        data_path.mkdir(exist_ok=True)
        return data_path

    @property
    def pdf_dir(self) -> Path:
        """Get the PDF storage directory.

        Returns:
            Path: The PDF storage directory.
        """
        pdf_path = self.data_dir / "pdfs"
        pdf_path.mkdir(exist_ok=True)
        return pdf_path


@lru_cache()
def get_settings() -> Settings:
    """Get application settings (cached).

    Returns:
        Settings: The application configuration.
    """
    return Settings()
