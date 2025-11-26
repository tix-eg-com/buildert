from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException
from fastapi.responses import StreamingResponse
from typing import List, Dict, Any
import json
from ..models.chat import ChatMessage, ChatResponse
from ..services.agent_service import AgentService

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/{project_id}", response_model=ChatResponse)
async def send_message(project_id: str, chat_message: ChatMessage):
    """Send a message to the agent"""
    try:
        agent = AgentService(project_id)
        response = await agent.chat(
            message=chat_message.message,
            stream=False
        )

        return ChatResponse(
            message_id="msg_" + project_id,
            content=response["content"],
            tool_calls=response.get("tool_calls"),
            done=response["done"]
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/{project_id}/stream")
async def stream_message(project_id: str, chat_message: ChatMessage):
    """Stream a message response from the agent"""

    async def event_generator():
        try:
            agent = AgentService(project_id)
            response_stream = await agent.chat(
                message=chat_message.message,
                stream=True
            )

            async for chunk in response_stream:
                yield f"data: {json.dumps(chunk)}\n\n"

            yield f"data: {json.dumps({'type': 'done'})}\n\n"

        except Exception as e:
            yield f"data: {json.dumps({'type': 'error', 'error': str(e)})}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream"
    )


# WebSocket endpoint for real-time chat
@router.websocket("/ws/{project_id}")
async def websocket_chat(websocket: WebSocket, project_id: str):
    """WebSocket endpoint for real-time chat"""
    await websocket.accept()

    try:
        agent = AgentService(project_id)

        while True:
            # Receive message
            data = await websocket.receive_json()

            if data.get("type") == "chat":
                message = data.get("message", "")

                # Stream response back
                response_stream = await agent.chat(
                    message=message,
                    stream=True
                )

                async for chunk in response_stream:
                    await websocket.send_json(chunk)

                # Send done signal
                await websocket.send_json({"type": "done"})

            elif data.get("type") == "ping":
                await websocket.send_json({"type": "pong"})

    except WebSocketDisconnect:
        print(f"Client disconnected from project {project_id}")
    except Exception as e:
        print(f"WebSocket error: {e}")
        await websocket.close()
