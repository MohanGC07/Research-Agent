from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME, MAX_TOOL_CALLS
from tools import search_web

class ResearchAgent:
    def __init__(self):
        if not GROQ_API_KEY:
            raise ValueError("Groq API key not configured.")
        self.client = Groq(api_key=GROQ_API_KEY)
        self.max_tool_calls = MAX_TOOL_CALLS

    def run(self, query: str) -> str:
        tool_calls = 0
        final_answer = ""

        # Step 1: Ask LLM if it needs tool
        prompt = f"""
You are an autonomous research agent.
User asked: "{query}"

Decide if you need to search the web to answer.
If yes, write:
TOOL:SEARCH:{query}
Otherwise, answer directly.
"""

        # Correct parameter usage
        response = self.client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500
        )

        text = response.choices[0].message.content.strip()

        # Step 2: Check if tool needed
        if text.startswith("TOOL:SEARCH:") and tool_calls < self.max_tool_calls:
            tool_calls += 1
            search_query = text.replace("TOOL:SEARCH:", "").strip()
            search_results = search_web(search_query)

            summary_prompt = f"""
You are an AI assistant.
User query: "{query}"
Search results:
{search_results}

Summarize the results and provide a concise answer.
"""

            summary_response = self.client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": summary_prompt}],
                max_tokens=500
            )

            final_answer = summary_response.choices[0].message.content.strip()
        else:
            final_answer = text

        return final_answer