from pydantic import BaseModel


class TaskResult(BaseModel):
    task_id: int
    title: str
    result: str
    status: str = "Completed"