from langchain_openai import AzureChatOpenAI

llm=AzureChatOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://karti-mmssbw7d-swedencentral.cognitiveservices.azure.com",
    api_key="FDP7VibYOOlBSnuFLUMH9CzOIB0tRlFUdMnolwzUmGPeCv4nlj4dJQQJ99CCACfhMk5XJ3w3AAAAACOG9ICL",
    deployment_name="gpt-4o"
)
print(llm.invoke("What is Azure OpenAI").content)