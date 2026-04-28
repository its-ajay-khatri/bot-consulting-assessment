from datetime import datetime

def user_model(username, hashed_password):
    return {
        "username": username,
        "hashed_password": hashed_password,
        "created_at": datetime.utcnow()
    }


def conversation_model(user_id, title, mode):
    return {
        "user_id": user_id,
        "title": title,
        "mode": mode,  # open / rag
        "created_at": datetime.utcnow()
    }


def message_model(conversation_id, role, content):
    return {
        "conversation_id": conversation_id,
        "role": role,
        "content": content,
        "created_at": datetime.utcnow()
    }