import os
import aiofiles
from typing import Dict, Any, List
from pathlib import Path
from .base_tool import BaseTool


class CreateFileTool(BaseTool):
    """Tool to create a new file"""

    async def execute(self, path: str, content: str) -> Dict[str, Any]:
        try:
            file_path = Path(self.project_path) / path

            # Create parent directories if they don't exist
            file_path.parent.mkdir(parents=True, exist_ok=True)

            # Write file
            async with aiofiles.open(file_path, 'w', encoding='utf-8') as f:
                await f.write(content)

            return self.format_success({
                "message": f"File created successfully: {path}",
                "path": path,
                "size": len(content)
            })
        except Exception as e:
            return self.format_error(f"Failed to create file: {str(e)}")


class EditFileTool(BaseTool):
    """Tool to edit an existing file using search and replace"""

    async def execute(self, path: str, old_str: str, new_str: str) -> Dict[str, Any]:
        try:
            file_path = Path(self.project_path) / path

            if not file_path.exists():
                return self.format_error(f"File not found: {path}")

            # Read file
            async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
                content = await f.read()

            # Check if old_str exists
            if old_str not in content:
                return self.format_error(f"String not found in file: '{old_str[:50]}...'")

            # Replace
            new_content = content.replace(old_str, new_str, 1)

            # Write back
            async with aiofiles.open(file_path, 'w', encoding='utf-8') as f:
                await f.write(new_content)

            return self.format_success({
                "message": f"File edited successfully: {path}",
                "path": path,
                "changes": 1
            })
        except Exception as e:
            return self.format_error(f"Failed to edit file: {str(e)}")


class ReadFileTool(BaseTool):
    """Tool to read a file"""

    async def execute(self, path: str) -> Dict[str, Any]:
        try:
            file_path = Path(self.project_path) / path

            if not file_path.exists():
                return self.format_error(f"File not found: {path}")

            async with aiofiles.open(file_path, 'r', encoding='utf-8') as f:
                content = await f.read()

            return self.format_success({
                "path": path,
                "content": content,
                "size": len(content)
            })
        except Exception as e:
            return self.format_error(f"Failed to read file: {str(e)}")


class ListFilesTool(BaseTool):
    """Tool to list files in a directory"""

    async def execute(self, path: str = ".") -> Dict[str, Any]:
        try:
            dir_path = Path(self.project_path) / path

            if not dir_path.exists():
                return self.format_error(f"Directory not found: {path}")

            items = []
            for item in dir_path.iterdir():
                items.append({
                    "name": item.name,
                    "type": "directory" if item.is_dir() else "file",
                    "path": str(item.relative_to(self.project_path))
                })

            items.sort(key=lambda x: (x["type"] == "file", x["name"]))

            return self.format_success({
                "path": path,
                "items": items,
                "count": len(items)
            })
        except Exception as e:
            return self.format_error(f"Failed to list directory: {str(e)}")
