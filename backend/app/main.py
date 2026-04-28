from fastapi import FastAPI
from app.routes import conversation, message, document
from app.routes import auth

app = FastAPI()

app.include_router(conversation.router, prefix="/conversations")
app.include_router(message.router, prefix="/messages")
app.include_router(document.router, prefix="/documents")
app.include_router(auth.router, prefix="/auth", tags=["Auth"])

@app.get("/")
def root():
    return {"status": "running"}