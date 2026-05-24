def test_health(client):
    assert client.get("/health").status_code == 200

def test_participant_can_post_message(client, alice_token):
    r = client.post("/messages", json={"body": "hello"}, headers={"Authorization": f"Bearer {alice_token}"})
    assert r.status_code == 201

def test_participant_can_list_messages(client, alice_token):
    client.post("/messages", json={"body": "msg1"}, headers={"Authorization": f"Bearer {alice_token}"})
    r = client.get("/messages", headers={"Authorization": f"Bearer {alice_token}"})
    assert r.status_code == 200 and isinstance(r.json(), list)

def test_unauthenticated_rejected(client):
    r = client.post("/messages", json={"body": "x"})
    assert r.status_code in (401, 403)
