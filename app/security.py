import os, time
from fastapi import Header, HTTPException

API_KEYS = os.getenv("API_KEYS","").split(",")
RATE_LIMIT = 10
WINDOW = 60
usage = {}

def verify_api_key(x_api_key: str = Header(...)):
    if x_api_key not in API_KEYS:
        raise HTTPException(401, "Invalid API key")
    return x_api_key

def rate_limiter(api_key: str = Header(...)):
    now = time.time()
    window = usage.setdefault(api_key, [])
    window[:] = [t for t in window if now - t < WINDOW]
    if len(window) >= RATE_LIMIT:
        raise HTTPException(429, "Rate limit exceeded")
    window.append(now)