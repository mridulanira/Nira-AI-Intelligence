# API Documentation

## Association AI Intelligence Engine - Complete API Reference

### Base URL
```
http://localhost:8000
```

### Authentication
Currently, no authentication is required. For production, implement JWT token validation.

---

## Endpoints

### 1. Health Check

#### GET /health
Check API health status and services.

**Response:**
```json
{
  "status": "healthy",
  "version": "0.1.0",
  "services": {
    "vector_store": "healthy (128 documents)",
    "ollama": "check manually"
  }
}
```

---

## Document Management

### 2. Ingest PDF Document

#### POST /api/v1/documents/ingest
Upload and ingest a PDF document into the vector store.

**Content-Type:** multipart/form-data

**Parameters:**
- `file` (File, required): PDF file to upload

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/api/v1/documents/ingest" \
  -F "file=@member_handbook.pdf"
```

**Python Example:**
```python
import requests

with open("member_handbook.pdf", "rb") as f:
    files = {"file": f}
    response = requests.post(
        "http://localhost:8000/api/v1/documents/ingest",
        files=files
    )
    print(response.json())
```

**Response (201 Created):**
```json
{
  "document_id": "550e8400-e29b-41d4-a716-446655440000",
  "document_name": "member_handbook.pdf",
  "document_type": "pdf",
  "chunks_count": 45,
  "metadata": {
    "file_name": "member_handbook.pdf",
    "file_size_bytes": 2048576,
    "pages_count": 25,
    "upload_timestamp": "2026-02-12T10:30:45.123456"
  },
  "ingestion_timestamp": "2026-02-12T10:30:45.123456"
}
```

**Error Responses:**
- `400 Bad Request`: File is not a PDF or exceeds size limit
- `500 Internal Server Error`: Ingestion process failed

---

### 3. Get Document Count

#### GET /api/v1/documents/count
Get total number of documents in the vector store.

**Response:**
```json
{
  "total_documents": 128
}
```

---

## RAG Queries

### 4. Query Knowledge Base

#### POST /api/v1/rag/query
Query the knowledge base with RAG (Retrieval-Augmented Generation).

**Request Body:**
```json
{
  "query": "What are the membership benefits?",
  "max_context_docs": 5,
  "similarity_threshold": 0.7,
  "include_sources": true
}
```

**Parameters:**
- `query` (string, required): Your question (3-1000 characters)
- `max_context_docs` (integer, optional): Max documents to retrieve (default: 5)
- `similarity_threshold` (number, optional): Minimum similarity score (0-1, default: 0.7)
- `include_sources` (boolean, optional): Include source documents (default: true)

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/api/v1/rag/query" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What are the membership benefits?",
    "max_context_docs": 5,
    "similarity_threshold": 0.7,
    "include_sources": true
  }'
```

**Python Example:**
```python
import requests

query_data = {
    "query": "What are the membership benefits?",
    "max_context_docs": 5,
    "similarity_threshold": 0.7,
    "include_sources": True
}

response = requests.post(
    "http://localhost:8000/api/v1/rag/query",
    json=query_data
)

print(response.json())
```

**Response (200 OK):**
```json
{
  "answer": "Based on the association documents, membership benefits include: 1. Access to exclusive member events throughout the year, 2. Networking opportunities with industry peers, 3. Access to the online member portal with resources and tools, 4. Discounts on additional training and certifications, 5. Member newsletter and updates on industry trends.",
  "context_documents": [
    {
      "document_id": "550e8400-e29b-41d4-a716-446655440000",
      "document_name": "member_handbook.pdf",
      "chunk_content": "Member benefits include access to exclusive events and networking opportunities with other professionals...",
      "page_number": 3,
      "similarity_score": 0.92
    },
    {
      "document_id": "550e8400-e29b-41d4-a716-446655440000",
      "document_name": "member_handbook.pdf",
      "chunk_content": "Members can access the member portal for resources, tools, and support materials...",
      "page_number": 5,
      "similarity_score": 0.87
    }
  ],
  "confidence_score": 0.89,
  "processing_time_ms": 245.67
}
```

**Error Responses:**
- `400 Bad Request`: Invalid query parameters
- `503 Service Unavailable`: Ollama LLM service is not running
- `500 Internal Server Error`: Query processing failed

---

## Analytics & Risk Analysis

### 5. Analyze Member Retention Risk

#### POST /api/v1/analytics/retention-risk/{member_id}
Analyze retention risk for a member.

**Parameters:**
- `member_id` (string, path, required): Member identifier

**Request Body:**
```json
{
  "factors": {
    "inactivity": 70,
    "engagement_decline": 60,
    "complaint_history": 40,
    "payment_issues": 30,
    "support_tickets": 20
  }
}
```

**cURL Example:**
```bash
curl -X POST "http://localhost:8000/api/v1/analytics/retention-risk/member_12345" \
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

**Python Example:**
```python
import requests

member_data = {
    "factors": {
        "inactivity": 70,
        "engagement_decline": 60,
        "complaint_history": 40,
        "payment_issues": 30,
        "support_tickets": 20
    }
}

response = requests.post(
    "http://localhost:8000/api/v1/analytics/retention-risk/member_12345",
    json=member_data
)

print(response.json())
```

**Response (200 OK):**
```json
{
  "member_id": "member_12345",
  "risk_level": "HIGH",
  "risk_score": 56.5,
  "contributing_factors": [
    "inactivity: 70%",
    "engagement_decline: 60%",
    "complaint_history: 40%",
    "payment_issues: 30%",
    "support_tickets: 20%"
  ],
  "recommendations": [
    "Schedule immediate member check-in call",
    "Offer special renewal incentive or loyalty reward",
    "Assign dedicated account manager",
    "Provide personalized value summary",
    "Create customized engagement plan"
  ],
  "analysis_timestamp": "2026-02-12T10:35:22.123456"
}
```

---

### 6. Bulk Member Retention Analysis

#### POST /api/v1/analytics/retention-risk/bulk
Analyze retention risk for multiple members in bulk.

**Request Body:**
```json
{
  "member_data": [
    {
      "member_id": "member_001",
      "factors": {
        "inactivity": 70,
        "engagement_decline": 60,
        "complaint_history": 40,
        "payment_issues": 30,
        "support_tickets": 20
      }
    },
    {
      "member_id": "member_002",
      "factors": {
        "inactivity": 20,
        "engagement_decline": 15,
        "complaint_history": 5,
        "payment_issues": 10,
        "support_tickets": 3
      }
    }
  ]
}
```

**Python Example:**
```python
import requests

bulk_data = [
    {
        "member_id": "member_001",
        "factors": {
            "inactivity": 70,
            "engagement_decline": 60,
            "complaint_history": 40,
            "payment_issues": 30,
            "support_tickets": 20
        }
    },
    {
        "member_id": "member_002",
        "factors": {
            "inactivity": 20,
            "engagement_decline": 15,
            "complaint_history": 5,
            "payment_issues": 10,
            "support_tickets": 3
        }
    }
]

response = requests.post(
    "http://localhost:8000/api/v1/analytics/retention-risk/bulk",
    json={"member_data": bulk_data}
)

print(response.json())
```

**Response (200 OK):**
```json
[
  {
    "member_id": "member_001",
    "risk_level": "HIGH",
    "risk_score": 56.5,
    "contributing_factors": [...],
    "recommendations": [...],
    "analysis_timestamp": "2026-02-12T10:35:22.123456"
  },
  {
    "member_id": "member_002",
    "risk_level": "LOW",
    "risk_score": 15.2,
    "contributing_factors": [...],
    "recommendations": [...],
    "analysis_timestamp": "2026-02-12T10:35:23.123456"
  }
]
```

---

## Error Handling

All endpoints return error responses with the following format:

```json
{
  "detail": "Error message describing what went wrong"
}
```

### Common HTTP Status Codes

- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request parameters
- `403 Forbidden`: Access denied
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error
- `503 Service Unavailable`: Service (e.g., Ollama) is unavailable

---

## Rate Limiting

Currently no rate limiting is implemented. For production, implement:
- Per-IP rate limits
- Per-API-key quotas
- Sliding window rate limiting

---

## Data Models

### RAGQuery
```typescript
{
  query: string           // 3-1000 characters
  max_context_docs?: number  // Default: 5
  similarity_threshold?: number  // 0-1, Default: 0.7
  include_sources?: boolean  // Default: true
}
```

### RAGResponse
```typescript
{
  answer: string
  context_documents: ContextDocument[]
  confidence_score: number  // 0-1
  processing_time_ms: number
}
```

### ContextDocument
```typescript
{
  document_id: string
  document_name: string
  chunk_content: string
  page_number?: number
  similarity_score: number  // 0-1
}
```

### RetentionRiskAnalysis
```typescript
{
  member_id: string
  risk_level: string  // LOW, MEDIUM, HIGH
  risk_score: number  // 0-100
  contributing_factors: string[]
  recommendations: string[]
  analysis_timestamp: datetime
}
```

---

## Best Practices

1. **Query Design**
   - Keep queries specific and well-formed
   - Avoid ambiguous or overly broad queries
   - Use natural language

2. **Document Upload**
   - Ensure PDFs are valid and readable
   - Organize documents by topic for better retrieval
   - Add descriptive filenames

3. **Risk Analysis**
   - Use realistic factor values (0-100)
   - Run analysis regularly to track trends
   - Act on recommendations promptly

4. **Performance**
   - Cache frequently asked questions
   - Batch member analyses when possible
   - Monitor API response times

---

## Examples

### Complete Workflow Example

```python
import requests
import time

BASE_URL = "http://localhost:8000"

# 1. Upload a document
print("Uploading document...")
with open("member_handbook.pdf", "rb") as f:
    response = requests.post(
        f"{BASE_URL}/api/v1/documents/ingest",
        files={"file": f}
    )
    doc_info = response.json()
    print(f"Document uploaded: {doc_info['document_id']}")

# 2. Query the knowledge base
print("\nQuerying knowledge base...")
query = {
    "query": "What are the membership benefits?",
    "max_context_docs": 5,
    "include_sources": True
}
response = requests.post(
    f"{BASE_URL}/api/v1/rag/query",
    json=query
)
result = response.json()
print(f"Answer: {result['answer']}")
print(f"Confidence: {result['confidence_score']:.2%}")

# 3. Analyze member retention
print("\nAnalyzing member retention risk...")
member_analysis = {
    "factors": {
        "inactivity": 60,
        "engagement_decline": 50,
        "complaint_history": 30,
        "payment_issues": 20,
        "support_tickets": 15
    }
}
response = requests.post(
    f"{BASE_URL}/api/v1/analytics/retention-risk/member_123",
    json=member_analysis
)
analysis = response.json()
print(f"Risk Level: {analysis['risk_level']}")
print(f"Risk Score: {analysis['risk_score']}")
print("Recommendations:")
for rec in analysis['recommendations']:
    print(f"  - {rec}")

# 4. Check API health
print("\nChecking API health...")
response = requests.get(f"{BASE_URL}/health")
health = response.json()
print(f"Status: {health['status']}")
print(f"Services: {health['services']}")
```

---

## Support & Troubleshooting

### Common Issues

1. **Ollama Connection Error**
   - Check Ollama is running: `ollama serve`
   - Verify URL in .env: `OLLAMA_BASE_URL=http://localhost:11434`

2. **PDF Upload Fails**
   - Ensure file is valid PDF
   - Check file size < 50MB (configurable)
   - Verify write permissions in `/data/pdfs`

3. **No Results from RAG Query**
   - Ensure documents are ingested
   - Lower similarity_threshold
   - Check for index issues

4. **Slow Response Times**
   - Check vector store size
   - Monitor system resources
   - Consider document chunking optimization

---

For more information, see [README.md](README.md)
