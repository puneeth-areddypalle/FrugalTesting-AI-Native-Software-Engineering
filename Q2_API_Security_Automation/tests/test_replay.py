
import hashlib
import hmac
import json
import secrets
import time
import requests

BASE_URL = "http://127.0.0.1:8001"
SECRET = b"frugal-testing-local-secret"

def create_mac(body, timestamp, salt):
    message = body + timestamp.encode() + salt.encode()
    return hmac.new(SECRET, message, hashlib.sha512).hexdigest()

def main():
    created = requests.post(f"{BASE_URL}/transactions")
    assert created.status_code == 200

    transaction_id = created.headers["X-Transaction-ID"]
    challenge = created.headers["X-Challenge-Token"]

    body = json.dumps({
        "amount": 1500,
        "status": "approved",
        "challenge": challenge
    }, separators=(",", ":")).encode()

    timestamp = str(time.time_ns() // 1000)
    salt = secrets.token_hex(8)
    signature = create_mac(body, timestamp, salt)

    headers = {
        "Content-Type": "application/json",
        "X-Timestamp": timestamp,
        "X-Salt": salt,
        "X-Frugal-Mac": signature
    }

    first = requests.put(
        f"{BASE_URL}/transactions/{transaction_id}",
        data=body,
        headers=headers
    )

    print("First request:", first.status_code, first.text)
    assert first.status_code == 200

    replay = requests.put(
        f"{BASE_URL}/transactions/{transaction_id}",
        data=body,
        headers=headers
    )

    print("Replay request:", replay.status_code, replay.text)
    assert replay.status_code == 409

    print("PASS: Exact replay packet rejected")

if __name__ == "__main__":
    main()
