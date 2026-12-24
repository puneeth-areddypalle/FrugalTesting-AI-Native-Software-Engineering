
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
import asyncio
import json
import random
from pathlib import Path

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

BASE_DIR = Path(__file__).resolve().parent
fib = [1, 1, 2, 3, 5, 8, 13]

@app.get("/")
async def home():
    return FileResponse(BASE_DIR / "index.html")

@app.get("/canvas.js")
async def script():
    return FileResponse(BASE_DIR / "canvas.js")

@app.websocket("/ws")
async def stream(websocket: WebSocket):
    await websocket.accept()
    step = 0
    try:
        while True:
            delay = min(1000 * fib[step % len(fib)], 8000)
            await asyncio.sleep(delay / 1000)
            corrupted = step == 6
            payload = {
                "step": step,
                "balance": "1e+7" if corrupted else round(1000 + random.random() * 100, 2),
                "corrupted": corrupted,
                "color": "#16a34a"
            }
            await websocket.send_text(json.dumps(payload))
            step += 1
    except WebSocketDisconnect:
        pass
