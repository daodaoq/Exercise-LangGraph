from langchain.tools import tool
# from todo_service import todo_service
import todo_service

# todo_list = []


@tool
def add_task(task: str):
    """添加待办事项"""

    # todo_list.append(task)

    todo_service.add(task)
    return f"添加成功：{task}"


@tool
def list_task():
    """查看待办事项"""

    tasks = todo_service.list_all()

    # if not todo_list:
    #     return "暂无任务"

    # return "\n".join(
    #     f"{i + 1}. {task}"
    #     for i, task in enumerate(todo_list)
    # )

    if not tasks:
        return "暂无任务"
    
    result = []

    for id, task in tasks:
        result.append(
            f"{id}. {task}"
        )

    return "\n".join(result)


@tool
def delete_task(index: int):
    """删除待办"""

    # if index < 1 or index > len(todo_list):
    #     return "编号不存在"

    # task = todo_list.pop(index - 1)

    todo_service.delete(index)  

    # return f"删除成功：{task}"
    return "删除成功"


TOOLS = [
    add_task,
    list_task,
    delete_task
]