# 🛡️ cybersec-agent

Standalone AI-powered cybersecurity agent built with **LangChain**, **LangGraph**, and **Ollama**.

**Author:** Kazeem

---

## 📖 About the Project

`cybersec-agent` is a standalone project for building AI-driven cybersecurity agents. It combines LangChain and LangGraph with local LLMs (via Ollama) to create intelligent security assistants capable of reasoning over cybersecurity tasks.

Modern adversaries increasingly use AI-enabled tactics, and traditional playbook-driven workflows struggle with alert fatigue and resource constraints. This project explores autonomous AI agents for security operations — supporting faster detection, response, and decision-making across defensive and offensive cybersecurity use cases.

---

## 🏷️ Tags & Badges

![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python)
![uv](https://img.shields.io/badge/uv-latest-blue?logo=uv)
![LangChain](https://img.shields.io/badge/LangChain-1.x-orange?logo=langchain)
![LangGraph](https://img.shields.io/badge/LangGraph-1.x-green?logo=langchain)
![Ollama](https://img.shields.io/badge/Ollama-Local%20LLM-purple?logo=ollama)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Store-pink)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

---

## 🧩 Framework Logos

<table>
  <tr>
    <td align="center"><b>LangChain</b></td>
    <td align="center"><b>LangGraph</b></td>
    <td align="center"><b>Ollama</b></td>
    <td align="center"><b>ChromaDB</b></td>
  </tr>
  <tr>
    <td>
      <img src="https://raw.githubusercontent.com/langchain-ai/langchain/master/docs/img/logo.png" alt="LangChain" width="120"/>
    </td>
    <td>
      <img src="https://raw.githubusercontent.com/langchain-ai/langgraph/main/docs/docs/img/langgraph_logo.png" alt="LangGraph" width="120"/>
    </td>
    <td>
      <img src="https://ollama.com/public/ollama.png" alt="Ollama" width="120"/>
    </td>
    <td>
      <img src="https://raw.githubusercontent.com/chroma-core/chroma/main/docs/assets/logo.png" alt="ChromaDB" width="120"/>
    </td>
  </tr>
</table>

---

## 🚀 Quick Start

### Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager
- [Ollama](https://ollama.com/) running locally (for local LLM)

### Installation

```bash
# Clone the repository
git clone <your-repo-url>
cd cybersec-agent

# Install dependencies with uv
uv sync

# Activate the virtual environment
source .venv/bin/activate
```

### Environment Setup

Create a `.env` file in the project root:

```env
# Local LLM (Ollama)
USE_LOCAL_LLM=true
LOCAL_MODEL=qwen2.5:3b

# LangSmith Tracing (optional)
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key
LANGCHAIN_PROJECT=cybersec-agent
LANGCHAIN_ENDPOINT=https://api.smith.langchain.com

# OpenAI (if using cloud models)
OPENAI_API_KEY=your_openai_api_key
```

### Run

```bash
# Basic agent test
.venv/bin/python hello_agent.py

# LangSmith tracing test
.venv/bin/python test_tracing.py
```

---

## 📂 Project Structure

```
cybersec-agent/
├── .env                  # Environment variables (secrets - not committed)
├── .gitignore            # Git ignore rules
├── .python-version       # Python version pin
├── main.py               # Entry point
├── hello_agent.py        # Hello agent test script
├── test_tracing.py       # LangSmith tracing test script
├── pyproject.toml        # Project metadata & dependencies (uv)
├── uv.lock               # Locked dependency versions
└── README.md             # This file
```

---

## ✨ Features

- **Local LLM support** via Ollama (no cloud API key required for local models)
- **LangChain & LangGraph** integration for agentic workflows
- **LangSmith tracing** for observability and debugging
- **ChromaDB** vector store for memory/knowledge
- **Python 3.12+** with modern `uv` package management

---

## 🛠️ Development

```bash
# Add a new dependency
uv add <package>

# Run with uv directly
uv run python hello_agent.py
```

---

## 📄 License

This project is licensed under the MIT License.

---

## 👤 Author

**Kazeem**

---

> ⚠️ **Responsible Use:** This project is for educational and authorized security testing purposes only. Do not use AI agents against systems you do not own or have explicit permission to test.