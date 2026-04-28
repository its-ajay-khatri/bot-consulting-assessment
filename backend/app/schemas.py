from pydantic import BaseModel
from typing import Optional, List

class MessageCreate(BaseModel):
    conversation_id: str
    role: str  # user / assistant
    content: str

class ConversationCreate(BaseModel):
    user_id: str
    title: Optional[str] = "New Chat"
    mode: str  # open | rag

class DocumentUpload(BaseModel):
    conversation_id: str
    text: str