# 🤖 Multi-Agent AI Assistant

An intelligent **Multi-Agent AI Assistant** built using Python, LangChain, LangGraph and Groq. The system uses specialized AI agents and tool calling to understand user requests, delegate tasks and execute operations through a coordinated workflow.

## 🎯 Overview

The Multi-Agent AI Assistant is designed to handle different tasks through specialized agents rather than relying on a single LLM response.

The system analyzes the user's natural language query, identifies the appropriate task and routes it to the relevant agent for execution.

The architecture focuses on modularity, agent coordination, tool integration and automated task execution.

## ✨ Features

- **Multi-Agent Architecture:** Uses specialized agents to handle different responsibilities.
- **Intelligent Routing:** Identifies user intent and delegates tasks to appropriate agents.
- **Tool Calling:** Enables agents to execute external tools based on user requirements.
- **LLM Integration:** Uses Groq as the LLM provider.
- **Data Extraction:** Retrieves data from external API endpoints.
- **Data Processing:** Supports structured data processing using Python and Pandas.
- **Modular Architecture:** Separates agents, tools and utility functions.
- **Automated Execution:** Executes workflows based on natural language instructions.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM and tool integration |
| LangGraph | Agent orchestration and workflows |
| Groq | LLM inference provider |
| Pandas | Data processing and transformation |
| Requests | API communication |
| Python-dotenv | Environment variable management |

## 🏗️ Project Architecture

The system follows a modular multi-agent architecture.

**Workflow:**

1. User submits a natural language query.
2. The main agent analyzes the request.
3. The request is routed to the appropriate specialized agent.
4. The selected agent determines the required tools.
5. Tools execute the requested operations.
6. The agent processes the tool results.
7. The final response is returned to the user.

<!-- Add your architecture diagram here -->

## 📁 Project Structure

```text
DATA_AGENT/
│
├── agents/
│   ├── data_agent.py
│   ├── etl_analyst.py
│   └── sql_analyst.py
│
├── utils/
│   ├── etl_tools.py
│   ├── database.py
│   └── llm_pick.py
│
├── data/
│   ├── extract/
│   └── transform/
│
├── Models/
│   └── schema.py
│
├── main.py
├── feed_db.py
├── .env.example
├── .gitignore
├── pyproject.toml
├── uv.lock
└── README.md
```

*Note: Adjust the structure above to match the actual files included in your repository.*

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com//Multi-Agent-AI-Assistant.git
cd Multi-Agent-AI-Assistant
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux/macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

This project uses **uv** for managing Python dependencies.

**Step 1: Install uv**

```bash
pip install uv
```

**Step 2: Install project dependencies**

```bash
uv sync
```

This command automatically creates or updates the virtual environment and installs the dependencies defined in `pyproject.toml`, using `uv.lock` to maintain consistent package versions.

**Step 3: Verify the installation**

```bash
uv run python --version
```

**Step 4: Don't forget to Run the feed_db.py script

### 4. Configure environment variables

Create a `.env` file in the project root.

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
GOOGLE_API_KEY=your_google_api_key

```

Never commit your actual API key to GitHub.

### 5. Run the application

```bash
python main.py
```

## 🤖 Agent Capabilities

### 1. Main Data Agent

**Responsibility:**

- Receives user queries.
- Understands the requested operation.
- Routes requests to the appropriate specialized agent.
- Coordinates the overall workflow.

### 2. ETL Analyst Agent

**Responsibility:**

- Extracts data from external APIs.
- Processes JSON responses.
- Converts structured data into different formats.
- Supports data extraction and transformation workflows.

**Supported formats:**

- CSV
- JSON
- Parquet

### 3. SQL Analyst Agent

**Responsibility:**

- Understands natural language database queries.
- Generates SQL queries.
- Validates query safety.
- Executes database queries.
- Generates understandable responses from query results.

*Update these descriptions to reflect the exact capabilities implemented in your current code.*

## 💻 Usage Examples

### Example 1: API Data Extraction

**Prompt:**

```text
Extract Pokemon data from
https://pokeapi.co/api/v2/pokemon
and save it as CSV.
```

**Expected result:**

The ETL agent extracts the API data and saves it in the specified output directory.

### Example 2: Database Analysis

**Prompt:**

```text
Show me the total number of completed rides
in the database.
```

**Expected result:**

The SQL analyst generates and executes an appropriate SQL query and returns the result.

### Example 3: Data Transformation

**Prompt:**

```text
Transform the extracted dataset and
save the processed data as JSON.
```

**Expected result:**

The ETL agent processes the dataset and saves the transformed output.

## 🔐 Security

- API credentials are maintained using environment variables.
- `.env` is excluded from Git tracking.
- `.env.example` provides a sample configuration.
- Sensitive credentials should never be committed to public repositories.

## 🚀 Future Improvements

- Develop an interactive web interface.
- Introduce additional specialized agents.
- Implement persistent conversation memory.
- Add Docker containerization.
- Deploy the application to a cloud platform.
- Improve error handling and workflow monitoring.
- Add automated testing.

## 📚 Learning Resources

- [LangChain Documentation](https://python.langchain.com/docs/introduction/)
- [LangGraph Documentation](https://docs.langchain.com/oss/python/langgraph/overview)
- [Groq Documentation](https://console.groq.com/docs)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

## 👨‍💻 Author

**Aditya Kumar Jena**

GitHub: [Techadii-ux](https://github.com/Techadii-ux)

LinkedIn: [Aditya Kumar Jena](https://www.linkedin.com/in/aditya-kumar-jena-cs/

---

⭐ If you find this project interesting, consider giving it a star!

Happy Learning 😁🤖!
