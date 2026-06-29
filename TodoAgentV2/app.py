from langchain_core.messages import HumanMessage

from graph import app

history = []

while True:

    user = input("User：")

    if user.lower() == "exit":
        break

    history.append(
        HumanMessage(user)
    )

    result = app.invoke({
        "messages": history
    })

    history = result["messages"]

    print()

    print("AI：", history[-1].content)

    print()