from anthropic import Anthropic, AsyncAnthropic
from typing import List, Dict, Any, AsyncGenerator
from ..config import settings
from ..schemas.tool import AGENT_TOOLS
from ..utils.prompts import SYSTEM_PROMPT


class ClaudeService:
    """Service for interacting with Claude API"""

    def __init__(self):
        self.client = AsyncAnthropic(api_key=settings.ANTHROPIC_API_KEY)
        self.model = settings.CLAUDE_MODEL
        self.max_tokens = settings.MAX_TOKENS

    async def chat(
        self,
        messages: List[Dict[str, Any]],
        stream: bool = False
    ) -> Dict[str, Any] | AsyncGenerator[str, None]:
        """
        Send messages to Claude and get response

        Args:
            messages: List of message objects with role and content
            stream: Whether to stream the response

        Returns:
            Response from Claude or async generator for streaming
        """
        try:
            if stream:
                return self._stream_chat(messages)
            else:
                response = await self.client.messages.create(
                    model=self.model,
                    max_tokens=self.max_tokens,
                    system=SYSTEM_PROMPT,
                    tools=AGENT_TOOLS,
                    messages=messages
                )
                return self._format_response(response)
        except Exception as e:
            raise Exception(f"Claude API error: {str(e)}")

    async def _stream_chat(
        self,
        messages: List[Dict[str, Any]]
    ) -> AsyncGenerator[Dict[str, Any], None]:
        """Stream chat responses from Claude"""
        try:
            async with self.client.messages.stream(
                model=self.model,
                max_tokens=self.max_tokens,
                system=SYSTEM_PROMPT,
                tools=AGENT_TOOLS,
                messages=messages
            ) as stream:
                async for event in stream:
                    if hasattr(event, 'type'):
                        if event.type == 'content_block_delta':
                            if hasattr(event.delta, 'text'):
                                yield {
                                    "type": "text",
                                    "content": event.delta.text
                                }
                        elif event.type == 'content_block_start':
                            if hasattr(event.content_block, 'type'):
                                if event.content_block.type == 'tool_use':
                                    yield {
                                        "type": "tool_use_start",
                                        "tool_name": event.content_block.name,
                                        "tool_id": event.content_block.id
                                    }
        except Exception as e:
            yield {
                "type": "error",
                "error": str(e)
            }

    def _format_response(self, response: Any) -> Dict[str, Any]:
        """Format Claude response to standard format"""
        result = {
            "id": response.id,
            "model": response.model,
            "role": response.role,
            "content": [],
            "stop_reason": response.stop_reason,
            "usage": {
                "input_tokens": response.usage.input_tokens,
                "output_tokens": response.usage.output_tokens
            }
        }

        # Extract content blocks
        for block in response.content:
            if block.type == "text":
                result["content"].append({
                    "type": "text",
                    "text": block.text
                })
            elif block.type == "tool_use":
                result["content"].append({
                    "type": "tool_use",
                    "id": block.id,
                    "name": block.name,
                    "input": block.input
                })

        return result

    async def continue_conversation(
        self,
        messages: List[Dict[str, Any]],
        tool_results: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Continue conversation after tool execution

        Args:
            messages: Previous messages
            tool_results: Results from tool execution

        Returns:
            Claude's response
        """
        # Add tool results to messages
        messages.append({
            "role": "user",
            "content": tool_results
        })

        return await self.chat(messages)
