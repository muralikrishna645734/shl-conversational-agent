from fastapi import FastAPI

from app.schemas import ChatRequest, ChatResponse
from app.agent.orchestrator import handle_chat

app = FastAPI(title="SHL Conversational Recommender")


@app.get("/")
def root():
    return {
        "message": "SHL Conversational Recommendation API",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return handle_chat([message.model_dump() for message in request.messages])