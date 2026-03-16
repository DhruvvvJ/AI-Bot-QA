import uuid
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from app.services.rag_service import ingest_document, query_document

router = APIRouter()

UPLOAD_DIR = Path("data/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

class QueryRequest(BaseModel):
    question: str
    session_id: str

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.endwith(".pdf"):
        raise HTTPException(status_code=400, detail="only PDF files are supported.")

    session_id = str(uuid.uuid4())
    file_path = UPLOAD_DIR/f"{session_id}.pdf"

    with open(file_path, "wb")as f:
        content = await file.read()
        f.write(content)

    result = await ingest_document(str(file_path), session_id)
    return result

@router.post("/query")
async def query(body: QueryRequest):
    if not body.question.strip():
        raise HTTPException(status_code=400, detail="question cannot be empty.")

    try:
        result = await query_document(body.session_id, body.question)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    return result
