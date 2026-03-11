from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas import ChatRequest, ChatResponse
from app.llm_service import get_ai_response
from app.auth import get_current_user
from app.database import SessionLocal
from app.models import ChatMessage

router = APIRouter()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Chat endpoint: JWT protected
@router.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest, current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    prompt = request.prompt.strip()
    if not prompt:
        raise HTTPException(status_code=400, detail="Prompt cannot be empty")
    try:
        reply = await get_ai_response(prompt)
        chat = ChatMessage(user_id=current_user.id, prompt=prompt, response=reply)
        db.add(chat)
        db.commit()
        db.refresh(chat)
        return {"reply": reply}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Chat history: JWT protected
@router.get("/history")
def chat_history(current_user=Depends(get_current_user), db: Session = Depends(get_db)):
    chats = db.query(ChatMessage).filter(ChatMessage.user_id == current_user.id).order_by(ChatMessage.created_at.desc()).all()
    return [{"prompt": c.prompt, "response": c.response} for c in chats]