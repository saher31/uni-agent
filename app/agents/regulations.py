from langchain_anthropic import ChatAnthropic
from langchain_core.tools import tool
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from app.config import settings
from app.rag.retriever import search
from app.agents.prompts import REGULATIONS_PROMPT

# ---------- tool ----------
@tool
def search_regulations(query: str) -> list[dict]:
    """Search the university regulations.
    Write the query in formal Arabic (فصحى), even if the student used dialect or English.
    Example: "لازم احضر كام؟" -> "نسبة الحضور المطلوبة لدخول الامتحان النهائي"
    """
    return search(query)


tools = [search_regulations]

# ---------- model ----------
llm = ChatAnthropic(
    model="claude-haiku-5-5",
    api_key=settings.anthropic_api_key,
).bind_tools(tools)

# ---------- graph ----------
def agent(state: MessagesState):
    messages =  [("system", REGULATIONS_PROMPT)] + state["messages"]
    return {"messages": [llm.invoke(messages)]}

# START -> agent -> tools -> agent -> END
graph = StateGraph(MessagesState)
graph.add_node("agent", agent)
graph.add_node("tools", ToolNode(tools))
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")
regulations_agent = graph.compile()

