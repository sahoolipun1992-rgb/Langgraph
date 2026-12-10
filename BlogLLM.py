from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

# define state
class BlogLLM(TypedDict):
    Topic: str
    outline: str
    Blog: str

# Define LLM
llm = ChatOllama(
    model="qwen2.5:1.5b"
)


# Define Methods
def topicOutlined(state:BlogLLM) -> BlogLLM:
    input = state['Topic']
    prompt = f"outline the given topic {input}"
    response = llm.invoke(prompt)
    state['outline'] = response.content
    return(state)


def Blogprepare(state:BlogLLM) -> BlogLLM:
    input = state['outline']
    prompt = f"write a blog on this given outlined {input}"
    response = llm.invoke(prompt)
    state['Blog'] = response.content
    return(state)

# Define Graph
graph = StateGraph(BlogLLM)

# Define Node
graph.add_node('outline', topicOutlined)
graph.add_node('Blog', Blogprepare) 

# Define edges
graph.add_edge(START, 'outline')
graph.add_edge('outline', 'Blog')
graph.add_edge('Blog', END)


compiled_graph = graph.compile()

result = compiled_graph.invoke({'Topic': 'cyclone'})
print (result)
