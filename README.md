# Association AI Intelligence Engine

A private, secure RAG (Retrieval-Augmented Generation) system for association document analysis and member insights using open-source tools.

## Features

- 📄 **PDF Document Ingestion** - Intelligent PDF parsing and chunking with semantic understanding
- 🔍 **Vector Search** - Local ChromaDB for fast semantic similarity search
- 🤖 **Local LLM Integration** - Ollama integration for private, on-premise LLM inference
- 💡 **RAG Pipeline** - Complete retrieval-augmented generation for context-aware Q&A
- 📊 **Analytics & Risk Analysis** - Member retention risk assessment and recommendations
- 🛡️ **Privacy First** - All processing happens locally; no data sent to external services
- ⚡ **Async FastAPI** - Production-grade async API framework with automatic documentation
- 📦 **Modular Architecture** - Clean separation of concerns with service-repository pattern

## Tech Stack

- **Language**: Python 3.11+
- **API Framework**: FastAPI (Async)
- **Orchestration**: LangChain
- **Vector DB**: ChromaDB (Local persistence)
- **LLM Serving**: Ollama (Llama 3 or Mistral)
- **Data Models**: Pydantic V2
- **Configuration**: python-dotenv

## Project Structure

```
/src
  /api                    # FastAPI routes
    ├── documents.py      # PDF ingestion endpoints
    ├── rag.py           # RAG query endpoints
    ├── analytics.py     # Analytics endpoints
    └── health.py        # Health check endpoints
  
  /core                   # Core configuration and utilities
    ├── config.py        # Pydantic settings
    ├── logger.py        # Loguru logging setup
    ├── exceptions.py    # Custom exceptions
  
  /services              # Business logic
    ├── pdf_ingestion.py # PDF processing
    ├── rag.py          # RAG implementation
    └── analytics.py    # Analytics logic
  
  /db                    # Database layer
    └── vector_store.py # ChromaDB wrapper
  
  /models               # Pydantic data models
  
  /utils               # Helper functions

/data                   # Storage for PDFs, VectorDB, logs
  ├── pdfs/
  ├── chromadb/
  └── logs/

/tests                 # Test suite
```

## Quick Start

### Prerequisites

- Python 3.11+
- Ollama running locally (http://localhost:11434)
- 8GB+ RAM recommended

### Installation

1. Clone the repository:
```bash
git clone <repo-url>
cd association-ai-intelligence
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Setup environment:
```bash
cp .env.example .env
# Edit .env with your settings
```

### Running Ollama

```bash
# Install Ollama from https://ollama.ai
ollama pull llama2
ollama pull nomic-embed-text

# Start Ollama server (default port 11434)
ollama serve
```

### Start the API

```bash
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at `http://localhost:8000`

- **API Docs**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## API Endpoints

### Health & Status
- `GET /health` - API health check

### Document Ingestion
- `POST /api/v1/documents/ingest` - Upload and ingest PDF
- `GET /api/v1/documents/count` - Get document count

### RAG Queries
- `POST /api/v1/rag/query` - Query the knowledge base

### Analytics
- `POST /api/v1/analytics/retention-risk/{member_id}` - Analyze member retention risk
- `POST /api/v1/analytics/retention-risk/bulk` - Bulk member analysis

## Usage Examples

### 1. Ingest a PDF Document

```bash
curl -X POST "http://localhost:8000/api/v1/documents/ingest" \
  -F "file=@member_handbook.pdf"
```

### 2. Query the Knowledge Base

```bash
curl -X POST "http://localhost:8000/api/v1/rag/query" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the benefits of membership?",
    "max_context_docs": 5,
    "similarity_threshold": 0.7,
    "include_sources": true
  }'
```

### 3. Analyze Member Retention Risk

```bash
curl -X POST "http://localhost:8000/api/v1/analytics/retention-risk/member_123" \
  -H "Content-Type: application/json" \
  -d '{
    "factors": {
      "inactivity": 70,
      "engagement_decline": 60,
      "complaint_history": 40,
      "payment_issues": 30,
      "support_tickets": 20
    }
  }'
```

## Configuration

Edit `.env` file:

```env
# Application
APP_NAME="Association AI Intelligence Engine"
DEBUG=True
LOG_LEVEL=INFO

# API Server
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=True

# Ollama (Local LLM)
OLLAMA_BASE_URL=http://localhost:11434
LLM_MODEL=llama2
EMBEDDING_MODEL=nomic-embed-text

# Vector Database
CHROMA_DB_PATH=./data/chromadb

# PDF Processing
MAX_PDF_SIZE_MB=50
PDF_CHUNK_SIZE=512
PDF_CHUNK_OVERLAP=50

# RAG Settings
SIMILARITY_THRESHOLD=0.7
MAX_CONTEXT_DOCS=5
RAG_TEMPERATURE=0.7
```

## Running Tests

```bash
pytest tests/
pytest tests/ -v  # Verbose
pytest tests/ --cov=src  # With coverage
```

## Development

### Code Formatting
```bash
black src/ tests/
isort src/ tests/
```

### Type Checking
```bash
mypy src/
```

### Linting
```bash
flake8 src/ tests/
```

## Architecture Decisions

1. **Service-Repository Pattern**: Separation of business logic (services) from data access
2. **Local LLM Only**: Using Ollama ensures data privacy and no external API dependencies
3. **ChromaDB**: Lightweight, embeddable vector database with persistence
4. **Async FastAPI**: Modern async Python for high performance
5. **Pydantic V2**: Strong type safety and validation
6. **LangChain**: Flexibility in orchestrating LLM operations

## Security Considerations

- All data processing happens locally
- No external API calls for sensitive information
- PDF files stored in `/data` directory (add to `.gitignore`)
- Secret key should be changed in production
- Use HTTPS in production

## Performance Optimization

- Document chunking with overlap for better context preservation
- Cosine similarity for semantic search
- Async API endpoints for concurrent requests
- Vector store persistence to avoid re-indexing
- Configurable context window size

## Troubleshooting

### Ollama Connection Error
```
Error: Failed to connect to Ollama at http://localhost:11434
Solution: Ensure Ollama is running with `ollama serve`
```

### Vector Store Not Initializing
```
Error: Vector Store initialization failed
Solution: Check that /data directory exists and has write permissions
```

### PDF Ingestion Failed
```
Error: Text extraction failed
Solution: Ensure PDF is valid and contains extractable text
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Follow code style (black, isort)
4. Add tests for new features
5. Submit pull request

## License

MIT License - See LICENSE file for details

## Support

For issues and questions:
1. Check existing issues on GitHub
2. Submit detailed bug reports
3. Include environment details (Python version, OS, etc.)

---

**Note**: This is a POC (Proof of Concept). For production use, consider:
- Database migration from ChromaDB to PostgreSQL with pgvector
- Advanced authentication and authorization
- Rate limiting and API quotas
- Monitoring and alerting
- Backup and disaster recovery
- Load balancing for scaling
