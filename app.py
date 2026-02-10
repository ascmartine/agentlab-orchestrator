from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def root():
    return {
        "ok": True,
        "service": "agentlab-orchestrator",
        "env": os.getenv("ASPNETCORE_ENVIRONMENT", "Production")
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
