import os
from dotenv import load_dotenv
from openai import OpenAI

from src.tools import sql_tool, summarize_tool

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


SYSTEM_PROMPT = """
You are an AI data analyst agent.

You have access to two tools:
1. sql_tool(sql_query): runs a SQLite query on table retail
2. summarize_tool(text): summarizes returned result text

The retail table has columns:
invoice, stockcode, description, quantity, invoicedate, price, customer_id, country

Your job:
- Convert user question into a valid SQLite SQL query
- Use sql_tool
- Then use summarize_tool on the SQL result
- Return:
  1. generated SQL
  2. tool output
  3. final answer

Output in plain text.
"""


def run_agent(user_question: str) -> str:
    prompt = f"""
User question:
{user_question}

First write the SQL query only.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    sql_query = response.choices[0].message.content.strip().replace("```sql", "").replace("```", "").strip()

    sql_result = sql_tool(sql_query)
    summary = summarize_tool(sql_result)

    final_answer = f"""
Generated SQL:
{sql_query}

Tool Output:
{sql_result}

Final Answer:
{summary}
""".strip()

    return final_answer


if __name__ == "__main__":
    question = "Top 10 countries by number of orders"
    print(run_agent(question))