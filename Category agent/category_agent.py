import os
import json
from dotenv import load_dotenv
from openai import AzureOpenAI
 
# Load environment variables
load_dotenv()
 
# Azure OpenAI client
client = AzureOpenAI(
    api_key= "6TL1vJweII9270akTIWu6Shjhyeqm9dG31kOCCvw5ZFlAMOdVLavJQQJ99CCACfhMk5XJ3w3AAAAACOG98iw",
    azure_endpoint="https://anubh-mmssfkig-swedencentral.cognitiveservices.azure.com",
    api_version="2025-01-01-preview"
)
 
deployment_name = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")
 
 
def analyze_text(text):
    prompt = f"""
You are an AI text analysis agent.
 
Analyze the given text and return output strictly in JSON format:
 
{{
    "category": "Support / Sales / Complaint / Feedback / General",
    "sentiment": "Positive / Neutral / Negative",
    "intent": "User's main intent in one short sentence"
}}
 
Text:
{text}
 
Return only JSON.
"""
 
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        response_format={"type": "json_object"}
    )
 
    result = response.choices[0].message.content.strip()
 
    try:
        return json.loads(result)
    except:
        return {
            "error": "Invalid JSON returned",
            "raw_output": result
        }
 
 
# Main function
if __name__ == "__main__":
    user_input = input("Enter text: ")
    analysis = analyze_text(user_input)
 
    print("\nAnalysis Result:")
    print(json.dumps(analysis, indent=4))
 
 
# Example test cases:
# I am unable to login to my account. It keeps showing an error. Can you help me fix this?
# I am interested in your premium plan. Can you share pricing and features?
# Your service is very slow and I am not happy with the response time.
# The app is very easy to use and I really like the new design. Great work!
# What are your business hours?
# I like your product but the delivery was delayed and support didn’t respond quickly.
# This looks amazing! I want to upgrade my subscription. How do I proceed?
# The features are okay, but there is room for improvement.
 
 
 