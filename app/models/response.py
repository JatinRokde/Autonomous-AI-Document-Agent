from pydantic import BaseModel
from typing import List

from app.models.planner import Task


class AgentResponse(BaseModel):

    status: str

    session_id: str

    goal: str

    assumptions: List[str]

    execution_plan: List[Task]

    execution_trace: List[str]

    document_path: str

    message: str