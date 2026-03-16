FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Install only production packages, skip evaluation ones
RUN pip install --no-cache-dir \
    fastapi \
    "uvicorn[standard]" \
    python-multipart \
    pydantic-settings \
    langchain \
    langchain-groq \
    langchain-community \
    langchain-core \
    langchain-text-splitters \
    langchain-huggingface \
    faiss-cpu \
    pymupdf \
    sentence-transformers

COPY . .

RUN mkdir -p data/uploads

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

We removed `ragas`, `datasets`, `rapidfuzz`, `pytest`, `httpx` from the production image — those are only needed for evaluation and testing, not for running the app.

Also create `requirements.prod.txt` inside `backend/`:
```
fastapi
uvicorn[standard]
python-multipart
pydantic-settings
langchain
langchain-groq
langchain-community
langchain-core
langchain-text-splitters
langchain-huggingface
faiss-cpu
pymupdf
sentence-transformers