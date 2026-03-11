from fastapi import FastAPI
from app.routes import auth_routes, chat_routes
from app.database import Base, engine

# Initialize DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Chatbot Backend")

# Include routers
app.include_router(auth_routes.router)
app.include_router(chat_routes.router)

@app.get("/")
def root():
    return {"Message": "Welcome to AI Chatbot API. Use /chat to send prompt."}