from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI()
security = HTTPBearer()
USERS = {
    "alice": {"id":"user-alice","password":"pass-alice","role":"participant"},
    "bob":   {"id":"user-bob",  "password":"pass-bob",  "role":"participant"},
    "admin": {"id":"user-admin","password":"pass-admin","role":"admin"},
}
TOKENS = {}
MESSAGES = {}

class Message(BaseModel):
    body: str

def get_current_user(creds: HTTPAuthorizationCredentials = Depends(security)):
    uid = TOKENS.get(creds.credentials)
    if not uid: raise HTTPException(status_code=401, detail="Invalid token")
    for u in USERS.values():
        if u["id"] == uid: return u
    raise HTTPException(status_code=401)

@app.post("/auth/login")
def login(username: str, password: str):
    u = USERS.get(username)
    if not u or u["password"] != password: raise HTTPException(status_code=401)
    token = str(uuid.uuid4()); TOKENS[token] = u["id"]
    return {"token": token}

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/messages", status_code=201)
def post_message(msg: Message, user=Depends(get_current_user)):
    # BUG: no rate limiting applied
    mid = str(uuid.uuid4())
    MESSAGES[mid] = {"id": mid, "body": msg.body, "owner_id": user["id"]}
    return MESSAGES[mid]

@app.get("/messages")
def list_messages(user=Depends(get_current_user)):
    return [m for m in MESSAGES.values() if m["owner_id"] == user["id"]]
