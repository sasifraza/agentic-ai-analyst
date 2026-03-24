import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from src.agent import run_agent

st.set_page_config(page_title="Agentic AI Analyst", layout="centered")
st.title("Agentic AI Analyst")

st.write("Ask a business question about the retail dataset.")

question = st.text_input(
    "Example: Top 10 countries by number of orders",
    value="Top 10 countries by number of orders"
)

if st.button("Run Agent", key="run_agent_btn"):
    try:
        result = run_agent(question)
        st.subheader("Agent Output")
        st.text(result)
    except Exception as e:
        st.error(f"Error: {e}")