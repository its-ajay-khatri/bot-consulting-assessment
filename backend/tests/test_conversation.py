def test_create_and_get_conversation(client):
    # Create conversation
    response = client.post("/conversations", json={
        "user_id": "test_user",
        "mode": "open"
    })

    assert response.status_code == 200
    conversation_id = response.json()["conversation_id"]

    # Fetch conversation list
    response = client.get(f"/conversations/test_user")
    assert response.status_code == 200

    conversations = response.json()
    assert any(c["_id"] == conversation_id for c in conversations)