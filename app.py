# app.py
import streamlit as st
from agent import ResearchAgent

st.set_page_config(page_title="Research Agent", page_icon="🤖", layout="centered")
st.title("Autonomous Research Agent 🤖")
st.write("Enter a query and let the agent research and summarize it for you.")

# Input
query = st.text_area("Enter your query here:")

if st.button("Run Agent"):
    if query.strip() == "":
        st.warning("Please enter a query first!")
    else:
        with st.spinner("Thinking..."):
            agent = ResearchAgent()
            answer = agent.run(query)
        st.success("Done!")
        st.subheader("Agent Answer:")
        st.write(answer)