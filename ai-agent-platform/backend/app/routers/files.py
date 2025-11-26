from fastapi import APIRouter, HTTPException, status
from typing import List, Dict, Any
from ..models.file import FileCreate, FileUpdate, FileRead
from ..services.file_service import FileService

router = APIRouter(prefix="/api/files", tags=["files"])


@router.post("/{project_id}", status_code=status.HTTP_201_CREATED)
async def create_file(project_id: str, file: FileCreate):
    """Create a new file in the project"""
    try:
        service = FileService(project_id)
        await service.ensure_project_directory()
        result = await service.create_file(file.path, file.content)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{project_id}/{file_path:path}", response_model=FileRead)
async def read_file(project_id: str, file_path: str):
    """Read a file from the project"""
    try:
        service = FileService(project_id)
        result = await service.read_file(file_path)
        return FileRead(**result, updated_at=result.get("updated_at"))
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.put("/{project_id}/{file_path:path}")
async def update_file(project_id: str, file_path: str, file: FileUpdate):
    """Update an existing file"""
    try:
        service = FileService(project_id)
        result = await service.update_file(file_path, file.content)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/{project_id}/{file_path:path}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_file(project_id: str, file_path: str):
    """Delete a file"""
    try:
        service = FileService(project_id)
        await service.delete_file(file_path)
    except FileNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{project_id}/list")
async def list_files(project_id: str, path: str = "."):
    """List all files in the project"""
    try:
        service = FileService(project_id)
        files = await service.list_files(path)
        return {"files": files}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{project_id}/tree")
async def get_file_tree(project_id: str):
    """Get the complete file tree structure"""
    try:
        service = FileService(project_id)
        tree = await service.get_file_tree()
        return tree
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
