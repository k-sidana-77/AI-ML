import os
import re
import sqlite3
from dotenv import load_dotenv
from openai import AzureOpenAI
 
# Load environment variables
load_dotenv()
 
# Azure OpenAI Client
client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_version=os.getenv("AZURE_OPENAI_API_VERSION")
)
 
deployment_name = os.getenv("AZURE_OPENAI_CHAT_DEPLOYMENT")
 
SCHEMA = """
Tables:
 
customers(customer_id, name, city, age)
orders(order_id, customer_id, amount)
"""
 
def clean_sql_output(sql_query):
    sql_query = re.sub(r"```sql", "", sql_query)
    sql_query = re.sub(r"```", "", sql_query)
    return sql_query.strip()
 
# Generate SQL from natural language
def generate_sql(question):
    prompt = f"""
You are an expert MySQL query generator.
convert the following natural language question into SQL.
Use only the tables provided.
 
Schema:
{SCHEMA}
Question:
{question}
Return ONLY the SQL query.
"""
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
 
    raw_sql = response.choices[0].message.content
    return clean_sql_output(raw_sql)
 
def execute_sql(query):
    conn = sqlite3.connect("company.db")
    cursor = conn.cursor()
 
    try:
        cursor.execute(query)
        rows = cursor.fetchall()
        return rows
 
    except Exception as e:
        return f"MySQL Error: {e}"
 
    finally:
       conn.close()
# Main
if __name__ == "__main__":
    question = input("Ask your question: ")
 
    sql_query = generate_sql(question)
 
    print("\nGenerated SQL:")
    print(sql_query)
 
    result = execute_sql(sql_query)
 
    print("\nResult:")
    print(result)
 