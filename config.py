import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# === API Keys ===
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

# === Safety & Control Settings ===
MAX_TOOL_CALLS = 2           # Prevent infinite tool loops
MAX_SEARCH_RESULTS = 5       # Limit number of search results

# === Model Configuration ===
MODEL_NAME = "llama-3.3-70b-versatile"