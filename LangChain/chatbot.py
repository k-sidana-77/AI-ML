import os
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_openai import AzureChatOpenAI


llm=AzureChatOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://karti-mmssbw7d-swedencentral.cognitiveservices.azure.com",
    api_key="FDP7VibYOOlBSnuFLUMH9CzOIB0tRlFUdMnolwzUmGPeCv4nlj4dJQQJ99CCACfhMk5XJ3w3AAAAACOG9ICL",
    deployment_name="gpt-4o"

)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("placeholder", "{history}"),
    ("human", "{input}")
])

chain = prompt | llm

store = {}

def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = InMemoryChatMessageHistory()
    return store[session_id]

chatbot = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key="input",
    history_messages_key="history"
)

response = chatbot.invoke({"input" : "What is nano technology?"},
                          config={"configurable" : {"session_id" : "user1"}})
print(response.content)

 