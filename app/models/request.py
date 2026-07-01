from pydantic import BaseModel, Field
from typing import Optional


class AgentRequest(BaseModel):
    request: str = Field(..., min_length=5)

    session_id: Optional[str] = None