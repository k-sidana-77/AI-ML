import os
from openai import AzureOpenAI

client = AzureOpenAI(
    api_version="2024-12-01-preview",
    azure_endpoint="https://kartiksidana6650-resource.cognitiveservices.azure.com/",
    api_key="EwrsqWHAzShF0XGwOHm9MlObiLXUfpk1z42gczqMkXxCIGJG7H6tJQQJ99CCACHYHv6XJ3w3AAAAACOGyF5N",

)
text = "PARIS IS CAPITAL OF FRANCE"
 
response =client.embeddings.create(
    model = "text-embedding-3-small",
    input = text
)
embedding_vector = response.data[0].embedding
 
print("vector len:", len(embedding_vector))
print("firt 10 values:", embedding_vector[:10])
 