# File Manifest & Index

## Project: Association AI Intelligence Engine
**Version**: 0.1.0  
**Created**: February 2026  
**Status**: Production Ready

---

## 📁 Root Level Files

### Configuration & Setup
| File | Purpose | Type |
|------|---------|------|
| `.env.example` | Environment template | Config |
| `.gitignore` | Git ignore rules | Config |
| `.env` | Runtime environment (NOT IN REPO) | Config |
| `requirements.txt` | Python dependencies | Dependencies |
| `pyproject.toml` | Project metadata & build config | Build |

### Application Entry Points
| File | Purpose | Type |
|------|---------|------|
| `start.bat` | Windows startup script | Script |
| `start.sh` | Linux/macOS startup script | Script |
| `init_project.py` | Project initialization | Utility |
| `dev_helper.py` | Development utilities | Utility |

### Docker
| File | Purpose | Type |
|------|---------|------|
| `Dockerfile` | Container definition | Docker |
| `docker-compose.yml` | Multi-container setup | Docker |

### Documentation
| File | Purpose | Type | Read If |
|------|---------|------|---------|
| `README.md` | 📖 Project overview | Docs | First start |
| `SETUP_GUIDE.md` | 🛠️ Installation & deployment | Docs | Need help setting up |
| `API_DOCUMENTATION.md` | 📚 Complete API reference | Docs | Building client |
| `PROJECT_STRUCTURE.md` | 🏗️ Architecture guide | Docs | Understanding code |
| `EXAMPLES.md` | 💡 Code samples | Docs | Learning patterns |
| `GETTING_STARTED.md` | ✅ Step-by-step checklist | Docs | First time setup |
| `IMPLEMENTATION_SUMMARY.md` | 📋 What's implemented | Docs | Project overview |
| `FILE_MANIFEST.md` | 📑 This file | Docs | Finding things |

---

## 🗂️ /src - Application Code

### Main Application
| File | Class/Function | Purpose |
|------|---|---|
| `__init__.py` | - | Package initializer |
| `main.py` | `create_app()` | FastAPI application factory |
| | `lifespan()` | App startup/shutdown events |

### /src/api - API Routes
| File | Class/Function | Purpose | Endpoints |
|------|---|---|---|
| `__init__.py` | - | Router exports | - |
| `health.py` | `health_check()` | Health status | `GET /health` |
| `documents.py` | `ingest_pdf()` | PDF upload | `POST /api/v1/documents/ingest` |
| | `get_document_count()` | Doc count | `GET /api/v1/documents/count` |
| `rag.py` | `query_rag()` | RAG queries | `POST /api/v1/rag/query` |
| `analytics.py` | `analyze_retention_risk()` | Member analysis | `POST /api/v1/analytics/retention-risk/{id}` |
| | `bulk_analyze_retention_risk()` | Bulk analysis | `POST /api/v1/analytics/retention-risk/bulk` |

### /src/core - Core Configuration
| File | Class/Function | Purpose |
|------|---|---|
| `__init__.py` | - | Core exports |
| `config.py` | `Settings` | Pydantic settings class |
| | `get_settings()` | Get cached settings |
| `logger.py` | `setup_logger()` | Configure loguru |
| | `get_logger()` | Get logger instance |
| `exceptions.py` | `IntelligenceEngineException` | Base exception |
| | `PDFIngestionException` | PDF errors |
| | `VectorDBException` | Database errors |
| | `RAGException` | RAG pipeline errors |
| | `OllamaConnectionException` | LLM connection errors |

### /src/services - Business Logic
| File | Class | Methods | Purpose |
|------|-------|---------|---------|
| `__init__.py` | - | - | Service exports |
| `pdf_ingestion.py` | `PDFIngestionService` | `ingest_pdf()` | PDF processing |
| | | `extract_text_from_pdf()` | Text extraction |
| | | `chunk_text()` | Chunking logic |
| | | `validate_pdf_file()` | Validation |
| `rag.py` | `RAGService` | `initialize()` | LLM setup |
| | | `process_query()` | Full RAG pipeline |
| | | `retrieve_context()` | Document retrieval |
| | | `generate_answer()` | LLM inference |
| `rag_enhancer.py` | `RAGEnhancer` | `expand_query()` | Query expansion |
| | | `rerank_results()` | Result reranking |
| | | `calculate_confidence()` | Confidence scoring |
| `analytics.py` | `AnalyticsService` | `analyze_member_retention_risk()` | Risk analysis |
| | | `calculate_risk_score()` | Score calculation |
| | | `bulk_analyze_members()` | Bulk processing |

### /src/db - Data Access Layer
| File | Class | Methods | Purpose |
|------|-------|---------|---------|
| `__init__.py` | - | - | DB exports |
| `vector_store.py` | `VectorStore` | `initialize()` | ChromaDB setup |
| | | `add_documents()` | Add to index |
| | | `query()` | Semantic search |
| | | `delete()` | Remove docs |
| | | `persist()` | Save to disk |

### /src/models - Data Models
| File | Class | Purpose |
|------|-------|---------|
| `__init__.py` | All schemas | API request/response models |
| | `PDFDocumentMetadata` | PDF metadata |
| | `DocumentChunk` | Text chunk |
| | `IngestedDocument` | Upload response |
| | `RAGQuery` | Query request |
| | `RAGResponse` | Query response |
| | `ContextDocument` | Retrieved doc |
| | `RetentionRiskAnalysis` | Risk analysis |
| | `ErrorResponse` | Error response |
| `extended.py` | Advanced models | Optional features |
| | `DocumentStats` | Document statistics |
| | `QueryPerformanceMetrics` | Performance tracking |
| | `MemberProfile` | Member data |

### /src/utils - Utilities
| File | Function | Purpose |
|------|----------|---------|
| `__init__.py` | `hash_file()` | File hashing |
| | `clean_text()` | Text normalization |
| | `chunk_list()` | List chunking |

---

## 🧪 /tests - Test Suite

| File | Test Class | Test Methods | Purpose |
|------|---|---|---|
| `conftest.py` | - | `test_pdf_path()` | Pytest fixtures |
| | | `test_data_dir()` | Test helpers |
| `test_config.py` | - | `test_get_settings()` | Configuration tests |
| | | `test_settings_project_root()` | Path tests |
| | | `test_settings_data_dir()` | Directory tests |
| `test_vector_store.py` | - | `test_vector_store_initialization()` | Vector store tests |
| | | `test_vector_store_add_documents()` | Document operations |
| | | `test_vector_store_collection_count()` | Index management |
| `test_analytics.py` | - | `test_analytics_service_initialization()` | Analytics tests |
| | | `test_calculate_risk_score()` | Score calculation |
| | | `test_determine_risk_level()` | Risk classification |
| | | `test_analyze_member_retention_risk()` | Full analysis |

---

## 📁 /data - Local Storage (Auto-created)

| Directory | Contents | Purpose |
|-----------|----------|---------|
| `pdfs/` | *.pdf | Uploaded PDF files |
| `chromadb/` | vector index | Vector database persistence |
| `logs/` | *.log | Application logs |

**Note**: All files in `/data` are gitignored and local only.

---

## 📊 File Organization by Function

### Database Operations
```
src/db/vector_store.py
    ↓
src/models/DocumentChunk
src/models/IngestedDocument
```

### PDF Ingestion
```
src/api/documents.py
    ↓
src/services/pdf_ingestion.py
    ↓
src/db/vector_store.py
```

### RAG Pipeline
```
src/api/rag.py
    ↓
src/services/rag.py
    ├→ src/db/vector_store.py (retrieve)
    ├→ LangChain + Ollama (generate)
    └→ src/services/rag_enhancer.py (optional)
```

### Analytics
```
src/api/analytics.py
    ↓
src/services/analytics.py
```

### Configuration
```
.env
    ↓
src/core/config.py
    ├→ settings access
    ├→ logging setup
    └→ path management
```

---

## 🔄 File Dependencies

```
main.py
├── core/config.py
├── core/logger.py
├── api/health.py
├── api/documents.py
│   ├── services/pdf_ingestion.py
│   ├── db/vector_store.py
│   └── models/__init__.py
├── api/rag.py
│   ├── services/rag.py
│   ├── db/vector_store.py
│   └── models/__init__.py
└── api/analytics.py
    ├── services/analytics.py
    └── models/__init__.py

services/rag.py
├── db/vector_store.py
├── core/config.py
├── core/logger.py
├── core/exceptions.py
└── models/__init__.py

services/pdf_ingestion.py
├── db/vector_store.py
├── core/config.py
├── core/logger.py
├── core/exceptions.py
└── models/__init__.py
```

---

## 📝 File Size Reference

| Category | Typical Size | Notes |
|----------|------|-------|
| Python modules | 2-5 KB | Source code |
| API files | 3-6 KB | Endpoints |
| Service files | 4-8 KB | Business logic |
| Models | 8-12 KB | Pydantic schemas |
| Docs | 20-50 KB | Markdown |
| Config | <1 KB | Settings |

---

## 🎯 File Purpose Summary

### Must Read First
1. README.md - Project overview
2. GETTING_STARTED.md - Setup guide
3. SETUP_GUIDE.md - Detailed instructions

### Essential Code Files
1. src/main.py - Application entry
2. src/core/config.py - All settings
3. src/services/ - Business logic
4. src/api/ - Endpoints

### Reference Files
1. API_DOCUMENTATION.md - All endpoints
2. EXAMPLES.md - Code samples
3. PROJECT_STRUCTURE.md - Architecture
4. FILE_MANIFEST.md - This file

### Configuration
1. .env.example - Template
2. requirements.txt - Dependencies
3. pyproject.toml - Project config

### Deployment
1. Dockerfile - Container
2. docker-compose.yml - Multi-container
3. start.bat / start.sh - Startup

---

## 🔍 Finding Things

### "How do I..."

| Task | File | Location |
|------|------|----------|
| Change settings | .env.example | Root |
| Add API endpoint | src/api/ | New file in api/ |
| Add business logic | src/services/ | New class in services/ |
| Get started | GETTING_STARTED.md | Root |
| Understand API | API_DOCUMENTATION.md | Root |
| Deploy with Docker | docker-compose.yml | Root |
| Configure logging | src/core/logger.py | src/core/ |
| Write tests | tests/ | tests/ |
| Handle errors | src/core/exceptions.py | src/core/ |
| Store data | src/db/vector_store.py | src/db/ |

---

## 📊 Code Statistics

| Metric | Count |
|--------|-------|
| Python files | 20+ |
| API endpoints | 7 |
| Service classes | 4 |
| Data models | 15+ |
| Test files | 4 |
| Documentation files | 8 |
| Configuration files | 3 |
| Total lines of code | 2000+ |
| Total documentation | 5000+ lines |

---

## 🔐 Security Files

| File | Purpose |
|------|---------|
| `.env.example` | Template (safe to commit) |
| `.env` | NEVER commit (in .gitignore) |
| `.gitignore` | Prevents accidental commits |
| `src/core/exceptions.py` | Error handling |
| `src/core/config.py` | Settings validation |

---

## 🚀 Development Files

| File | Purpose |
|------|---------|
| `dev_helper.py` | Development utilities |
| `init_project.py` | Project initialization |
| `start.bat` | Windows startup |
| `start.sh` | Linux/macOS startup |
| `pyproject.toml` | Development config |
| `tests/` | Test suite |

---

## 📦 Dependency Files

| File | Purpose |
|------|---------|
| `requirements.txt` | All dependencies |
| `pyproject.toml` | Build & tool config |
| `Dockerfile` | Container dependencies |
| `docker-compose.yml` | Service dependencies |

---

## 📋 Checklist: Files to Know

- [ ] Understand `README.md` - Start here
- [ ] Follow `GETTING_STARTED.md` - Setup steps
- [ ] Check `src/main.py` - App entry point
- [ ] Review `src/core/config.py` - Configuration
- [ ] Explore `src/api/` - Endpoints
- [ ] Study `src/services/` - Business logic
- [ ] Practice with `EXAMPLES.md` - Code patterns
- [ ] Reference `API_DOCUMENTATION.md` - API usage
- [ ] Consult `PROJECT_STRUCTURE.md` - Architecture
- [ ] Remember `FILE_MANIFEST.md` - This guide

---

## 🎓 Learning Path

### Day 1: Setup
- [ ] Read README.md
- [ ] Follow GETTING_STARTED.md
- [ ] Get everything running

### Day 2-3: Understanding
- [ ] Review PROJECT_STRUCTURE.md
- [ ] Explore src/main.py
- [ ] Read API_DOCUMENTATION.md

### Day 4-5: Coding
- [ ] Study EXAMPLES.md
- [ ] Review each service file
- [ ] Run tests: pytest tests/

### Day 6-7: Customization
- [ ] Modify endpoints
- [ ] Add business logic
- [ ] Write your own tests

---

## 💾 Version Control

### Committed Files
✅ All .py source code  
✅ All documentation  
✅ Config templates  
✅ Tests  
✅ Docker config  

### Ignored Files (Git)
❌ .env (use .env.example)  
❌ data/ directory  
❌ __pycache__/  
❌ venv/  
❌ .log files  

---

## 📞 Quick Reference Commands

```bash
# Find file by name
find . -name "*filename*"

# Show all Python files
find . -name "*.py" | head

# Count lines of code
find src -name "*.py" -exec wc -l {} +

# List all API endpoints
grep -r "@router" src/api/

# Search for specific class
grep -r "class ClassName" src/

# Find TODO/FIXME comments
grep -r "TODO\|FIXME" src/
```

---

**Total Files**: 50+  
**Total Size**: ~500 KB (code + docs)  
**Status**: Production Ready  

Happy coding! 🚀

---

*Last Updated: February 2026*  
*Version: 0.1.0*
