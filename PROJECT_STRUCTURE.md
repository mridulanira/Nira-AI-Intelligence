# Project Structure Guide

## Complete Directory Layout

```
association-ai-intelligence/
│
├── src/
│   ├── __init__.py                 # Main package init
│   │
│   ├── main.py                     # FastAPI app entry point
│   │
│   ├── api/                        # API Routes (FastAPI)
│   │   ├── __init__.py
│   │   ├── documents.py            # PDF ingestion endpoints
│   │   ├── rag.py                  # RAG query endpoints
│   │   ├── analytics.py            # Analytics endpoints
│   │   └── health.py               # Health check endpoints
│   │
│   ├── core/                       # Core Configuration & Utilities
│   │   ├── __init__.py
│   │   ├── config.py               # Pydantic Settings
│   │   ├── logger.py               # Loguru logging setup
│   │   └── exceptions.py           # Custom exceptions
│   │
│   ├── services/                   # Business Logic (Service Layer)
│   │   ├── __init__.py
│   │   ├── pdf_ingestion.py        # PDF processing logic
│   │   ├── rag.py                  # RAG implementation
│   │   ├── rag_enhancer.py         # Optional RAG enhancements
│   │   └── analytics.py            # Retention risk analysis
│   │
│   ├── db/                         # Database Layer
│   │   ├── __init__.py
│   │   └── vector_store.py         # ChromaDB wrapper class
│   │
│   ├── models/                     # Pydantic Data Models
│   │   └── __init__.py             # All API schemas and DTOs
│   │
│   └── utils/                      # Helper Utilities
│       └── __init__.py             # Text processing, hashing, etc.
│
├── tests/                          # Test Suite
│   ├── conftest.py                 # Pytest configuration
│   ├── test_config.py              # Configuration tests
│   ├── test_vector_store.py        # Vector store tests
│   └── test_analytics.py           # Analytics tests
│
├── data/                           # Data Storage (Local)
│   ├── pdfs/                       # Uploaded PDF files
│   ├── chromadb/                   # Vector database persistence
│   └── logs/                       # Application logs
│
├── .env                            # Environment variables (LOCAL - NOT IN GIT)
├── .env.example                    # Environment template
├── .gitignore                      # Git ignore rules
│
├── requirements.txt                # Python dependencies
├── pyproject.toml                  # Project metadata & build config
├── Dockerfile                      # Docker container definition
├── docker-compose.yml              # Multi-container orchestration
│
├── README.md                       # Project documentation
├── API_DOCUMENTATION.md            # Detailed API reference
├── PROJECT_STRUCTURE.md            # This file
│
├── start.bat                       # Windows startup script
├── start.sh                        # Linux/macOS startup script
├── init_project.py                 # Project initialization utility
└── dev_helper.py                   # Development utilities
```

## File Descriptions

### Core Application Files

| File | Purpose |
|------|---------|
| `src/main.py` | FastAPI application factory and entry point |
| `src/models/__init__.py` | Pydantic data models for API requests/responses |
| `src/core/config.py` | Settings management from environment variables |
| `src/core/logger.py` | Centralized logging configuration |
| `src/core/exceptions.py` | Custom exception classes |

### API Routes

| File | Endpoints | Purpose |
|------|-----------|---------|
| `src/api/health.py` | `GET /health` | API health checks |
| `src/api/documents.py` | `POST /api/v1/documents/ingest` | PDF ingestion |
| `src/api/documents.py` | `GET /api/v1/documents/count` | Document count |
| `src/api/rag.py` | `POST /api/v1/rag/query` | RAG queries |
| `src/api/analytics.py` | `POST /api/v1/analytics/retention-risk/*` | Risk analysis |

### Services

| Service | Classes | Responsibility |
|---------|---------|-----------------|
| `src/services/pdf_ingestion.py` | `PDFIngestionService` | PDF extraction, chunking, ingestion |
| `src/services/rag.py` | `RAGService` | Document retrieval, LLM integration |
| `src/services/analytics.py` | `AnalyticsService` | Risk scoring and analysis |
| `src/services/rag_enhancer.py` | `RAGEnhancer` | Query expansion, result reranking |

### Database

| File | Purpose |
|------|---------|
| `src/db/vector_store.py` | ChromaDB wrapper with CRUD operations |

## Architecture Patterns

### Service-Repository Pattern

```
API Route
    ↓
Service Layer (Business Logic)
    ↓
Repository/Database Layer
    ↓
External Services (ChromaDB, Ollama)
```

### Dependency Injection

```python
def some_endpoint(service: SomeService = Depends(get_service)):
    return service.do_something()
```

### Configuration Management

```python
from src.core.config import get_settings
settings = get_settings()  # Cached singleton
```

## Module Organization

### By Functionality

```
Document Ingestion:
  - src/models/PDFDocumentMetadata
  - src/services/pdf_ingestion.py
  - src/api/documents.py

RAG Pipeline:
  - src/models/RAGQuery
  - src/models/RAGResponse
  - src/services/rag.py
  - src/api/rag.py

Analytics:
  - src/models/RetentionRiskAnalysis
  - src/services/analytics.py
  - src/api/analytics.py
```

### By Layer

```
API Layer (FastAPI):
  src/api/*.py

Business Logic:
  src/services/*.py

Data Access:
  src/db/*.py

Data Models:
  src/models/*.py

Infrastructure:
  src/core/*.py
```

## Configuration Files

### .env (Runtime)
- Ollama connection settings
- Vector database paths
- API configuration
- Security settings

### pyproject.toml (Build Configuration)
- Project metadata
- Dependencies (main and dev)
- Tool configurations (black, isort, mypy, pytest)

### Dockerfile
- Container image definition
- Base image: Python 3.11-slim
- Health checks included

### docker-compose.yml
- Multi-container setup
- Ollama + API services
- Network and volume configuration

## Development Workflow

### 1. Local Development
```
Edit code → Run tests → Start dev server → Test endpoints
```

### 2. Testing
```
pytest tests/                    # Run all tests
pytest tests/ -v               # Verbose output
pytest tests/ --cov=src        # With coverage
```

### 3. Code Quality
```
black src/ tests/              # Format code
isort src/ tests/              # Sort imports
flake8 src/ tests/             # Lint
mypy src/                      # Type check
```

### 4. Docker Deployment
```
docker-compose up              # Run full stack
docker-compose down            # Stop services
```

## Data Flow

### Document Ingestion Flow

```
PDF Upload
    ↓
PDFIngestionService.ingest_pdf()
    ├→ Validate PDF
    ├→ Extract text
    ├→ Chunk text
    └→ Add to VectorStore
        └→ ChromaDB stores embeddings
```

### RAG Query Flow

```
User Query
    ↓
RAGService.process_query()
    ├→ Retrieve similar documents
    ├→ Build prompt with context
    ├→ Generate answer via Ollama LLM
    └→ Return response with sources
```

### Analytics Flow

```
Member Factors
    ↓
AnalyticsService.analyze_member_retention_risk()
    ├→ Calculate risk score
    ├→ Determine risk level
    ├→ Generate recommendations
    └→ Return analysis
```

## Security Considerations

### Local Storage
- PDFs stored in `data/pdfs/` (add to .gitignore)
- Vector DB in `data/chromadb/` (local persistence)
- Logs in `data/logs/` (with rotation)

### Environment Variables
- Secret keys in .env (NOT committed)
- Use .env.example as template
- Change SECRET_KEY for production

### API Security
- CORS middleware configured
- Custom exception handling
- Error messages don't expose internal details

## Performance Optimization

### Caching
- Settings cached with `@lru_cache()`
- Vector store connection reused

### Async Operations
- All FastAPI endpoints are async
- Non-blocking I/O operations

### Indexing
- ChromaDB creates indexes automatically
- Cosine similarity for semantic search
- Configurable chunk size and overlap

## Scalability Considerations

### Current Limitations
- Single server deployment
- SQLite backend for ChromaDB
- Local file storage

### Future Improvements
- PostgreSQL + pgvector backend
- Distributed vector indexing
- Redis caching layer
- Horizontal scaling

## Testing Strategy

### Unit Tests
- Configuration loading (`test_config.py`)
- Vector store operations (`test_vector_store.py`)
- Analytics calculations (`test_analytics.py`)

### Integration Tests
- Full PDF ingestion pipeline
- End-to-end RAG query
- Multi-step analytics workflow

### Manual Testing
- API endpoints via Swagger UI (`/docs`)
- cURL commands
- Python requests library

## Debugging Tips

### Enable Debug Mode
```python
# In .env
DEBUG=True
LOG_LEVEL=DEBUG
```

### Check Logs
```bash
tail -f data/logs/association_ai.log
```

### Test Vector Store
```python
from src.db.vector_store import VectorStore
store = VectorStore()
store.initialize()
print(store.get_collection_count())
```

### Test Ollama Connection
```bash
curl http://localhost:11434/api/tags
```

## Version Control

### What's Committed
- Source code (`src/`)
- Configuration templates (`.env.example`)
- Dependencies (`requirements.txt`, `pyproject.toml`)
- Tests (`tests/`)
- Documentation (`README.md`, API_DOCUMENTATION.md`)

### What's Ignored
- Virtual environment (`venv/`)
- Environment files (`.env`)
- Data files (`data/pdfs/`, `data/chromadb/`)
- Cache (`__pycache__/`, `.pytest_cache/`)
- IDE files (`.vscode/`, `.idea/`)

---

For deployment instructions, see [README.md](README.md).
For API usage, see [API_DOCUMENTATION.md](API_DOCUMENTATION.md).
