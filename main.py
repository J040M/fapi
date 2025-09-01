from fastapi import FastAPI
import time

app = FastAPI(title="My FastAPI App")

@app.get("/")
def read_root():
    return {"hello": "world"}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/ping")
def ping():
    return {"ping": "pong"}

@app.get("/time")
def get_time():
    return {"epoch": int(time.time())}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "query": q}
