from abc import ABC, abstractmethod
from typing import Dict, Any


class BaseTool(ABC):
    """Base class for all agent tools"""

    def __init__(self, project_id: str, project_path: str):
        self.project_id = project_id
        self.project_path = project_path

    @abstractmethod
    async def execute(self, **kwargs) -> Dict[str, Any]:
        """Execute the tool with given parameters"""
        pass

    def format_success(self, data: Any) -> Dict[str, Any]:
        """Format successful tool result"""
        return {
            "success": True,
            "data": data
        }

    def format_error(self, error: str) -> Dict[str, Any]:
        """Format error result"""
        return {
            "success": False,
            "error": error
        }
