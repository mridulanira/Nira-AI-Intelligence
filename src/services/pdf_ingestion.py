"""PDF Document ingestion service."""

import os
import uuid
from datetime import datetime
from pathlib import Path
from typing import List, Dict, Any

from pypdf import PdfReader

from src.core.config import get_settings
from src.core.exceptions import PDFIngestionException
from src.core.logger import get_logger
from src.db.vector_store import VectorStore
from src.models import PDFDocumentMetadata, DocumentChunk, IngestedDocument

logger = get_logger()


class PDFIngestionService:
    """Service for ingesting and processing PDF documents."""

    def __init__(self, vector_store: VectorStore) -> None:
        """Initialize PDF ingestion service.

        Args:
            vector_store (VectorStore): Vector store instance for embeddings.
        """
        self.vector_store = vector_store
        self.settings = get_settings()

    def validate_pdf_file(self, file_path: Path) -> bool:
        """Validate PDF file format and size.

        Args:
            file_path (Path): Path to PDF file.

        Returns:
            bool: True if valid.

        Raises:
            PDFIngestionException: If validation fails.
        """
        # Check extension
        if file_path.suffix.lower() != ".pdf":
            raise PDFIngestionException(
                f"Invalid file format: {file_path.suffix}. Expected .pdf"
            )

        # Check file size
        file_size_mb = file_path.stat().st_size / (1024 * 1024)
        if file_size_mb > self.settings.max_pdf_size_mb:
            raise PDFIngestionException(
                f"File size {file_size_mb}MB exceeds limit of {self.settings.max_pdf_size_mb}MB"
            )

        return True

    def extract_text_from_pdf(self, file_path: Path) -> str:
        """Extract text content from PDF.

        Args:
            file_path (Path): Path to PDF file.

        Returns:
            str: Extracted text content.

        Raises:
            PDFIngestionException: If extraction fails.
        """
        try:
            reader = PdfReader(file_path)
            text = ""

            for page in reader.pages:
                text += page.extract_text()

            if not text.strip():
                raise PDFIngestionException("No text content found in PDF")

            return text

        except Exception as e:
            logger.error(f"Failed to extract text from PDF: {str(e)}")
            raise PDFIngestionException(f"Text extraction failed: {str(e)}")

    def get_pdf_page_count(self, file_path: Path) -> int:
        """Get total page count of PDF.

        Args:
            file_path (Path): Path to PDF file.

        Returns:
            int: Number of pages.

        Raises:
            PDFIngestionException: If operation fails.
        """
        try:
            reader = PdfReader(file_path)
            return len(reader.pages)
        except Exception as e:
            logger.error(f"Failed to get page count: {str(e)}")
            raise PDFIngestionException(f"Failed to get page count: {str(e)}")

    def chunk_text(self, text: str, chunk_size: int, overlap: int) -> List[str]:
        """Split text into overlapping chunks.

        Args:
            text (str): Input text.
            chunk_size (int): Size of each chunk in characters.
            overlap (int): Character overlap between chunks.

        Returns:
            List[str]: List of text chunks.
        """
        chunks = []
        start = 0

        while start < len(text):
            end = start + chunk_size
            chunks.append(text[start:end])
            start = end - overlap

        return chunks

    def ingest_pdf(self, file_path: Path) -> IngestedDocument:
        """Ingest PDF document into vector store.

        Args:
            file_path (Path): Path to PDF file.

        Returns:
            IngestedDocument: Metadata about ingested document.

        Raises:
            PDFIngestionException: If ingestion process fails.
        """
        try:
            # Validate PDF
            self.validate_pdf_file(file_path)

            logger.info(f"Starting PDF ingestion: {file_path.name}")

            # Extract text and metadata
            text_content = self.extract_text_from_pdf(file_path)
            page_count = self.get_pdf_page_count(file_path)
            file_size_bytes = file_path.stat().st_size

            # Create document ID
            document_id = str(uuid.uuid4())

            # Chunk the text
            chunks = self.chunk_text(
                text_content,
                chunk_size=self.settings.pdf_chunk_size,
                overlap=self.settings.pdf_chunk_overlap,
            )

            # Prepare documents for vector store
            documents = []
            metadatas = []
            chunk_ids = []

            for idx, chunk in enumerate(chunks):
                chunk_id = f"{document_id}_chunk_{idx}"
                chunk_ids.append(chunk_id)
                documents.append(chunk)

                metadata = {
                    "document_id": document_id,
                    "document_name": file_path.name,
                    "chunk_index": idx,
                    "total_chunks": len(chunks),
                    "file_size_bytes": file_size_bytes,
                    "page_count": page_count,
                }
                metadatas.append(metadata)

            # Add to vector store
            self.vector_store.add_documents(documents, metadatas, chunk_ids)

            # Create response
            pdf_metadata = PDFDocumentMetadata(
                file_name=file_path.name,
                file_size_bytes=file_size_bytes,
                pages_count=page_count,
                upload_timestamp=datetime.utcnow(),
            )

            ingested_doc = IngestedDocument(
                document_id=document_id,
                document_name=file_path.name,
                document_type="pdf",
                chunks_count=len(chunks),
                metadata=pdf_metadata,
                ingestion_timestamp=datetime.utcnow(),
            )

            logger.info(
                f"Successfully ingested PDF: {file_path.name} "
                f"(ID: {document_id}, Chunks: {len(chunks)})"
            )

            return ingested_doc

        except PDFIngestionException:
            raise
        except Exception as e:
            logger.error(f"PDF ingestion failed: {str(e)}")
            raise PDFIngestionException(f"PDF ingestion failed: {str(e)}")

    def ingest_pdf_from_upload(self, file_content: bytes, filename: str) -> IngestedDocument:
        """Ingest PDF from file upload.

        Args:
            file_content (bytes): File content bytes.
            filename (str): Original filename.

        Returns:
            IngestedDocument: Metadata about ingested document.

        Raises:
            PDFIngestionException: If ingestion fails.
        """
        try:
            # Save temporary file
            temp_path = self.settings.pdf_dir / filename
            temp_path.write_bytes(file_content)

            # Ingest PDF
            result = self.ingest_pdf(temp_path)

            logger.info(f"Uploaded PDF ingested: {filename}")
            return result

        except PDFIngestionException:
            raise
        except Exception as e:
            logger.error(f"Failed to ingest uploaded PDF: {str(e)}")
            raise PDFIngestionException(f"Failed to ingest uploaded PDF: {str(e)}")
