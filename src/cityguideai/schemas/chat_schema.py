from pydantic import BaseModel, Field


class ChatRequest(BaseModel):

    city: str = Field(
        min_length=2,
        max_length=100
    )

    question: str = Field(
        min_length=3,
        max_length=2000
    )


class ChatResponse(BaseModel):

    city: str

    question: str

    answer: str