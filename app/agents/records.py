from langchain_core.runnables import RunnableConfig
from langchain_core.tools import tool

from app.tools.records import get_fees, get_grades, get_schedule

from langchain_anthropic import ChatAnthropic
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

from app.config import settings

# ---------- tools ----------
# student_id comes from config, not from Claude
# so a student can never see another student's data

@tool
def get_my_grades(config: RunnableConfig) -> list[dict]:
    """Get the student's grades in all finished courses."""
    return get_grades(config["configurable"]["student_id"])

@tool
def get_my_schedule(config: RunnableConfig) -> list[dict]:
    """Get the lecture times, rooms and exam dates of the student's current courses."""
    return get_schedule(config["configurable"]["student_id"])

@tool
def get_my_fees(config: RunnableConfig) -> list[dict]:
    """Get the student's required, paid and remaining fees."""
    return get_fees(config["configurable"]["student_id"])


tools = [get_my_grades, get_my_schedule, get_my_fees]


# ---------- model ----------
PROMPT = """You are a student services assistant at a university.
Use the tools to answer questions about grades, schedule and fees.
Only use the data from the tools, never guess.
The tools always return the data of the logged-in student only.
If asked about any other student, do not call the tools, say you can't share it.
Reply in the same language as the student."""

llm = ChatAnthropic(
    model="claude-haiku-5-5",
    api_key=settings.anthropic_api_key,
).bind_tools(tools)

# ---------- graph ----------
def agent(state: MessagesState):
    messages = [("system", PROMPT)] + state["messages"]
    return {"messages": [llm.invoke(messages)]}

# START -> agent -> tools -> agent -> END
graph = StateGraph(MessagesState)
graph.add_node("agent", agent)
graph.add_node("tools", ToolNode(tools))
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")
records_agent = graph.compile()