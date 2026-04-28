def test_send_message_open_mode(client):
    # Create conversation
    conv_res = client.post("/conversations", json={
        "user_id": "test_user",
        "mode": "open"
    })

    conversation_id = conv_res.json()["conversation_id"]

    # Send message
    response = client.post("/messages", json={
        "conversation_id": conversation_id,
        "message": "Hello"
    })

    assert response.status_code == 200

    data = response.json()
    assert "reply" in data