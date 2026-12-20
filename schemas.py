from pydantic import BaseModel, Field


class ChatResponse(BaseModel):
    answer: str = Field(description="The main answer to the user question")
    summary: str = Field(description="A short summary of the answer")
    confidence: float = Field(description="Confidence score between 0 and 1")
    category: str = Field(description="The category of the question")
    keywords: list[str] = Field(description="Important keywords from the answer")
