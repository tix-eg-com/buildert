import os
import aiofiles
from pathlib import Path
from typing import Dict, Any, List
from ..config import settings


class FileService:
    """Service for managing project files"""

    def __init__(self, project_id: str):
        self.project_id = project_id
        self.project_path = Path(settings.PROJECTS_DIR) / project_id

    async def ensure_project_directory(self):
        """Create project directory if it doesn't exist"""
        self.project_path.mkdir(parents=True, exist_ok=True)

    async def create_file(self, path: str, content: str) -> Dict[str, Any]:
        """Create a new file"""
        file_path = self.project_path / path
        file_path.parent.mkdir(parents=True, exist_ok=True)

        async with aiofiles.open(file_path, 'w', encoding='utf-8') as f:
            await f.write(content)

        return {
            "path": path,
            "size": len(content),
            "created": True
        }

    async def read_file(self, path: str) -> Dict[str, Any]:
        """Read a file"""
        file_path = self.project_path / path

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
            content = await f.read()

        return {
            "path": path,
            "content": content,
            "size": len(content)
        }

    async def update_file(self, path: str, content: str) -> Dict[str, Any]:
        """Update existing file"""
        return await self.create_file(path, content)

    async def delete_file(self, path: str) -> Dict[str, Any]:
        """Delete a file"""
        file_path = self.project_path / path

        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {path}")

        file_path.unlink()

        return {
            "path": path,
            "deleted": True
        }

    async def list_files(self, path: str = ".") -> List[Dict[str, Any]]:
        """List files in a directory"""
        dir_path = self.project_path / path

        if not dir_path.exists():
            return []

        items = []
        for item in dir_path.rglob("*"):
            if item.is_file():
                rel_path = item.relative_to(self.project_path)
                items.append({
                    "path": str(rel_path),
                    "name": item.name,
                    "size": item.stat().st_size,
                    "type": "file"
                })

        return items

    async def get_file_tree(self) -> Dict[str, Any]:
        """Get complete file tree structure"""
        def build_tree(directory: Path) -> Dict[str, Any]:
            tree = {
                "name": directory.name or "root",
                "type": "directory",
                "children": []
            }

            try:
                for item in sorted(directory.iterdir()):
                    if item.name.startswith('.'):
                        continue

                    if item.is_dir():
                        tree["children"].append(build_tree(item))
                    else:
                        tree["children"].append({
                            "name": item.name,
                            "type": "file",
                            "path": str(item.relative_to(self.project_path)),
                            "size": item.stat().st_size
                        })
            except PermissionError:
                pass

            return tree

        return build_tree(self.project_path)
