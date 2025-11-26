from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class FileModel(BaseModel):
    id: Optional[str] = Field(alias="_id", default=None)
    project_id: str
    path: str
    content: str
    size: int
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True


class FileCreate(BaseModel):
    path: str
    content: str


class FileUpdate(BaseModel):
    content: str


class FileRead(BaseModel):
    path: str
    content: str
    size: int
    updated_at: datetime
