# Install dependency (if using uv)
# uv add mysql-connector-python
 
import os
import re
import mysql.connector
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
 
# MySQL Connection
def get_connection():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE")
    )
 
# Database Schema (Important for LLM)
SCHEMA = """
Tables:
 
customers(customer_id, name, city, age)
orders(order_id, customer_id, amount)
"""
 
# Clean SQL output
def clean_sql_output(sql_query):
    sql_query = re.sub(r"```sql", "", sql_query)
    sql_query = re.sub(r"```", "", sql_query)
    return sql_query.strip()
 
# Generate SQL from natural language
def generate_sql(question):
    prompt = f"""
You are an expert MySQL query generator.
Return only pure SQL.
Do NOT use markdown.
Do NOT explain anything.
 
Schema:
{SCHEMA}
 
Question:
{question}
"""
 
    response = client.chat.completions.create(
        model=deployment_name,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
 
    raw_sql = response.choices[0].message.content
    return clean_sql_output(raw_sql)
 
# Execute SQL safely
def execute_sql(query):
    # Basic safety check
    if any(keyword in query.lower() for keyword in ["drop", "delete", "update", "insert"]):
        return "Dangerous query detected!"
 
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(query)
        rows = cursor.fetchall()
        return rows
 
    except Exception as e:
        return f"MySQL Error: {e}"
 
    finally:
        try:
            cursor.close()
            conn.close()
        except:
            pass
 
# Main
if __name__ == "__main__":
    question = input("Ask your question: ")
 
    sql_query = generate_sql(question)
 
    print("\nGenerated SQL:")
    print(sql_query)
 
    result = execute_sql(sql_query)
 
    print("\nResult:")
    print(result)
 
 