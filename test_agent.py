import json
import os
from server import search_project_docs, get_file_summary, list_recent_changes, check_coding_standard

def test_mcp_tools():
    print("--- 1. Testing search_project_docs ---")
    docs_result = search_project_docs(query="MCP", project_dir=".")
    print(json.dumps(docs_result, indent=2))

    print("\n--- 2. Testing get_file_summary ---")
    summary_result = get_file_summary("server.py")
    print(json.dumps(summary_result, indent=2))

    print("\n--- 3. Testing list_recent_changes ---")
    git_result = list_recent_changes(repo_path=".", max_commits=3)
    print(json.dumps(git_result, indent=2))

    print("\n--- 4. Testing check_coding_standard ---")
    code_test = """def process_data(item):\n    print('Doing processing with a very long sentence that will definitely exceed the standard one hundred character limit for clean python code standard validation tool test')\n    return item"""
    lint_result = check_coding_standard(code_test)
    print(json.dumps(lint_result, indent=2))

if __name__ == "__main__":
    test_mcp_tools()
