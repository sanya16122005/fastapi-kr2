from fastapi import FastAPI, Response, Header, HTTPException
from typing import Annotated
from datetime import datetime

app = FastAPI()

@app.get("/headers")
def get_headers(
    user_agent: Annotated[str | None, Header()] = None,
    accept_language: Annotated[str | None, Header()] = None
):
    if not user_agent or not accept_language:
        raise HTTPException(status_code=400, detail="Missing required headers")
    return {
        "User-Agent": user_agent,
        "Accept-Language": accept_language
    }

@app.get("/info")
def get_info(
    response: Response,
    user_agent: Annotated[str | None, Header()] = None,
    accept_language: Annotated[str | None, Header()] = None
):
    if not user_agent or not accept_language:
        raise HTTPException(status_code=400, detail="Missing required headers")
    response.headers["X-Server-Time"] = datetime.now().isoformat(timespec="seconds")
    return {
        "message": "Добро пожаловать! Ваши заголовки успешно обработаны.",
        "headers": {
            "User-Agent": user_agent,
            "Accept-Language": accept_language
        }
    }
