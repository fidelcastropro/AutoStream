from langgraph.graph import StateGraph
from src.agent import agent_node
from src.state import AgentState

graph = StateGraph(AgentState)

graph.add_node("agent", agent_node)
graph.set_entry_point("agent")

app = graph.compile()