from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from bson import ObjectId


class Message(BaseModel):
    id: Optional[str] = Field(alias="_id", default=None)
    project_id: str
    role: str  # user, assistant, system
    content: str
    tool_calls: Optional[List[Dict[str, Any]]] = None
    tool_results: Optional[List[Dict[str, Any]]] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}


class ChatMessage(BaseModel):
    message: str
    files: Optional[List[str]] = None


class ChatResponse(BaseModel):
    message_id: str
    content: str
    tool_calls: Optional[List[Dict[str, Any]]] = None
    done: bool = True
