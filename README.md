# 🔍 Research Agent

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-AI-F55036?style=for-the-badge&logoColor=white)
![Tavily](https://img.shields.io/badge/Tavily-Web%20Search-0A66C2?style=for-the-badge&logoColor=white)
![Deployed](https://img.shields.io/badge/Deployed-Streamlit%20Cloud-brightgreen?style=for-the-badge&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

> An AI-powered agentic research system that autonomously searches the web and delivers concise, summarized answers — built with **Groq AI** for reasoning and **Tavily** for real-time web search.

🚀 **Live Demo:** [Click here to try the app](https://research-agent-mohan.streamlit.app/)

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Local Development](#-local-development)
- [Usage](#-usage)
- [Example](#-example)
- [Security Best Practices](#-security-best-practices)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🧠 Overview

**Research Agent** is a production-ready, goal-driven AI agent that performs multi-step reasoning to answer user queries. The app is **live and deployed on Streamlit Cloud** — no setup needed to try it.

Simply open the app, enter your question, and the agent will:

1. **Search the web** in real-time using the Tavily API
2. **Reason over the results** using Groq's high-speed LLM inference
3. **Return a clean, summarized answer** via an intuitive Streamlit UI

No manual browsing. No copy-pasting. Just ask and get answers.

---

## ✨ Features

- 🤖 **Agentic reasoning** — Goal-driven, multi-step decision making powered by Groq AI
- 🌐 **Real-time web search** — Integrated with Tavily for up-to-date search results
- 📝 **Concise summarization** — Distills web content into clear, readable answers
- 🔐 **Secure API key handling** — Uses Streamlit Cloud secrets for production safety
- ☁️ **Already live on Streamlit Cloud** — No installation needed to use the app
- 🧩 **Modular architecture** — Clean separation of agent logic, tools, and configuration

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| **Language** | Python 3.x |
| **UI Framework** | Streamlit |
| **AI Reasoning** | Groq (LLM inference) |
| **Web Search** | Tavily API |
| **Secrets Management** | Streamlit Cloud Secrets |
| **HTTP Client** | Requests |

---

## 📁 Project Structure

```
research-agent/
│
├── app.py                  # Streamlit front-end entry point
├── agent.py                # Core ResearchAgent class and reasoning loop
├── tools.py                # Tool functions (e.g., search_web)
├── config.py               # API key loading and configuration
├── requirements.txt        # Python dependencies
└── .streamlit/
    └── secrets.toml        # Local secrets — never committed to GitHub
```

### File Responsibilities

- **`app.py`** — Renders the Streamlit UI and handles user input/output
- **`agent.py`** — Orchestrates the reasoning loop: decides when and how to use tools
- **`tools.py`** — Encapsulates external tool calls (Tavily search, future tools)
- **`config.py`** — Centralizes API key access for both local and cloud environments
- **`.streamlit/secrets.toml`** — Stores sensitive credentials locally (git-ignored)

---

## 💻 Local Development

The app is already live, but if you'd like to run it locally or contribute, follow the steps below.

### Prerequisites

- Python 3.8 or higher
- A [Groq API key](https://console.groq.com/)
- A [Tavily API key](https://tavily.com/)

### Setup

**1. Clone the repository**

```bash
git clone https://github.com/MohanGC07/Research-Agent.git
cd research-agent
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure local API keys**

Create `.streamlit/secrets.toml` — this file is git-ignored and stays only on your machine:

```toml
# .streamlit/secrets.toml
GROQ_API_KEY = "your-groq-api-key-here"
TAVILY_API_KEY = "your-tavily-api-key-here"
```

> ⚠️ **Never commit this file to GitHub.**

**5. Run the app**

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`.

---

## 💡 Usage

The app is live — no installation required.

1. **Open the app** via the [live link](https://your-app-name.streamlit.app)
2. **Type your research question** into the input field
3. **Press Enter or click Search**
4. The agent will:
   - Query the web in real-time via Tavily
   - Reason over the retrieved content using Groq
   - Return a clean, summarized answer
5. **Read your answer** directly in the UI

---

## 🧪 Example

Here's how the agent works under the hood:

```python
from agent import ResearchAgent

# Initialize the agent
agent = ResearchAgent()

# Run a query
query = "What are the latest advancements in quantum computing in 2025?"
result = agent.run(query)

print(result)
# Output:
# In 2025, quantum computing has seen major breakthroughs including...
# [concise, structured summary from web sources]
```

Example `tools.py` search function:

```python
import requests
import streamlit as st

def search_web(query: str) -> str:
    """Search the web using the Tavily API and return results."""
    api_key = st.secrets["TAVILY_API_KEY"]
    response = requests.post(
        "https://api.tavily.com/search",
        json={"api_key": api_key, "query": query, "max_results": 5}
    )
    results = response.json().get("results", [])
    return "\n\n".join(
        f"**{r['title']}**\n{r['content']}" for r in results
    )
```

---

## 🔐 Security Best Practices

| Practice | Details |
|---|---|
| **Git-ignore secrets** | `.streamlit/secrets.toml` is excluded from version control via `.gitignore` |
| **Streamlit Cloud secrets** | API keys are stored securely via **Manage app → Secrets** in Streamlit Cloud |
| **No hardcoding** | API keys are never written directly into source files |
| **Rotate keys regularly** | Regenerate API keys immediately if accidentally exposed |
| **Least privilege** | API keys are scoped only to the permissions they need |

---

## 🤝 Contributing

Contributions are welcome! Here's how to get involved:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature-name`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push to your fork: `git push origin feature/your-feature-name`
5. Open a Pull Request

Please follow the existing modular structure and add comments where appropriate.

---

## 📄 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

🌐 **Live on Streamlit Cloud** · Built with ❤️ using [Groq](https://groq.com) · [Tavily](https://tavily.com) · [Streamlit](https://streamlit.io)

</div>