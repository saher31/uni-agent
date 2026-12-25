from fastapi import APIRouter

from app.agents.records import records_agent
from app.api.schemas import ChatRequest, ChatResponse

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest) -> ChatResponse:
    config = {"configurable":  {"student_id": request.student_id}}
    result = records_agent.invoke(
        {"messages": [("user", request.message)]},
        config=config,
    )
    return ChatResponse(reply=result["messages"][-1].text)