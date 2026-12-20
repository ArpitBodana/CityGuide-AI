from fastapi import APIRouter, HTTPException

from cityguideai.schemas.chat_schema import (
    ChatRequest,
    ChatResponse
)

from cityguideai.ai.agent import ask_cityguide


router = APIRouter(
    prefix="/api/chat",
    tags=["AI Chat"]
)


@router.post("/ask", response_model=ChatResponse)
def chat(request: ChatRequest):

    try:

        answer = ask_cityguide(

            city=request.city,

            question=request.question

        )

        return ChatResponse(

            city=request.city,

            question=request.question,

            answer=answer

        )

    except Exception as e:

        raise HTTPException(
            status_code=502,
            detail=str(e)
        )