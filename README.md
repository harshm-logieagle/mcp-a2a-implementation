# MCP A2A Implementation

An AI Agent implementation using **Google ADK** (Agent Development Kit). This repository contains a sample converter agent capable of handling unit of measurement conversions (length, weight, temperature) and live currency conversions using exchange rates.

---

## Features

- **Unit Conversion Tool**: Supports conversions between common units of length (`km`, `mi`, `m`, `ft`, `cm`, `in`), weight (`kg`, `lb`, `g`, `oz`), and temperature (`C`, `F`).
- **Currency Conversion Tool**: Live exchange rate conversion between global currencies via Frankfurter API.
- **Google ADK Integration**: Built with `google-adk` powered by Gemini.

---

## Project Structure

```
mcp-a2a-implementation/
├── converter_agent/
│   ├── agent.py        # Main agent definition and instructions
│   └── tools.py        # Custom tools for unit and currency conversion
├── .env                # Environment variables (API keys)
├── steps.md            # Quick setup reference
└── README.md           # Documentation
```

---

## Setup & Running Instructions

### 1. Prerequisites
- Python 3.10 or higher installed.
- A Google Gemini API key.

### 2. Create and Activate Virtual Environment
```bash
python -m venv .venv
```
- **On Windows (PowerShell)**:
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **On Linux/macOS**:
  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies
Install `google-adk` along with its extensions:
```bash
pip install google-adk "google-adk[extensions]" requests python-dotenv
```

### 4. Configure Environment Variables
Create or edit the `.env` file in `converter_agent/` or root directory with your Gemini API key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 5. Run / Interact with the Agent
Using the Google ADK CLI, you can start or test the agent:

- **Run Web Web UI / Playground**:
  ```bash
  adk web
  ```
  *(Or point to your agent directory)*:
  ```bash
  adk web converter_agent
  ```

- **Run CLI Chat**:
  ```bash
  adk run converter_agent
  ```

---

## How It Works

1. **`converter_agent/agent.py`**: Defines the `root_agent` using `google.adk.agents.Agent`. It connects the Gemini model to custom tools and sets system instructions for responses.
2. **`converter_agent/tools.py`**:
   - `convert_unit`: Handles mathematical calculations for standard unit conversions.
   - `convert_currency`: Fetches live exchange rate data via `api.frankfurter.app`.
