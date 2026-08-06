# Personal Dev-Context MCP Server

An MCP (Model Context Protocol) server built using Python (`mcp` library) that exposes project context, docs, file summaries, git history, and code standard validation to AI agents like Claude Desktop.

---

## 🛠️ Exposed MCP Tools

1. `search_project_docs(query, project_dir)`: Searches markdown files, code comments, and project documentation for target text query.
2. `get_file_summary(filepath)`: Analyzes a specific file to return line counts, file size, headings, and functions/classes structure.
3. `list_recent_changes(repo_path, max_commits)`: Uses Git to retrieve recent commits and modified file statistics.
4. `check_coding_standard(code_snippet)`: Evaluates Python / TS code snippets for docstrings, return type hints, and line length violations.

---

## 🚀 Setup & Execution

### 1. Install Dependencies
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run Local Tool Tests
To test all MCP tools locally without Claude Desktop:
```bash
python test_agent.py
```

### 3. Connect to Claude Desktop

Copy the contents of `claude_desktop_config.json` to your Claude Desktop config file located at:
`%APPDATA%\Claude\claude_desktop_config.json`

```json
{
  "mcpServers": {
    "dev-context": {
      "command": "d:\\Harsh\\Projects-test\\GoogleADK\\.venv\\Scripts\\python.exe",
      "args": [
        "d:\\Harsh\\Projects-test\\GoogleADK\\server.py"
      ]
    }
  }
}
```

Restart Claude Desktop, and your project dev-context tools will be active!
