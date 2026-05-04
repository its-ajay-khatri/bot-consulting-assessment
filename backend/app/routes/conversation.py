from fastapi import APIRouter, HTTPException
from app.db import conversations_col, messages_col, users_col
from app.schemas import ConversationCreate
from bson import ObjectId
from datetime import datetime

router = APIRouter()

@router.post("/")
def create_conversation(payload: ConversationCreate):
    data = payload.dict()

    user_id = data.get("user_id")

    # Validate if user exists or not
    user = users_col.find_one({"_id": ObjectId(user_id)})

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # Create conversation
    data["created_at"] = datetime.utcnow()

    result = conversations_col.insert_one(data)

    return {"conversation_id": str(result.inserted_id)}


# API to get conversations of an user
@router.get("/{user_id}")
def list_conversations(user_id: str):
    convs = list(conversations_col.find({"user_id": user_id}))

    for c in convs:
        c["_id"] = str(c["_id"])

    return convs

# get particular conversation
@router.get("/get-conversations/{conversation_id}")
def get_conversation(conversation_id: str):
    # Fetch conversation
    conversation = conversations_col.find({
        "_id": ObjectId(conversation_id)
    })

    if not conversation:
        raise HTTPException(404, "Conversation not found")

    # Fetch messages (sorted)
    messages = list(messages_col.find(
        {"conversation_id": conversation_id}
    ).sort("created_at", 1))

    # Convert ObjectIds to string
    conversation["_id"] = str(conversation["_id"])

    for msg in messages:
        msg["_id"] = str(msg["_id"])

    return {
        "conversation": conversation,
        "messages": messages
    }

# delete particular conversation
@router.delete("/{conversation_id}")
def delete_conversation(conversation_id: str):
    # Check if conversation exists
    conversation = conversations_col.find_one({
        "_id": ObjectId(conversation_id)
    })

    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")

    # Delete conversation
    conversations_col.delete_one({
        "_id": ObjectId(conversation_id)
    })

    # Delete all related messages
    messages_col.delete_many({
        "conversation_id": conversation_id
    })

    return {
        "message": "Conversation and its messages deleted successfully"
    }