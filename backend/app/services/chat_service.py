from app.services.rag_service import get_qa_chain
from app.db import messages_col
from datetime import datetime


def process_message(conversation, user_message):
    conversation_id = str(conversation["_id"])
    mode = conversation["mode"]

    # ✅ Store user message
    messages_col.insert_one({
        "conversation_id": conversation_id,
        "role": "user",
        "content": user_message,
        "created_at": datetime.utcnow()
    })

    # print("MODE:", mode)

    # ✅ RAG MODE (use RetrievalQA)
    if mode == "rag":
        # print("inside rag chain in process_message")
        qa_chain = get_qa_chain(conversation_id)

        result = qa_chain.invoke({"query": user_message})

        answer = result["result"]

    else:
        # ✅ Open chat mode (no RAG)
        from app.services.llm_service import generate_response
        from langchain_core.messages import HumanMessage

        response = generate_response([
            HumanMessage(content=user_message)
        ])

        answer = response

    # ✅ Store assistant response
    messages_col.insert_one({
        "conversation_id": conversation_id,
        "role": "assistant",
        "content": answer,
        "created_at": datetime.utcnow()
    })

    return answer