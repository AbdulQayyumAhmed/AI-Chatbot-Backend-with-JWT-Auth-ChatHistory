from pydantic import BaseModel, Field

# Chat
class ChatRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=300)

class ChatResponse(BaseModel):
    reply: str

# User & Auth
class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str