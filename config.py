# config.py
import streamlit as st

# === API Keys ===
# Streamlit will read these from Secrets
GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
TAVILY_API_KEY = st.secrets["TAVILY_API_KEY"]


# === Safety & Control Settings ===
MAX_TOOL_CALLS = 2           # Prevent infinite tool loops
MAX_SEARCH_RESULTS = 5       # Limit number of search results

# === Model Configuration ===
MODEL_NAME = "llama-3.3-70b-versatile"