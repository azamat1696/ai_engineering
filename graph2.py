from langgraph.graph import StateGraph, START, END


def add(state):
    print('add')
    return state + 1


def multiply(state):
    print('multiply')
    return state * 2


def should_continue(state):
    print('should_continue')
    return END if state > 10 else 'multiply'


# Start -> multiply -> add -> conditional decision
workflow = StateGraph(int)

workflow.add_node(multiply)
workflow.add_node(add)

workflow.add_edge('multiply', 'add')

workflow.add_conditional_edges('add', should_continue)

workflow.set_entry_point('multiply')

app = workflow.compile()

print(app.invoke(1))
