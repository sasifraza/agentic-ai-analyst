# Agentic AI Analyst

An AI-powered analytics agent that converts natural language questions into SQL queries and generates insights from a retail transaction database.

This project demonstrates an agentic AI workflow where an LLM generates SQL, executes database queries, and produces analytical insights.

----------------------------------------

FEATURES

• Natural language → SQL query generation  
• SQLite database analytics  
• AI agent with tool usage  
• Automated business insights  
• Streamlit interface  

----------------------------------------

EXAMPLE QUESTION

Top 10 countries by number of orders

----------------------------------------

GENERATED SQL

SELECT country, COUNT(invoice) AS number_of_orders
FROM retail
GROUP BY country
ORDER BY number_of_orders DESC
LIMIT 10;

----------------------------------------

EXAMPLE INSIGHT

United Kingdom dominates order volume with ~495k transactions, followed by Germany and France.

----------------------------------------

DEMO

See screenshot in:

assets/agent_demo.png

----------------------------------------

TECH STACK

Python  
OpenAI API  
LangChain  
SQLite  
Pandas  
Streamlit  

----------------------------------------

PROJECT STRUCTURE

agentic_ai_analyst
│
├── app
│   └── streamlit_app.py
│
├── src
│   ├── agent.py
│   ├── tools.py
│   ├── query_runner.py
│   └── load_data.py
│
├── data
├── database
├── assets
├── tests
├── requirements.txt
└── README.md

----------------------------------------

**HOW TO RUN**

Clone the repo

git clone https://github.com/sasifraza/agentic-ai-analyst.git  
cd agentic-ai-analyst  

Create environment

python3 -m venv venv  
source venv/bin/activate  

Install dependencies

pip install -r requirements.txt  

Run the agent

python -m src.agent  

Run the Streamlit app

streamlit run app/streamlit_app.py  

----------------------------------------

Author  
Syed Asif Raza  
PhD – Operations Research
