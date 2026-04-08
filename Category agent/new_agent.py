import os

from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")

deployment = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")

api_version = os.getenv("AZURE_OPENAI_API_VERSION")

# Recommended way (use environment variable)

subscription_key = os.getenv("AZURE_OPENAI_KEY")

# OR (not recommended for security)

# subscription_key = "YOUR_API_KEY_HERE"

client = AzureOpenAI(

    api_version=api_version,

    azure_endpoint=endpoint,

    api_key=subscription_key,

)

response = client.chat.completions.create(

    model=deployment,

    messages=[

        {

            "role": "system",

            "content": (

                "You are a helpful banking assistant. "

                "When answering questions, think step by step and explain your reasoning "

                "before giving the final answer."

            ),

        },

        {

            "role": "user",

            "content": (

                "I am planning to open a new bank acount. "

                "Explain step-by-step how I should i do it and "

                "then tell about what is credit and debit card and how to use it."

            ),

        }

    ],

    max_completion_tokens=1000,

    temperature=1.0,

)

print(response.choices[0].message.content)
 