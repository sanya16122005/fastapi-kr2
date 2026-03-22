from fastapi import FastAPI, Response, Cookie
from pydantic import BaseModel
from typing import Optional
import uuid

app = FastAPI()

FAKE_USERS = {
    "user123": {"password": "password123", "name": "Alice", "email": "alice@example.com"}
}

sessions = {}

class LoginData(BaseModel):
    username: str
    password: str

@app.post("/login")
def login(data: LoginData, response: Response):
    user = FAKE_USERS.get(data.username)
    if not user or user["password"] != data.password:
        response.status_code = 401
        return {"message": "Invalid credentials"}
    token = str(uuid.uuid4())
    sessions[token] = data.username
    response.set_cookie(key="session_token", value=token, httponly=True)
    return {"message": "Logged in successfully"}

@app.get("/user")
def get_user(response: Response, session_token: Optional[str] = Cookie(default=None)):
    if not session_token or session_token not in sessions:
        response.status_code = 401
        return {"message": "Unauthorized"}
    username = sessions[session_token]
    user = FAKE_USERS[username]
    return {"name": user["name"], "email": user["email"], "username": username}
