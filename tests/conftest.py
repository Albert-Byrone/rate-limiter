import pytest
from fastapi.testclient import TestClient
from app.main import app, TOKENS, MESSAGES

@pytest.fixture(autouse=True)
def reset_state():
    TOKENS.clear(); MESSAGES.clear(); yield
    TOKENS.clear(); MESSAGES.clear()

@pytest.fixture
def client(): return TestClient(app)

def login(client, username, password):
    return client.post(f"/auth/login?username={username}&password={password}").json()["token"]

@pytest.fixture
def alice_token(client): return login(client, "alice", "pass-alice")
@pytest.fixture
def bob_token(client):   return login(client, "bob", "pass-bob")
@pytest.fixture
def admin_token(client): return login(client, "admin", "pass-admin")
