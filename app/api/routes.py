from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health():
    return {
        "status": "ok"
    }


@router.post("/chat")
async def chat(data: dict):
    return {
        "question": data.get("message", ""),
        "answer": "This is a demo response."
    }