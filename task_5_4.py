from fastapi import FastAPI, Request, HTTPException

app = FastAPI()

@app.get("/headers")
def get_headers(request: Request):
    user_agent = request.headers.get("user-agent")
    accept_language = request.headers.get("accept-language")
    if not user_agent:
        raise HTTPException(status_code=400, detail="Missing User-Agent header")
    if not accept_language:
        raise HTTPException(status_code=400, detail="Missing Accept-Language header")
    return {
        "User-Agent": user_agent,
        "Accept-Language": accept_language
    }
