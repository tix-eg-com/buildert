from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from typing import List, Optional, Dict, Any
from datetime import datetime
from bson import ObjectId
from ..config import settings
from ..models.project import Project, ProjectCreate, ProjectUpdate


class ProjectService:
    """Service for managing projects"""

    def __init__(self, db: AsyncIOMotorDatabase):
        self.db = db
        self.collection = db.projects

    async def create_project(self, project: ProjectCreate, user_id: str) -> Project:
        """Create a new project"""
        project_dict = {
            "name": project.name,
            "description": project.description,
            "user_id": user_id,
            "tech_stack": project.tech_stack,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow(),
            "status": "active"
        }

        result = await self.collection.insert_one(project_dict)
        project_dict["_id"] = result.inserted_id

        return Project(**project_dict)

    async def get_project(self, project_id: str) -> Optional[Project]:
        """Get a project by ID"""
        try:
            project = await self.collection.find_one({"_id": ObjectId(project_id)})
            if project:
                return Project(**project)
            return None
        except Exception:
            return None

    async def list_projects(self, user_id: str, skip: int = 0, limit: int = 100) -> List[Project]:
        """List all projects for a user"""
        cursor = self.collection.find({"user_id": user_id}).skip(skip).limit(limit)
        projects = []
        async for project in cursor:
            projects.append(Project(**project))
        return projects

    async def update_project(self, project_id: str, update: ProjectUpdate) -> Optional[Project]:
        """Update a project"""
        update_dict = {k: v for k, v in update.dict(exclude_unset=True).items() if v is not None}
        update_dict["updated_at"] = datetime.utcnow()

        result = await self.collection.find_one_and_update(
            {"_id": ObjectId(project_id)},
            {"$set": update_dict},
            return_document=True
        )

        if result:
            return Project(**result)
        return None

    async def delete_project(self, project_id: str) -> bool:
        """Delete a project"""
        result = await self.collection.delete_one({"_id": ObjectId(project_id)})
        return result.deleted_count > 0
