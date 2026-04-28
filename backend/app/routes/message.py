from fastapi import APIRouter
from app.db import messages_col, conversations_col
from app.services.chat_service import process_message
from datetime import datetime
from bson import ObjectId

router = APIRouter()

@router.post("/")
def send_message(payload: dict):
    conversation_id = payload["conversation_id"]
    user_message = payload["message"]

    conversation = conversations_col.find_one({
        "_id": ObjectId(conversation_id)
    })

    if not conversation:
        return {"error": "Conversation not found"}

    # # store user message
    # messages_col.insert_one({
    #     "conversation_id": conversation_id,
    #     "role": "user",
    #     "content": user_message,
    #     "created_at": datetime.utcnow()
    # })

    # LLM response
    reply = process_message(conversation, user_message)

    # messages_col.insert_one({
    #     "conversation_id": conversation_id,
    #     "role": "assistant",
    #     "content": reply,
    #     "created_at": datetime.utcnow()
    # })

    return {"reply": reply}