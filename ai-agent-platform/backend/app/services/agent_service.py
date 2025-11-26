from typing import List, Dict, Any, AsyncGenerator
from pathlib import Path
from ..config import settings
from ..tools import (
    CreateFileTool, EditFileTool, ReadFileTool, ListFilesTool,
    BashTool, WebSearchTool, ScreenshotTool
)
from .claude_service import ClaudeService
from .file_service import FileService


class AgentService:
    """Main AI Agent service that orchestrates tools and Claude"""

    def __init__(self, project_id: str):
        self.project_id = project_id
        self.project_path = str(Path(settings.PROJECTS_DIR) / project_id)
        self.claude_service = ClaudeService()
        self.file_service = FileService(project_id)

        # Initialize tools
        self.tools = {
            "create_file": CreateFileTool(project_id, self.project_path),
            "edit_file": EditFileTool(project_id, self.project_path),
            "read_file": ReadFileTool(project_id, self.project_path),
            "list_files": ListFilesTool(project_id, self.project_path),
            "execute_bash": BashTool(project_id, self.project_path),
            "web_search": WebSearchTool(project_id, self.project_path),
            "screenshot": ScreenshotTool(project_id, self.project_path)
        }

    async def execute_tool(self, tool_name: str, tool_input: Dict[str, Any]) -> Dict[str, Any]:
        """Execute a tool with given input"""
        if tool_name not in self.tools:
            return {
                "success": False,
                "error": f"Unknown tool: {tool_name}"
            }

        tool = self.tools[tool_name]
        result = await tool.execute(**tool_input)
        return result

    async def chat(
        self,
        message: str,
        history: List[Dict[str, Any]] = None,
        stream: bool = False
    ) -> Dict[str, Any] | AsyncGenerator[Dict[str, Any], None]:
        """
        Process a chat message with the agent

        Args:
            message: User message
            history: Previous conversation history
            stream: Whether to stream responses

        Returns:
            Agent response or async generator for streaming
        """
        # Ensure project directory exists
        await self.file_service.ensure_project_directory()

        # Build messages list
        messages = history or []
        messages.append({
            "role": "user",
            "content": message
        })

        # Get response from Claude
        response = await self.claude_service.chat(messages, stream=stream)

        if stream:
            return self._stream_with_tools(messages, response)
        else:
            return await self._process_response(messages, response)

    async def _process_response(
        self,
        messages: List[Dict[str, Any]],
        response: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Process Claude response and execute tools if needed"""

        # Check if Claude wants to use tools
        tool_uses = [
            block for block in response["content"]
            if block["type"] == "tool_use"
        ]

        if not tool_uses:
            # No tools, return text response
            text_blocks = [
                block["text"] for block in response["content"]
                if block["type"] == "text"
            ]
            return {
                "content": "".join(text_blocks),
                "tool_calls": [],
                "done": True
            }

        # Execute tools
        tool_results = []
        for tool_use in tool_uses:
            result = await self.execute_tool(
                tool_use["name"],
                tool_use["input"]
            )

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": tool_use["id"],
                "content": str(result)
            })

        # Continue conversation with tool results
        final_response = await self.claude_service.continue_conversation(
            messages + [{
                "role": "assistant",
                "content": response["content"]
            }],
            tool_results
        )

        # Extract final text response
        text_blocks = [
            block["text"] for block in final_response["content"]
            if block["type"] == "text"
        ]

        return {
            "content": "".join(text_blocks),
            "tool_calls": [
                {
                    "name": tu["name"],
                    "input": tu["input"],
                    "result": tool_results[i]["content"]
                }
                for i, tu in enumerate(tool_uses)
            ],
            "done": True
        }

    async def _stream_with_tools(
        self,
        messages: List[Dict[str, Any]],
        response_stream: AsyncGenerator[Dict[str, Any], None]
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """Stream responses and handle tool execution"""

        tool_uses = []
        current_tool = None

        async for chunk in response_stream:
            if chunk["type"] == "text":
                yield {
                    "type": "text",
                    "content": chunk["content"]
                }
            elif chunk["type"] == "tool_use_start":
                current_tool = {
                    "id": chunk["tool_id"],
                    "name": chunk["tool_name"]
                }
                yield {
                    "type": "tool_start",
                    "tool_name": chunk["tool_name"]
                }
            elif chunk["type"] == "error":
                yield {
                    "type": "error",
                    "error": chunk["error"]
                }

        # If there were tool uses, execute them
        if tool_uses:
            for tool_use in tool_uses:
                result = await self.execute_tool(
                    tool_use["name"],
                    tool_use.get("input", {})
                )
                yield {
                    "type": "tool_result",
                    "tool_name": tool_use["name"],
                    "result": result
                }
