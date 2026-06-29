from typing import Annotated
from typing_extensions import TypedDict
from langchain_core.messages import BaseMessage
from langgraph.graph.message import add_messages

class AgentState(TypedDict):
    """
    整个 Graph 中共享的数据
    """

    messages: Annotated[
        list[BaseMessage],
        add_messages
    ]
