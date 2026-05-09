# 🤖 Autonomous AI Research Agent

An intelligent, autonomous research assistant built with Python. Give it a topic, and the agent will independently search the web, analyze the results, and synthesize a comprehensive, professionally formatted research report.

## 🚀 Features
* **Autonomous Web Searching:** Uses the Tavily Search API to find real-time, accurate information.
* **Agentic Reasoning:** Powered by LangGraph, the agent uses a ReAct (Reason + Act) loop to determine if it has enough information or needs to search again.
* **High-Speed LLM:** Utilizes Groq's blazing-fast inference engine running the latest Llama 3 model.
* **Modern UI:** Clean, interactive web interface built with Streamlit, including a 1-click report download feature.

## 🛠️ Tech Stack
* **Frontend:** Streamlit
* **Orchestration:** LangGraph & LangChain
* **LLM:** Groq (`llama-3.3-70b-versatile`)
* **Search Engine:** Tavily API

## 💻 How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ShahabKhan34/ai-research-agent.git
   cd ai-research-agent