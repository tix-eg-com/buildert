import asyncio
from typing import Dict, Any
from .base_tool import BaseTool


class BashTool(BaseTool):
    """Tool to execute bash commands"""

    async def execute(self, command: str) -> Dict[str, Any]:
        try:
            # Create subprocess
            process = await asyncio.create_subprocess_shell(
                command,
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE,
                cwd=self.project_path
            )

            # Wait for completion with timeout
            try:
                stdout, stderr = await asyncio.wait_for(
                    process.communicate(),
                    timeout=300  # 5 minutes timeout
                )
            except asyncio.TimeoutError:
                process.kill()
                return self.format_error("Command timed out after 5 minutes")

            return self.format_success({
                "command": command,
                "stdout": stdout.decode('utf-8'),
                "stderr": stderr.decode('utf-8'),
                "exit_code": process.returncode
            })
        except Exception as e:
            return self.format_error(f"Failed to execute command: {str(e)}")
