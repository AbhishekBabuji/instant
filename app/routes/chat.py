from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.ollama import ollama_service

router = APIRouter()


class ChatRequest(BaseModel):
    prompt: str
    model: str | None = None


class ChatResponse(BaseModel):
    response: str
    model: str


@router.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        reply = await ollama_service.chat(prompt=request.prompt, model=request.model)
        return ChatResponse(response=reply, model=request.model or "default")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/models")
async def list_models():
    try:
        models = await ollama_service.list_models()
        return {"models": models}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
