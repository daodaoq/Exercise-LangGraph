from langchain_core.messages import HumanMessage

from graph import app

# history = []

# memory 配置
# 按照 thread_id 来保存 memory
config = {
    "configurable": {
        "thread_id": "user-001"
    }
}

while True:

    user = input("User：")

    if user.lower() == "exit":
        break

    # history.append(
    #     HumanMessage(user)
    # )

    # result = app.invoke({
    #     "messages": history
    # })

    # result = app.invoke(
    #     {
    #         "messages": [
    #             HumanMessage(content=user)
    #         ]
    #     },
    #     config=config
    # )

    # 流式输出
    for event in app.stream(
        {
            "messages": [
                HumanMessage(user)
            ]
        },
        config=config,
        stream_mode="updates"
    ):
        for node_name, node_output in event.items():
            print("=" * 50)
            print(f"当前执行节点: {node_name}")
            print(node_output)

    # history = result["messages"]

    # print()

    # print("AI：", history[-1].content)

    # 获取最后一条消息
    # last_message = result["messages"][-1]

    # print(f"\nAI: {last_message.content}")
    
    # print()