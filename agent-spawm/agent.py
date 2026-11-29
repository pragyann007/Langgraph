import operator
from typing import Annotated, List, TypedDict
from langgraph.graph import END, START, StateGraph
from langgraph.types import Send

tasks = [
    {"id": "task_1", "name": "Task 1", "motive": "Motive 1"},
    {"id": "task_2", "name": "Task 2", "motive": "Motive 2"},
]


# 1. Main Graph State (uses operator.add to collect parallel outputs)
class AgentState(TypedDict):
    tasks: List[dict]
    isk: bool
    outputs: Annotated[List[dict], operator.add]


# 2. Worker State (each spawned agent receives a single task)
class WorkerState(TypedDict):
    task: dict


def return_tasks(state: AgentState):
    return {"tasks": tasks}


# 3. Conditional Edge: Returns a list of Send() objects to spawn nodes in parallel
def spawn_agents_router(state: AgentState):
    if state.get("isk"):
        return END
    return [Send("worker_agent", {"task": t}) for t in state["tasks"]]


# 4. Worker Node: Runs in parallel for every Send() dispatched
def worker_agent(state: WorkerState):
    task = state["task"]
    print(f"Spawning agent for {task['name']} with motive: {task['motive']}")
    return {"outputs": [{"id": task["id"], "status": "completed"}]}


graph = StateGraph(AgentState)

graph.add_node("rtask", return_tasks)
graph.add_node("worker_agent", worker_agent)

graph.add_edge(START, "rtask")
# Pass ["worker_agent", END] as the valid destinations for the router
graph.add_conditional_edges("rtask", spawn_agents_router, ["worker_agent", END])
graph.add_edge("worker_agent", END)

builder = graph.compile()

# 5. builder.invoke() requires an initial state dictionary
result = builder.invoke({"isk": False, "outputs": []})
print("\nFinal Combined Outputs:", result["outputs"])
