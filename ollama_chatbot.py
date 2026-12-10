
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:1.5b",
    temperature=0.7
)

print("===== My Local AI Chatbot =====")
print("Type 'exit' to stop")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("AI: Goodbye!")
        break

    response = llm.invoke(question)

    print("\nAI:", response.content)