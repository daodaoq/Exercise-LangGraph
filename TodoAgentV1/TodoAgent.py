import os
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage
from langgraph.graph.message import add_messages
from langchain_deepseek import ChatDeepSeek
from langchain.tools import tool
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import ToolNode
from dotenv import load_dotenv

load_dotenv()

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

llm = ChatDeepSeek(
    model="deepseek-chat",
    base_url="https://api.deepseek.com",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    temperature=0,
)

todo_list = []

@tool
def add_task(task: str):
    """添加带办任务"""
    todo_list.append(task)
    return f"已添加：{task}"

@tool
def list_task():
    """"查看所有待办"""
    
    if not todo_list:
        return "暂无任务"
    
    result = ""

    for i, task in enumerate(todo_list):
        result += f"{i + 1}. {task}\n"

    return result

@tool
def delete_task(index: int):
    """删除任务"""

    if index < 1 or index > len(todo_list):
        return "编号不存在"
    
    task = todo_list.pop(index - 1)

    return f"已删除：{task}"

tools = [
    add_task,
    list_task,
    delete_task
]

llm = llm.bind_tools(tools)


def chatbot(state: AgentState):

    response = llm.invoke(
        state["messages"]
    )

    return {
        "messages": [response]
    }

tool_node = ToolNode(tools)

def should_continue(state: AgentState):
    
    last_message = state["messages"][-1]

    if hasattr(last_message, "tool_calls") and last_message.tool_calls:
        return "tools"

    return END

graph = StateGraph(AgentState)

graph.add_node("chatbot", chatbot)
graph.add_node("tools", tool_node)
graph.set_entry_point("chatbot")
graph.add_conditional_edges("chatbot", should_continue)
graph.add_edge("tools", "chatbot")

app = graph.compile()

history = []

while True:
    user = input("User: ")

    history.append(HumanMessage(user))

    result = app.invoke({"messages": history})

    history = result["messages"]

    print("AI: ", history[-1].content)
