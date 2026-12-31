import socket
from datetime import datetime, timezone
from fastapi import FastAPI

app = FastAPI(title="EC2 Test API")


@app.get("/")
def read_root():
  return {
      "status": "ok",
      "message": "FastAPI is running on EC2",
      "hostname": socket.gethostname(),
      "timestamp": datetime.now(timezone.utc).isoformat(),
  }


@app.get("/health")
def health_check():
  return {"healthy": True}


@app.get("/echo/{text}")
def echo(text: str, upper: bool = False):
  return {"echo": text.upper() if upper else text}