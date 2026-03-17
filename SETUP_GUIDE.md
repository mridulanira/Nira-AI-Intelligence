# Setup & Deployment Guide

## Prerequisites

- **OS**: Windows, macOS, or Linux
- **Python**: 3.11 or higher
- **Ollama**: Installed and running locally
- **RAM**: 8GB minimum (16GB recommended)
- **Disk**: 10GB for vector database and PDFs

## Installation Steps

### 1. Download & Extract Project

```bash
# Navigate to your projects directory
cd path/to/your/projects

# Clone or extract the project
git clone <repository-url>
cd association-ai-intelligence
```

### 2. Setup Python Environment

#### On Windows:
```batch
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize project
python init_project.py

# Start the API
python start.bat
```

#### On Linux/macOS:
```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize project
python init_project.py

# Make startup script executable
chmod +x start.sh

# Start the API
./start.sh
```

### 3. Install & Run Ollama

#### Installation
- Download from: https://ollama.ai
- Follow platform-specific installation instructions

#### Start Ollama Server

```bash
# Terminal 1: Start Ollama service
ollama serve

# Terminal 2: Pull models
ollama pull llama2
ollama pull nomic-embed-text
```

#### Verify Installation
```bash
# Test Ollama connection
curl http://localhost:11434/api/tags

# Should return JSON with available models
```

### 4. Configure Environment

Edit `.env` file with your settings:

```env
# Application
APP_NAME="Association AI Intelligence Engine"
DEBUG=True
LOG_LEVEL=INFO

# API Server
API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=True

# Ollama Configuration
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

### 5. Start Development Server

The API will be available at: **http://localhost:8000**

```bash
# With hot-reload (development)
python -m uvicorn src.main:app --reload

# Manual start
python -m uvicorn src.main:app --host 0.0.0.0 --port 8000
```

### 6. Access API Documentation

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **JSON Schema**: http://localhost:8000/openapi.json

---

## Quick Start Checklist

- [ ] Python 3.11+ installed
- [ ] Virtual environment created and activated
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] Ollama installed and running
- [ ] Models pulled: `llama2` and `nomic-embed-text`
- [ ] `.env` file configured
- [ ] FastAPI server started: `uvicorn src.main:app --reload`
- [ ] API accessible at http://localhost:8000/docs

---

## Docker Deployment

### Quick Start with Docker

```bash
# Build and run with Docker Compose
docker-compose up

# Services will be available:
# - API: http://localhost:8000
# - Ollama: http://localhost:11434
```

### Manual Docker Building

```bash
# Build image
docker build -t association-ai:latest .

# Run container
docker run -p 8000:8000 \
  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 \
  -v $(pwd)/data:/data \
  association-ai:latest
```

---

## Testing the Installation

### 1. Health Check

```bash
curl http://localhost:8000/health
```

Expected response:
```json
{
  "status": "healthy",
  "version": "0.1.0",
  "services": {
    "vector_store": "healthy (0 documents)",
    "ollama": "check manually"
  }
}
```

### 2. Test with Sample PDF

```bash
# Create a simple test
python -c "
from src.core.logger import setup_logger
setup_logger()

from src.db.vector_store import VectorStore
store = VectorStore()
store.initialize()
print(f'Vector Store Status: OK')
print(f'Documents in store: {store.get_collection_count()}')
"
```

### 3. Run Unit Tests

```bash
# Install test dependencies
pip install -e ".[dev]"

# Run tests
pytest tests/

# Run with coverage
pytest tests/ --cov=src
```

---

## Troubleshooting

### Problem: ModuleNotFoundError: No module named 'src'

**Solution**: Ensure you're running from project root and virtual environment is activated.

```bash
# Check current directory
pwd  # Should show project root

# Check Python path
python -c "import sys; print(sys.path)"

# Reinstall in development mode
pip install -e .
```

### Problem: OLLAMA_BASE_URL connection refused

**Solution**: Ensure Ollama is running.

```bash
# In separate terminal
ollama serve

# Check connection
curl http://localhost:11434/api/tags
```

### Problem: ChromaDB initialization fails

**Solution**: Check data directory permissions.

```bash
# Fix permissions
chmod -R 755 data/

# Or recreate
rm -rf data/chromadb
mkdir -p data/chromadb
```

### Problem: PDF ingestion fails with "No text found"

**Solution**: Ensure PDF is valid and contains extractable text.

```bash
# Test PDF reading
python -c "
from pypdf import PdfReader
reader = PdfReader('path/to/pdf.pdf')
print(f'Pages: {len(reader.pages)}')
"
```

### Problem: Slow response times

**Solution**: Check system resources and optimize settings.

```bash
# Monitor system
# Windows: Task Manager
# macOS: Activity Monitor
# Linux: top or htop

# Reduce chunk size for faster queries
PDF_CHUNK_SIZE=256  # Smaller chunks

# Reduce max context docs
MAX_CONTEXT_DOCS=3  # Fewer documents
```

---

## Production Deployment

### Pre-production Checklist

- [ ] Change `DEBUG=False` in .env
- [ ] Update `SECRET_KEY` with strong random value
- [ ] Set `LOG_LEVEL=INFO` or higher
- [ ] Use strong database credentials
- [ ] Enable CORS only for trusted domains
- [ ] Setup HTTPS/TLS certificates
- [ ] Configure proper logging rotation
- [ ] Setup monitoring and alerting
- [ ] Regular database backups

### Production Environment File

```env
# Production .env
APP_NAME="Association AI Intelligence Engine"
DEBUG=False
LOG_LEVEL=INFO

API_HOST=0.0.0.0
API_PORT=8000
API_RELOAD=False  # Disable in production

OLLAMA_BASE_URL=http://ollama:11434
LLM_MODEL=mistral  # Or llama2

CHROMA_DB_PATH=/data/chromadb

SECRET_KEY=<CHANGE_THIS_TO_RANDOM_STRING>
ALGORITHM=HS256

MAX_PDF_SIZE_MB=100
SIMILARITY_THRESHOLD=0.6
MAX_CONTEXT_DOCS=3
RAG_TEMPERATURE=0.5
```

### Docker Compose Production

```bash
# Production deployment
docker-compose -f docker-compose.yml up -d

# View logs
docker-compose logs -f api

# Stop services
docker-compose down
```

### Kubernetes Deployment

```yaml
# k8s/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: association-api
spec:
  replicas: 2
  selector:
    matchLabels:
      app: association-api
  template:
    metadata:
      labels:
        app: association-api
    spec:
      containers:
      - name: api
        image: association-ai:latest
        ports:
        - containerPort: 8000
        env:
        - name: OLLAMA_BASE_URL
          value: http://ollama:11434
        resources:
          requests:
            memory: "2Gi"
            cpu: "1"
```

---

## Monitoring & Logging

### View Application Logs

```bash
# Real-time logs
tail -f data/logs/association_ai.log

# With filtering
grep ERROR data/logs/association_ai.log
```

### Performance Metrics

Enable in code:
```python
# Automatically tracked in RAGResponse.processing_time_ms
# Use for monitoring query performance
```

### Health Checks

```bash
# Regular health monitoring
while true; do
  curl -s http://localhost:8000/health | jq .
  sleep 30
done
```

---

## Maintenance

### Regular Tasks

- **Daily**: Monitor logs for errors
- **Weekly**: Check vector store size
- **Monthly**: Backup data directory
- **Quarterly**: Update dependencies

### Database Maintenance

```bash
# Backup vector database
cp -r data/chromadb data/chromadb.backup.$(date +%Y%m%d)

# Clean old logs
find data/logs -name "*.log" -mtime +30 -delete
```

### Dependency Updates

```bash
# Check for outdated packages
pip list --outdated

# Update specific package
pip install --upgrade langchain

# Regenerate lock file
pip freeze > requirements.txt
```

---

## Performance Tuning

### Vector Store Optimization

```python
# In .env
PDF_CHUNK_SIZE=256      # Smaller = faster queries, smaller index
MAX_CONTEXT_DOCS=3      # Fewer docs = faster retrieval
SIMILARITY_THRESHOLD=0.6  # Higher threshold = fewer results
```

### LLM Optimization

```python
# In .env
RAG_TEMPERATURE=0.3     # Lower = faster, more consistent
LLM_MODEL=mistral       # Faster than llama2
```

### Infrastructure

- Use SSD for data directory
- Allocate sufficient RAM
- Monitor CPU usage
- Consider GPU acceleration for Ollama

---

## Support & Resources

- **Documentation**: [README.md](README.md)
- **API Reference**: [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
- **Project Structure**: [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)
- **GitHub Issues**: [GitHub Repository]
- **Community Support**: Check discussions/forums

---

**Version**: 0.1.0  
**Last Updated**: 2026-02-12  
**Status**: *Active Development*
