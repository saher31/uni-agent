from pydantic import BaseModel

class ChatRequest(BaseModel):
    student_id: int
    message: str

class ChatResponse(BaseModel):
    reply: str