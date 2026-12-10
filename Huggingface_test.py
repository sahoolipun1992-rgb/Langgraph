from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()

Model = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0.7
)

Result = Model.invoke("Capital of India")

print(Result.content)