from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="AI Support Bot",
    version="1.0.0",
    description="AI Customer Support RAG System"
)

app.include_router(router)


@app.get("/")
async def root():
    return {"message": "AI Support Bot is running 🚀"}