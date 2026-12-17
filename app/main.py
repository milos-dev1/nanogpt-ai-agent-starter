"""FastAPI entry point and static browser interface."""
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from app.schemas import AgentRequest, AgentResponse
from app.services.agent import AgentService

BASE_DIR = Path(__file__).resolve().parent
app = FastAPI(title="NanoGPT AI Agent Starter", version="1.0.0")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")


@app.get("/")
async def home():
    return FileResponse(BASE_DIR / "static" / "index.html")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/agent", response_model=AgentResponse)
async def run_agent(request: AgentRequest):
    try:
        result = await AgentService().run(request.task)
        return result
    except Exception as exc:
        # Keep provider details out of the response body; inspect server logs while developing.
        raise HTTPException(status_code=502, detail=str(exc)) from exc
