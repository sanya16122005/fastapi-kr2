from fastapi import FastAPI, Response, Cookie
from pydantic import BaseModel
from itsdangerous import TimestampSigner, BadSignature
from typing import Optional
import uuid, time

app = FastAPI()
SECRET_KEY = "super-secret-key"
signer = TimestampSigner(SECRET_KEY)

FAKE_USERS = {
    "user123": {"password": "password123", "name": "Alice"}
}

class LoginData(BaseModel):
    username: str
    password: str

def make_token(user_id: str) -> str:
    raw = f"{user_id}.{int(time.time())}"
    return signer.sign(raw).decode()

def verify_token(token: str):
    try:
        unsigned = signer.unsign(token).decode()
        parts = unsigned.split(".")
        user_id = parts[0]
        timestamp = int(parts[1])
        return user_id, timestamp
    except (BadSignature, Exception):
        return None

@app.post("/login")
def login(data: LoginData, response: Response):
    user = FAKE_USERS.get(data.username)
    if not user or user["password"] != data.password:
        response.status_code = 401
        return {"message": "Invalid credentials"}
    user_id = str(uuid.uuid4())
    token = make_token(user_id)
    response.set_cookie("session_token", token, httponly=True, max_age=300)
    return {"message": "Logged in"}

@app.get("/profile")
def profile(response: Response, session_token: Optional[str] = Cookie(default=None)):
    if not session_token:
        response.status_code = 401
        return {"message": "Unauthorized"}
    result = verify_token(session_token)
    if not result:
        response.status_code = 401
        return {"message": "Invalid session"}
    user_id, timestamp = result
    elapsed = time.time() - timestamp
    if elapsed >= 300:
        response.status_code = 401
        return {"message": "Session expired"}
    if elapsed >= 180:
        new_token = make_token(user_id)
        response.set_cookie("session_token", new_token, httponly=True, max_age=300)
    return {"user_id": user_id, "message": "Profile data"}
