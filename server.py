import os
import subprocess
from typing import List, Dict, Any, Optional
# pyrefly: ignore [missing-import]
from mcp.server.mcpserver import MCPServer

# Initialize MCPServer
mcp = MCPServer("DevContextServer")

IGNORE_DIRS = {".git", ".venv", "__pycache__", "node_modules", ".idea", ".vscode", "dist", "build"}
ALLOWED_EXTENSIONS = {".md", ".txt", ".py", ".js", ".ts", ".json", ".yaml", ".yml", ".html", ".css", ".rst"}


@mcp.tool()
def search_project_docs(query: str, project_dir: str = ".") -> List[Dict[str, Any]]:
    """
    Searches local markdown, code comments, notes, and text files in a project for matching keywords/phrases.

    Args:
        query: The search term or query string to look for.
        project_dir: Root directory of the project to search in. Defaults to current directory.

    Returns:
        A list of matching occurrences containing file path, line number, and matching content line.
    """
    results = []
    query_lower = query.lower()

    if not os.path.exists(project_dir):
        return [{"error": f"Directory '{project_dir}' does not exist."}]

    for root, dirs, files in os.walk(project_dir):
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in ALLOWED_EXTENSIONS or file.lower() in {"readme", "license", "changelog"}:
                full_path = os.path.join(root, file)
                rel_path = os.path.relpath(full_path, project_dir)

                try:
                    with open(full_path, "r", encoding="utf-8", errors="ignore") as f:
                        for line_num, line in enumerate(f, 1):
                            if query_lower in line.lower():
                                results.append({
                                    "file": rel_path.replace("\\", "/"),
                                    "line_number": line_num,
                                    "snippet": line.strip()
                                })
                                if len(results) >= 50:
                                    return results
                except Exception as e:
                    continue

    return results


@mcp.tool()
def get_file_summary(filepath: str) -> Dict[str, Any]:
    """
    Returns a structural summary of a given file, including line count, size, headings or code constructs.

    Args:
        filepath: Relative or absolute path to the file.

    Returns:
        Summary details about the file layout and structure.
    """
    if not os.path.exists(filepath):
        return {"error": f"File '{filepath}' not found."}

    if os.path.isdir(filepath):
        return {"error": f"'{filepath}' is a directory, not a file."}

    file_size = os.path.getsize(filepath)
    filename = os.path.basename(filepath)
    ext = os.path.splitext(filename)[1].lower()

    summary = {
        "filename": filename,
        "path": filepath.replace("\\", "/"),
        "size_bytes": file_size,
        "total_lines": 0,
        "key_elements": []
    }

    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.readlines()
            summary["total_lines"] = len(lines)

            # High-level extraction based on extension
            key_elements = []
            for idx, line in enumerate(lines, 1):
                clean_line = line.strip()
                if ext == ".md" and clean_line.startswith("#"):
                    key_elements.append(f"L{idx}: {clean_line}")
                elif ext in {".py", ".js", ".ts"}:
                    if clean_line.startswith("def ") or clean_line.startswith("class ") or clean_line.startswith("async def "):
                        key_elements.append(f"L{idx}: {clean_line.split(':')[0].strip()}")
                    elif clean_line.startswith("function ") or clean_line.startswith("export function "):
                        key_elements.append(f"L{idx}: {clean_line.split('{')[0].strip()}")

            summary["key_elements"] = key_elements[:30]

    except Exception as e:
        summary["error"] = str(e)

    return summary


@mcp.tool()
def list_recent_changes(repo_path: str = ".", max_commits: int = 5) -> Dict[str, Any]:
    """
    Reads git log for recent commits and changed files in a repository.

    Args:
        repo_path: Directory path of the git repository.
        max_commits: Number of recent commits to retrieve.

    Returns:
        Recent commit history and list of modified files.
    """
    if not os.path.exists(repo_path):
        return {"error": f"Path '{repo_path}' does not exist."}

    try:
        cmd = ["git", "log", f"-n{max_commits}", "--stat", "--oneline"]
        result = subprocess.run(cmd, cwd=repo_path, capture_output=True, text=True, check=True)
        return {
            "repo_path": os.path.abspath(repo_path).replace("\\", "/"),
            "commit_log": result.stdout.strip()
        }
    except subprocess.CalledProcessError as e:
        return {"error": f"Git command failed: {e.stderr.strip()}"}
    except Exception as e:
        return {"error": f"Failed to retrieve git log: {str(e)}"}


@mcp.tool()
def check_coding_standard(code_snippet: str) -> Dict[str, Any]:
    """
    Checks a python or JS/TS code snippet against standard guidelines (docstrings, line length, type hints).

    Args:
        code_snippet: Code string to evaluate.

    Returns:
        List of suggestions and warnings based on standards.
    """
    issues = []
    lines = code_snippet.splitlines()

    for idx, line in enumerate(lines, 1):
        if len(line) > 100:
            issues.append(f"Line {idx} exceeds 100 characters ({len(line)} chars).")

    # Functions check
    has_docstring = False
    in_func = False
    for idx, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("def ") or stripped.startswith("async def "):
            in_func = True
            if "->" not in line and not stripped.endswith("-> None:"):
                issues.append(f"Line {idx}: Function definition missing return type hint.")
        elif in_func and (stripped.startswith('"""') or stripped.startswith("'''")):
            has_docstring = True
            in_func = False

    return {
        "status": "PASSED" if not issues else "NEEDS_ATTENTION",
        "total_lines_checked": len(lines),
        "issues_found": issues
    }


if __name__ == "__main__":
    # Runs standard FastMCP stdio server
    mcp.run()
