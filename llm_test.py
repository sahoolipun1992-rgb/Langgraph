from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_ollama import ChatOllama

# define state
class LLM_State(TypedDict):
    question: str
    answer: str

# define LLM
Model = ChatOllama(
    model="qwen2.5:1.5b"
)

# define methods
def User_Input(state: LLM_State) -> LLM_State:
    question = state['question']
    answer = Model.invoke(question).content
    state['answer'] = answer
    return (state)
    

# define graph
graph = StateGraph(LLM_State)

# add node to graph
graph.add_node('user_que', User_Input)

# add edge to graph
graph.add_edge(START, 'user_que')
graph.add_edge('user_que', END)

# compile graph
final_state = graph.compile()

# execute graph
result = final_state.invoke ({'question': 'Capital of India'})

print(result)

