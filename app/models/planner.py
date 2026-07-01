from pydantic import BaseModel
from typing import List, Optional

class Task(BaseModel):

    id: int

    title: str

    description: str | None = None

    status: str = "Pending"

    result: str | None = None


class PlannerOutput(BaseModel):
    goal: str
    assumptions: List[str]
    tasks: List[Task]