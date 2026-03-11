from fastapi import APIRouter, HTTPException
from app.schemas import ChatRequest, ChatResponse
from app.llm_service import get_ai_response

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    prompt = request.prompt.strip()

    if not prompt:
        raise HTTPException(status_code = 400, detail = "Prompt Cannot be empty")
    
    try:
        reply = await get_ai_response(prompt)
        return {"reply": reply}
    except RuntimeError as e:
        raise HTTPException(status_code = 500, detail = str(e))