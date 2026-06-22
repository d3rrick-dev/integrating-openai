from pydantic import BaseModel, Field, field_validator

class GenerationRequest(BaseModel):
    text: str = Field(..., description="The input text to be processed by OpenAI")

    @field_validator('text')
    def validate_text_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Input text cannot be empty or consist solely of whitespace.")
        return v.strip()

class GenerationResponse(BaseModel):
    success: bool
    data: str
    error: str | None = None