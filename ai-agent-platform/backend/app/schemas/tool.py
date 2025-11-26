from typing import Dict, Any, List


AGENT_TOOLS = [
    {
        "name": "create_file",
        "description": "Create a new file with content. Use this to create new files in the project.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "The file path relative to project root (e.g., 'src/App.tsx')"
                },
                "content": {
                    "type": "string",
                    "description": "The complete content of the file"
                }
            },
            "required": ["path", "content"]
        }
    },
    {
        "name": "edit_file",
        "description": "Edit an existing file using search and replace. Use this to modify existing files.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "The file path to edit"
                },
                "old_str": {
                    "type": "string",
                    "description": "The exact text to find (must match exactly)"
                },
                "new_str": {
                    "type": "string",
                    "description": "The text to replace it with"
                }
            },
            "required": ["path", "old_str", "new_str"]
        }
    },
    {
        "name": "read_file",
        "description": "Read the contents of a file. Use this to view file contents.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "The file path to read"
                }
            },
            "required": ["path"]
        }
    },
    {
        "name": "list_files",
        "description": "List all files and directories in a given path. Use this to explore the project structure.",
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {
                    "type": "string",
                    "description": "The directory path to list (use '.' for root)",
                    "default": "."
                }
            },
            "required": []
        }
    },
    {
        "name": "execute_bash",
        "description": "Execute a bash command in the project environment. Use for npm install, running dev servers, etc.",
        "input_schema": {
            "type": "object",
            "properties": {
                "command": {
                    "type": "string",
                    "description": "The bash command to execute"
                }
            },
            "required": ["command"]
        }
    },
    {
        "name": "web_search",
        "description": "Search the web for information. Use this to find documentation, solutions, or latest packages.",
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The search query"
                }
            },
            "required": ["query"]
        }
    },
    {
        "name": "screenshot",
        "description": "Take a screenshot of the current preview. Use this to see what the UI looks like.",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    }
]


class ToolCall(Dict[str, Any]):
    pass


class ToolResult(Dict[str, Any]):
    pass
