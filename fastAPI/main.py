from fastapi import FastAPI
from pydantic import BaseModel
from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

AZURE_API_KEY=os.getenv("AZURE_OPENAPI_KEY")
AZURE_ENDPPOINT=os.getenv("AZURE_OPENAPI_ENDPOINT")

client=AzureOpenAI(
    api_key=AZURE_API_KEY,
    api_version="2024-12-01-preview",
    azure_endpoint=AZURE_ENDPPOINT
)

app=FastAPI(title="Azure OpenAPI Demo")

class PromptRequest(BaseModel):
    prompt:str

DEPLOYMENT_NAME="gpt-4o"

@app.post("/generate")
def generate_text(request: PromptRequest):
    response=client.responses.create(
        model = DEPLOYMENT_NAME,
        input=request.prompt
    )
    return{
        "prompt":request.prompt,
        "response":response.output[0].content[0].text
    }
      
 