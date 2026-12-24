
from fastapi import FastAPI, Request, Response
from fastapi.responses import JSONResponse
import hashlib
import hmac
import json
import secrets
import time
import uuid

app = FastAPI()

SECRET = b"frugal-testing-local-secret"
transactions = {}
used_signatures = set()

@app.post("/transactions")
async def create_transaction(response: Response):
    transaction_id = str(uuid.uuid4())
    challenge = secrets.token_hex(16)
    transactions[transaction_id] = {
        "challenge": challenge,
        "created": time.time(),
        "updated": False
    }
    response.headers["X-Transaction-ID"] = transaction_id
    response.headers["X-Challenge-Token"] = challenge
    return {"status": "created", "transaction_id": transaction_id}

@app.put("/transactions/{transaction_id}")
async def update_transaction(transaction_id: str, request: Request):
    body = await request.body()
    timestamp = request.headers.get("X-Timestamp", "")
    salt = request.headers.get("X-Salt", "")
    signature = request.headers.get("X-Frugal-Mac", "")

    if transaction_id not in transactions:
        return JSONResponse({"error": "transaction not found"}, status_code=404)

    message = body + timestamp.encode() + salt.encode()
    expected = hmac.new(SECRET, message, hashlib.sha512).hexdigest()

    if not hmac.compare_digest(signature, expected):
        return JSONResponse({"error": "invalid signature"}, status_code=401)

    replay_key = f"{transaction_id}:{timestamp}:{salt}:{signature}"

    if replay_key in used_signatures:
        return JSONResponse({"error": "replay detected"}, status_code=409)

    used_signatures.add(replay_key)
    transactions[transaction_id]["updated"] = True

    return {"status": "updated", "transaction_id": transaction_id}
