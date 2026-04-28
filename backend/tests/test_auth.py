def test_signup_and_login(client):
    # Signup
    response = client.post("/auth/signup", json={
        "username": "test_user",
        "password": "123456"
    })
    assert response.status_code == 200

    # Login
    response = client.post("/auth/login", json={
        "username": "test_user",
        "password": "123456"
    })

    assert response.status_code == 200
    data = response.json()

    assert "user_id" in data