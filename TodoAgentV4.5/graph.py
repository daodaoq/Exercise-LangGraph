from langgraph.graph import StateGraph
from langgraph.graph import END
from langgraph.prebuilt import ToolNode
# from langgraph.checkpoint.memory import MemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver

from state import AgentState
from tools import TOOLS
from llm import llm

llm = llm.bind_tools(TOOLS)
def chatbot(state: AgentState):

    response = llm.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }

tool_node = ToolNode(TOOLS)
def should_continue(state: AgentState):

    last_message = state["messages"][-1]

    if getattr(last_message, "tool_calls", None):
        return "tools"

    return END

graph = StateGraph(AgentState)

graph.add_node("chatbot", chatbot)
graph.add_node("tools", tool_node)

graph.set_entry_point("chatbot")

graph.add_conditional_edges(
    "chatbot",
    should_continue
)

graph.add_edge(
    "tools",
    "chatbot"
)

# app = graph.compile()
# memory =  MemorySaver()

# 改用 sqlite 存储记忆
memory = SqliteSaver.from_conn_string(
    "todo.db"
)

# 添加 LangGraph 的 Memory（Checkpoint）
# 数据库(Database)
#        ≠
# Checkpoint(Memory)
# 保存 messages state graph 执行位置
app = graph.compile(
    checkpointer=memory
)
