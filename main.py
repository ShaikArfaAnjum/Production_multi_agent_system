import streamlit as st
from orchestrator import Orchestrator

st.title("Multi-Agent AI System (Production Mode)")
st.write("Enter your task below. You can calculate, summarize, search, or write answers.")

task = st.text_area("Your Task:")

if st.button("Run"):
    orch = Orchestrator()
    result = orch.run(task)
    st.write("## Output:")
    st.success(result)
