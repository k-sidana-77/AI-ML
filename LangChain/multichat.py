from langchain_openai import AzureChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory
 
 
# ----------------------------
# 1. Azure OpenAI LLM
# ----------------------------
llm=AzureChatOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://karti-mmssbw7d-swedencentral.cognitiveservices.azure.com",
    api_key="FDP7VibYOOlBSnuFLUMH9CzOIB0tRlFUdMnolwzUmGPeCv4nlj4dJQQJ99CCACfhMk5XJ3w3AAAAACOG9ICL",
    deployment_name="gpt-4o"

)
 
 
# ----------------------------
# 2. Prompt Template
# ----------------------------
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}")
])
 
 
# LangChain Expression Language (LCEL)
chain = prompt | llm
 
 
# ----------------------------
# 3. In-Memory Store for Multiple Users
# ----------------------------
store = {}
 
 
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]
 
 
# ----------------------------
# 4. Chatbot with Memory
# ----------------------------
chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
)
 
 
# ----------------------------
# 5. Multi-User Chat Loop
# ----------------------------
print("\n=== LangChain Multi-User Chatbot ===")
print("Type 'exit' to quit\n")
 
while True:
    session_id = input("Enter user id: ").strip()
    if session_id.lower() == "exit":
        break
 
    user_input = input(f"{session_id}: ").strip()
    if user_input.lower() == "exit":
        break
 
    response = chatbot.invoke(
        {"input": user_input},
        config={"configurable": {"session_id": session_id}}
    )
 
    print(f"Bot ({session_id}): {response.content}\n")