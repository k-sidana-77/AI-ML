from langchain_openai import AzureChatOpenAI, AzureOpenAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_text_splitters import RecursiveCharacterTextSplitter

from dotenv import load_dotenv
import os

load_dotenv()

CHAT_DEVELOPMENT="gpt-4o"
EMBED_DEVELOPMENT="text-embedding-3-small"
API_VERSION="2024-12-01-preview"

llm=AzureChatOpenAI(
    azure_endpoint="https://kartiksidana6650-resource.cognitiveservices.azure.com",
    api_key="EwrsqWHAzShF0XGwOHm9MlObiLXUfpk1z42gczqMkXxCIGJG7H6tJQQJ99CCACHYHv6XJ3w3AAAAACOGyF5N",
    azure_deployment="gpt-4o",
    api_version="2024-12-01-preview",
    temperature=1
)
embeddings=AzureOpenAIEmbeddings(
    azure_endpoint="https://kartiksidana6650-resource.cognitiveservices.azure.com",
    api_key="EwrsqWHAzShF0XGwOHm9MlObiLXUfpk1z42gczqMkXxCIGJG7H6tJQQJ99CCACHYHv6XJ3w3AAAAACOGyF5N",
    azure_deployment="text-embedding-3-small",
    api_version="2024-12-01-preview"
)

loader=TextLoader("sample.txt",encoding="utf-8")
documents=loader.load()

text_splitter=RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks=text_splitter.split_documents(documents)

vectorstore=FAISS.from_documents(chunks,embeddings)
retriever=vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k":3}
)

prompt=ChatPromptTemplate.from_messages([
    (
    "system",
    "You are a helpful AI assistant."
    "Answer ONLY using the provided context."
    "If the answer is not in the context, say 'I don't know.' "
    ),
    (
    "human",
    "Context:\n{context}\n\nQuestion : {question}"
    )
])

rag_chain=(
    {"context": retriever, "question": RunnablePassthrough()}
    | prompt
    | llm
)

question="Where is banglore?"
response=rag_chain.invoke(question)

print("\nQUESTION:")
print(question)
print("\nANSWER:")
print(response.content)



 