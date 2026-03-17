# Getting Started Checklist

## ✅ Pre-Project Setup

### System Requirements
- [ ] Python 3.11+ installed
- [ ] pip package manager available
- [ ] Git installed (for version control)
- [ ] Terminal/Command Prompt access
- [ ] Administrator access (for installations)
- [ ] 8GB+ RAM available
- [ ] 10GB+ free disk space

### Optional but Recommended
- [ ] Docker Desktop installed
- [ ] IDE/Editor (VS Code, PyCharm, etc.)
- [ ] Postman or Insomnia (API testing)
- [ ] Git GUI client (optional)

---

## ⬆️ Step 1: Prepare Your System

### Windows Users
```batch
[ ] Open Command Prompt/PowerShell with Administrator
[ ] Verify Python: python --version
[ ] Verify pip: pip --version
[ ] Navigate to project directory
```

### Linux/macOS Users
```bash
[ ] Open Terminal
[ ] Verify Python: python3 --version
[ ] Verify pip: pip3 --version
[ ] Navigate to project directory
```

---

## 📥 Step 2: Get the Project

### Option A: Git Clone
```bash
[ ] Clone repository: git clone <repo-url>
[ ] Navigate to project: cd association-ai-intelligence
```

### Option B: Download & Extract
```bash
[ ] Download ZIP file
[ ] Extract to desired location
[ ] Open terminal in extracted folder
```

---

## 🐍 Step 3: Setup Python Environment

### Create Virtual Environment
```bash
[ ] Windows: python -m venv venv
[ ] Linux/macOS: python3 -m venv venv
```

### Activate Virtual Environment
```bash
[ ] Windows: venv\Scripts\activate
[ ] Linux/macOS: source venv/bin/activate
[ ] Verify activated: (venv) prompt appears
```

### Install Dependencies
```bash
[ ] Run: pip install -r requirements.txt
[ ] Wait for installation to complete
[ ] No errors appear (warnings are OK)
```

---

## 🔧 Step 4: Install Ollama (Critical!)

### Download & Install
```bash
[ ] Visit: https://ollama.ai
[ ] Download for your OS
[ ] Run installer
[ ] Complete installation
```

### Verify Installation
```bash
[ ] Open new terminal
[ ] Run: ollama
[ ] Help text appears
```

### Pull Required Models
```bash
[ ] Terminal 1: ollama serve (keeps running)
[ ] Terminal 2: ollama pull llama2
[ ] Terminal 2: ollama pull nomic-embed-text
[ ] Wait for downloads (5-10 minutes)
```

### Verify Models Ready
```bash
[ ] Run: curl http://localhost:11434/api/tags
[ ] JSON response with model list appears
```

---

## ⚙️ Step 5: Configure Environment

### Create .env File
```bash
[ ] Copy .env.example to .env
[ ] Or rename: cp .env.example .env
```

### Edit .env Settings
```env
[ ] APP_NAME="Association AI Intelligence Engine"
[ ] DEBUG=True
[ ] LOG_LEVEL=INFO
[ ] OLLAMA_BASE_URL=http://localhost:11434
[ ] LLM_MODEL=llama2
[ ] EMBEDDING_MODEL=nomic-embed-text
[ ] All paths are correct
```

### Verify .env
```bash
[ ] File exists in project root
[ ] All required variables present
[ ] No syntax errors in file
```

---

## 📁 Step 6: Initialize Project

### Run Initialization Script
```bash
[ ] Ensure virtual environment is activated
[ ] Run: python init_project.py
[ ] Folders created message appears
[ ] data/ directory now exists
```

### Verify Directory Structure
```bash
[ ] src/ folder exists
[ ] data/ folder exists
[ ] tests/ folder exists
[ ] All subdirectories created
```

---

## 🚀 Step 7: Start the API Server

### Terminal 1: Keep Ollama Running
```bash
[ ] ollama serve (should still be running)
[ ] No errors in Ollama terminal
```

### Terminal 2: Start FastAPI
```bash
[ ] Ensure virtual environment activated
[ ] Windows: python start.bat
[ ] Linux/macOS: ./start.sh
[ ] Or run: python -m uvicorn src.main:app --reload
[ ] "Uvicorn running on..." message appears
```

### Verify API is Running
```bash
[ ] No error exceptions
[ ] Message shows "Application startup complete"
[ ] Server listening on 0.0.0.0:8000
```

---

## 🌐 Step 8: Access API Documentation

### Open Browser
```bash
[ ] Navigate to: http://localhost:8000/docs
[ ] Swagger UI loads
[ ] All endpoints visible
```

### Test Health Endpoint
```bash
[ ] Click "GET /health" endpoint
[ ] Click "Try it out"
[ ] Click "Execute"
[ ] Response shows "status": "healthy"
```

---

## 📤 Step 9: Test Document Upload

### Prepare Test PDF
```bash
[ ] Have a PDF file ready (any PDF > 1KB)
[ ] File size < 50MB
[ ] File is valid/readable
```

### Upload PDF via API
```bash
[ ] Go to: POST /api/v1/documents/ingest
[ ] Click "Try it out"
[ ] Select your PDF file
[ ] Click "Execute"
[ ] Response shows document_id and metadata
```

### Verify Upload
```bash
[ ] Check GET /api/v1/documents/count
[ ] Count shows at least: 1
[ ] File appears in data/pdfs/
```

---

## 🤖 Step 10: Test RAG Query

### Prepare Query
```bash
[ ] Think of a question about the PDF content
[ ] Example: "What topics are covered?"
```

### Submit RAG Query
```bash
[ ] Go to: POST /api/v1/rag/query
[ ] Click "Try it out"
[ ] Enter query text
[ ] Click "Execute"
[ ] Response includes answer and sources
```

### Verify Results
```bash
[ ] Answer is generated (not empty)
[ ] Context documents included
[ ] Similarity scores show (0-1)
[ ] Processing time logged
```

---

## 📊 Step 11: Test Analytics

### Submit Risk Analysis
```bash
[ ] Go to: POST /api/v1/analytics/retention-risk/{member_id}
[ ] Click "Try it out"
[ ] Use member_id: "test_member_001"
[ ] Enter factors:
    {
      "inactivity": 70,
      "engagement_decline": 60,
      "complaint_history": 40,
      "payment_issues": 30,
      "support_tickets": 20
    }
[ ] Click "Execute"
```

### Verify Analysis
```bash
[ ] Response includes risk_level (HIGH, MEDIUM, LOW)
[ ] Risk_score is between 0-100
[ ] Recommendations list is populated
[ ] Contributing factors listed
```

---

## 🧪 Step 12: Run Tests (Optional but Recommended)

### Run Test Suite
```bash
[ ] Terminal 3 (new one)
[ ] Activate virtual environment
[ ] Run: pytest tests/
[ ] All tests pass
```

### Check Test Coverage
```bash
[ ] Run: pytest tests/ --cov=src
[ ] Coverage report generated
[ ] No critical sections uncovered
```

---

## 🐳 Step 13: Optional - Docker Setup

### Build Docker Image
```bash
[ ] Docker installed
[ ] Run: docker build -t association-ai:latest .
[ ] Build completes successfully
```

### Run with Docker Compose
```bash
[ ] Run: docker-compose up
[ ] Both Ollama and API containers start
[ ] API accessible at http://localhost:8000
```

### Stop Docker Services
```bash
[ ] Run: docker-compose down
[ ] Services stop gracefully
```

---

## 📚 Step 14: Review Documentation

### Essential Reading
- [ ] README.md - Overview
- [ ] SETUP_GUIDE.md - Deployment help
- [ ] API_DOCUMENTATION.md - API reference
- [ ] PROJECT_STRUCTURE.md - Architecture

### Code Exploration
- [ ] src/main.py - Application entry
- [ ] src/core/config.py - Settings
- [ ] src/services/rag.py - RAG implementation
- [ ] src/api/documents.py - Simple endpoint

### Examples & Patterns
- [ ] EXAMPLES.md - Code samples
- [ ] tests/ - Test examples
- [ ] dev_helper.py - Utility functions

---

## 🔍 Step 15: Validation & Verification

### Final Checks
```bash
[ ] Python 3.11+ active
[ ] Ollama running in separate terminal
[ ] API server running
[ ] API docs accessible
[ ] Health check passes
[ ] PDF upload works
[ ] RAG query works
[ ] Analytics endpoint works
[ ] No errors in logs
```

### Performance Check
```bash
[ ] Health check < 100ms
[ ] PDF upload < 10 seconds
[ ] RAG query < 5 seconds
[ ] Analytics < 1 second
```

### Data Verification
```bash
[ ] data/pdfs/ has uploaded files
[ ] data/chromadb/ has vector data
[ ] data/logs/ has log entries
[ ] .env file exists and valid
```

---

## 🛠️ Troubleshooting Checklist

### API Won't Start
- [ ] Is Ollama running? `ollama serve`
- [ ] Is port 8000 free? Test: `netstat -an | grep 8000`
- [ ] Virtual environment activated?
- [ ] All dependencies installed? `pip list`
- [ ] Check logs for errors

### PDF Upload Fails
- [ ] Is file actually a PDF?
- [ ] File size < 50MB?
- [ ] File name valid (no special chars)?
- [ ] data/pdfs/ writable?
- [ ] Check: `ls -la data/pdfs/`

### RAG Query Returns No Results
- [ ] Documents uploaded? Check: `GET /api/v1/documents/count`
- [ ] Wait 10 seconds after upload
- [ ] Lower similarity_threshold in query
- [ ] Check vector store: `python dev_helper.py`

### Ollama Connection Error
- [ ] Is Ollama running? `ollama serve`
- [ ] Is it on port 11434? Check: OLLAMA_BASE_URL in .env
- [ ] Models pulled? `ollama pull llama2`
- [ ] Test: `curl http://localhost:11434/api/tags`

---

## 📞 Support Resources

### When Something Goes Wrong
1. [ ] Check error messages carefully
2. [ ] Review logs: `tail -f data/logs/association_ai.log`
3. [ ] Run diagnostics: `python dev_helper.py`
4. [ ] Review SETUP_GUIDE.md troubleshooting
5. [ ] Check API_DOCUMENTATION.md error codes

### Quick Debug Commands
```bash
# Check Python setup
python --version
pip list

# Test Ollama
curl http://localhost:11434/api/tags

# Test API
curl http://localhost:8000/health

# Check vector store
python -c "from src.db.vector_store import VectorStore; vs = VectorStore(); vs.initialize(); print(f'Docs: {vs.get_collection_count()}')"

# View logs
tail -f data/logs/association_ai.log
```

---

## 🎯 Success Criteria

### You've Successfully Setup When:
- [x] Virtual environment working
- [x] Dependencies installed
- [x] Ollama running
- [x] API starts without errors
- [x] API documentation loads
- [x] Health check passes
- [x] PDF can be uploaded
- [x] RAG queries work
- [x] Analytics endpoints respond

### Ready for Development When:
- [x] All above criteria met
- [x] Tests pass
- [x] No warnings in logs
- [x] Can modify and test code
- [x] Docker works (optional)
- [x] Familiar with file structure

---

## 📅 Estimated Timeline

| Task | Time |
|------|------|
| System verification | 5 min |
| Python environment | 3 min |
| Dependency installation | 5-10 min |
| Ollama setup | 20-30 min |
| Configuration | 2 min |
| API startup | 1 min |
| Testing endpoints | 5 min |
| **Total** | **45-60 min** |

---

## 🎓 Next: Learning Path

### Week 1: Understanding
- [ ] Read all documentation
- [ ] Explore source code
- [ ] Test all endpoints
- [ ] Review examples

### Week 2: Customization
- [ ] Modify endpoints
- [ ] Add custom logic
- [ ] Write tests
- [ ] Deploy locally

### Week 3: Deployment
- [ ] Docker setup perfected
- [ ] Production .env created
- [ ] Performance tested
- [ ] Security reviewed

### Week 4: Production
- [ ] Deploy to production server
- [ ] Set up monitoring
- [ ] Create backup strategy
- [ ] Document customizations

---

## ✨ Common First Customizations

```python
# 1. Add authentication
# Edit src/core/security.py (create new file)

# 2. Modify risk factors
# Edit src/services/analytics.py RISK_FACTORS dict

# 3. Add custom endpoints
# Create new file in src/api/ and include router in main.py

# 4. Change chunking strategy
# Edit src/services/pdf_ingestion.py chunk_text()

# 5. Adjust prompt template
# Edit src/services/rag.py build_prompt()
```

---

## 🚀 Ready?

When you've completed this checklist:
1. You have a working RAG system
2. You understand the architecture
3. You can test all features
4. You're ready to customize

**Now start building!** 💪

---

## 📋 Quick Reference

### Key Commands
```bash
# Activate environment
venv\Scripts\activate          # Windows
source venv/bin/activate      # Linux/macOS

# Start Ollama
ollama serve                   # Terminal 1

# Start API
python start.bat              # Windows
./start.sh                    # Linux/macOS

# Run tests
pytest tests/

# Format code
black src/ tests/
isort src/ tests/

# Docker
docker-compose up
```

### Key URLs
```
API Docs: http://localhost:8000/docs
API: http://localhost:8000
Ollama: http://localhost:11434
```

### Key Files
```
Configuration: .env
Main app: src/main.py
Settings: src/core/config.py
Services: src/services/
API routes: src/api/
Database: src/db/vector_store.py
```

---

**Version**: 1.0  
**Last Updated**: February 2026  
**Status**: Production Ready

---

Good luck! You've got this! 🎉
