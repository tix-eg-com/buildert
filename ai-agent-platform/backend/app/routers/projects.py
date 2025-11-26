from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from motor.motor_asyncio import AsyncIOMotorDatabase
from ..models.project import Project, ProjectCreate, ProjectUpdate
from ..services.project_service import ProjectService

router = APIRouter(prefix="/api/projects", tags=["projects"])


# Dependency to get database
async def get_db():
    from ..main import app
    return app.state.db


# Mock user ID for development (replace with actual auth)
def get_current_user_id():
    return "user_123"


@router.post("", response_model=Project, status_code=status.HTTP_201_CREATED)
async def create_project(
    project: ProjectCreate,
    db: AsyncIOMotorDatabase = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """Create a new project"""
    service = ProjectService(db)
    return await service.create_project(project, user_id)


@router.get("", response_model=List[Project])
async def list_projects(
    skip: int = 0,
    limit: int = 100,
    db: AsyncIOMotorDatabase = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """List all projects for current user"""
    service = ProjectService(db)
    return await service.list_projects(user_id, skip, limit)


@router.get("/{project_id}", response_model=Project)
async def get_project(
    project_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Get a specific project"""
    service = ProjectService(db)
    project = await service.get_project(project_id)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    return project


@router.put("/{project_id}", response_model=Project)
async def update_project(
    project_id: str,
    update: ProjectUpdate,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Update a project"""
    service = ProjectService(db)
    project = await service.update_project(project_id, update)
    if not project:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
    return project


@router.delete("/{project_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_project(
    project_id: str,
    db: AsyncIOMotorDatabase = Depends(get_db)
):
    """Delete a project"""
    service = ProjectService(db)
    deleted = await service.delete_project(project_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Project not found"
        )
