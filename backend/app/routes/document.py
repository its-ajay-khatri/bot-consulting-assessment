from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from app.services.rag_service import ingest_document
from io import BytesIO

from app.db import conversations_col
from pypdf import PdfReader
from bson import ObjectId
from datetime import datetime


router = APIRouter()

def extract_text(filename, content):
    reader = PdfReader(BytesIO(content))
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

@router.post("/")
async def upload_document(
    conversation_id: str = Form(...),  # keep if needed
    file: UploadFile = File(...)
):
    if not file.filename.endswith(".pdf"):
        raise HTTPException(400, "Only PDF supported")

    content = await file.read()

    text = extract_text(file.filename, content)

    if not text.strip():
        raise HTTPException(400, "Empty document")

    ingest_document(text, file.filename, conversation_id)

    # 💾 Step 2: Store metadata in MongoDB (AFTER success)
    result = conversations_col.update_one(
        {"_id": ObjectId(conversation_id)},
        {
            "$set": {"mode": "rag"},  # 🔥 auto enable RAG
            "$push": {
                "documents": {
                    "filename": file.filename,
                    "uploaded_at": datetime.utcnow()
                }
            }
        }
    )

    # print("🧾 Mongo update:", result.modified_count)

    return {
        "status": "uploaded",
        "file": file.filename
    }